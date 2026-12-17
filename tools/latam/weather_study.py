# LatAm weather study: daily climate for every stop, hike, pass and alternative stop.
#
# Three sources, because each one is wrong somewhere:
#   1. Open-Meteo ERA5 (hourly, 2016–2025): temperature at the point's own elevation, the hour rain starts,
#      cloud by hour (clear mornings), wind, and snowfall.
#      ERA5 overstates light-rain days in the Andes and the tropics ("drizzle bias"), so rain DAYS come from (2).
#   2. CHIRPS v2 satellite rainfall (daily, 0.05°, via NASA SERVIR ClimateSERV): rain days ≥ 1 mm and ≥ 10 mm.
#   3. GHCN-Daily rain gauges (NOAA) within 15 km and 600 m of a stop, where one exists: the ground truth used
#      to check (2).
#
# Usage (needs internet; caches raw downloads outside the repo):
#   python tools/latam/weather_study.py fetch [ids…]   # download; polite pacing, resumable
#   python tools/latam/weather_study.py build          # per point, per day-of-season climatology → climo.json
# Cache: %LOCALAPPDATA%\sabbatical-weather (Windows) or ~/.cache/sabbatical-weather.
import json, os, sys, time, math, datetime as dt, urllib.request, urllib.parse, csv, io, statistics as stx

CACHE = os.path.join(os.environ.get('LOCALAPPDATA') or os.path.expanduser('~/.cache'), 'sabbatical-weather')
os.makedirs(os.path.join(CACHE, 'raw'), exist_ok=True)
YEARS = range(2016, 2026)          # seasons starting Dec 2016 … Dec 2025
SEASON = ((12, 1), (4, 15))        # 1 Dec → 15 Apr of the next year
HOURLY = 'temperature_2m,precipitation,cloud_cover,cloud_cover_low,wind_gusts_10m,snowfall'


def get(url, tries=4, timeout=180):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'sabbatical-weather-study'}), timeout=timeout) as r:
                return r.read().decode('utf-8')
        except Exception as e:
            if i == tries - 1: raise
            time.sleep(10 * (i + 1))


def fetch_era5(pid, p):
    """One request per season (1 Dec → 15 Apr): a single 10-year hourly request would cost most of the free daily quota."""
    f = os.path.join(CACHE, 'raw', f'era5-{pid}.json')
    if os.path.exists(f): return
    merged = None
    for y in YEARS:
        q = dict(latitude=p['lat'], longitude=p['lon'], start_date=f'{y}-12-01', end_date=f'{y + 1}-04-15',
                 hourly=HOURLY, timezone='auto', models='era5', cell_selection='land')   # 'nearest' put Isla del Sol in a lake cell (−13 °C highs)
        if p.get('elev'): q['elevation'] = p['elev']   # summits and passes: temperature at the real height
        for i in range(6):
            try:
                j = json.loads(get('https://archive-api.open-meteo.com/v1/archive?' + urllib.parse.urlencode(q), tries=1)); break
            except Exception as ex:
                if i == 5: raise
                time.sleep(60 * (i + 1))   # 429: the minute/hour quota, so wait it out
        if merged is None: merged = j
        else:
            for k in j['hourly']: merged['hourly'][k] += j['hourly'][k]
        time.sleep(1.5)
    open(f, 'w', encoding='utf-8').write(json.dumps(merged))


def fetch_chirps(pid, p):
    f = os.path.join(CACHE, 'raw', f'chirps-{pid}.json')
    if os.path.exists(f): return
    d = 0.025  # one CHIRPS cell around the point
    g = json.dumps({'type': 'Polygon', 'coordinates': [[[p['lon'] - d, p['lat'] - d], [p['lon'] + d, p['lat'] - d], [p['lon'] + d, p['lat'] + d], [p['lon'] - d, p['lat'] + d], [p['lon'] - d, p['lat'] - d]]]})
    q = dict(datatype=0, begintime=f'12/01/{YEARS[0]}', endtime=f'04/15/{YEARS[-1] + 1}', intervaltype=0, operationtype=5, geometry=g)
    rid = json.loads(get('https://climateserv.servirglobal.net/api/submitDataRequest/?' + urllib.parse.urlencode(q)))[0]
    for _ in range(120):
        time.sleep(5)
        prog = json.loads(get(f'https://climateserv.servirglobal.net/api/getDataRequestProgress/?id={rid}'))[0]
        if prog >= 100: break
    data = json.loads(get(f'https://climateserv.servirglobal.net/api/getDataFromRequest/?id={rid}'))['data']
    json.dump({r['isodate']: r['raw_value'] for r in data}, open(f, 'w'))


def fetch_ghcn(sid):
    f = os.path.join(CACHE, 'raw', f'ghcn-{sid}.csv')
    if os.path.exists(f): return
    txt = get(f'https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/{sid}.csv')
    open(f, 'w', encoding='utf-8').write(txt)
    time.sleep(2)


def season_days():
    """Day-of-season index 0… for 1 Dec → 15 Apr (Feb 29 folded onto Feb 28)."""
    base = dt.date(2001, 12, 1)
    return [(base + dt.timedelta(days=i)) for i in range((dt.date(2002, 4, 15) - base).days + 1)]


def dos(d):
    """Day-of-season index of a real date, or None outside the season."""
    y0 = d.year if d.month == 12 else d.year - 1
    if d.month == 2 and d.day == 29: d = d.replace(day=28)
    md = dt.date(2001 if d.month == 12 else 2002, d.month, d.day)
    i = (md - dt.date(2001, 12, 1)).days
    return (y0, i) if 0 <= i <= 135 else (None, None)


def build():
    P = json.load(open(os.path.join(CACHE, 'points.json'), encoding='utf-8'))
    near = json.load(open(os.path.join(CACHE, 'ghcn-near.json'))) if os.path.exists(os.path.join(CACHE, 'ghcn-near.json')) else {}
    N = len(season_days())
    out = {}
    for pid, p in P.items():
        fe, fc = os.path.join(CACHE, 'raw', f'era5-{pid}.json'), os.path.join(CACHE, 'raw', f'chirps-{pid}.json')
        if not os.path.exists(fe): continue
        e = json.load(open(fe, encoding='utf-8')); h = e['hourly']
        # per (season-year, day): ERA5 hourly summaries
        acc = {}
        for i, t in enumerate(h['time']):
            d = dt.date.fromisoformat(t[:10]); hr = int(t[11:13]); y0, k = dos(d)
            if y0 is None: continue
            a = acc.setdefault((y0, k), {'t': [], 'p': 0.0, 'pam': 0.0, 'cam': [], 'lam': [], 'gust': 0.0, 'snow': 0.0, 'first': None})
            T, pr, cc, g, sn = h['temperature_2m'][i], h['precipitation'][i] or 0, h['cloud_cover'][i], h['wind_gusts_10m'][i] or 0, h['snowfall'][i] or 0
            a['t'].append(T); a['p'] += pr; a['gust'] = max(a['gust'], g); a['snow'] += sn
            if 6 <= hr < 12: a['pam'] += pr; a['cam'].append(cc); a['lam'].append(h['cloud_cover_low'][i] or 0)
            if pr >= 0.3 and a['first'] is None: a['first'] = hr
        ch = json.load(open(fc)) if os.path.exists(fc) else {}
        chd = {}
        for iso, v in ch.items():
            y0, k = dos(dt.datetime.strptime(iso, '%m/%d/%Y').date())
            if y0 is not None and v is not None and v >= 0: chd[(y0, k)] = v
        # GHCN gauge: nearest within 15 km, and the stop is within 600 m height of it (else it measures another climate)
        gh = {}
        for dkm, sid, nm, el in near.get(pid, []):
            fg = os.path.join(CACHE, 'raw', f'ghcn-{sid}.csv')
            if dkm > 15 or abs(el - e.get('elevation', el)) > 600 or not os.path.exists(fg): continue
            for r in csv.DictReader(io.StringIO(open(fg, encoding='utf-8').read())):
                if not r.get('PRCP') or r['PRCP'].strip() == '': continue
                d = dt.date.fromisoformat(r['DATE']); y0, k = dos(d)
                if y0 is not None and y0 >= 2000: gh[(y0, k)] = int(r['PRCP'].strip()) / 10
            if gh: gh_src = f'{sid} {nm} ({dkm} km)'; break
        days = []
        W = 7   # ±7-day smoothing window: 10 seasons × 15 days = 150 samples a day
        for k in range(N):
            win = [(y, j) for y in YEARS for j in range(k - W, k + W + 1) if (y, j) in acc]
            if not win: days.append(None); continue
            A = [acc[x] for x in win]
            tmax = [max(a['t']) for a in A]; tmin = [min(a['t']) for a in A]
            cw = [chd[x] for x in win if x in chd]
            gw = [gh[x] for x in win if x in gh]
            day = {
                'tmax': round(stx.mean(tmax), 1), 'tmax_p90': round(sorted(tmax)[int(.9 * len(tmax))], 1), 'tmin': round(stx.mean(tmin), 1),
                'era5_wet': round(sum(a['p'] >= 1 for a in A) / len(A), 3),
                'era5_am_wet': round(sum(a['pam'] >= 0.5 for a in A) / len(A), 3),
                'clear_am': round(sum((stx.mean(a['cam']) if a['cam'] else 100) < 40 for a in A) / len(A), 3),
                'lowclear_am': round(sum((stx.mean(a['lam']) if a['lam'] else 100) < 30 and a['pam'] < 0.5 for a in A) / len(A), 3),
                'storm_pm': round(sum(a['first'] is not None and a['first'] >= 12 for a in A) / len(A), 3),
                'gust': round(stx.mean(a['gust'] for a in A), 1),
                'snow': round(sum(a['snow'] >= 1 for a in A) / len(A), 3),
                'hot': round(sum(t >= 30 for t in tmax) / len(tmax), 3),
            }
            if cw: day.update(chirps_wet=round(sum(v >= 1 for v in cw) / len(cw), 3), chirps_heavy=round(sum(v >= 10 for v in cw) / len(cw), 3), chirps_mm=round(stx.mean(cw), 2))
            # Gauges that miss many days mostly skip dry ones (SYNOP reports), which inflates the wet share: need ≥ 60 % of the 150 samples.
            if len(gw) >= 90: day.update(gauge_wet=round(sum(v >= 1 for v in gw) / len(gw), 3))
            days.append(day)
        out[pid] = {**p, 'elev': e.get('elevation'), 'gauge': gh_src if gh else None, 'days': days}
        print(pid, 'ok', 'chirps' if chd else 'no-chirps', 'gauge' if gh else '')
    json.dump({'season_start': '12-01', 'days': N, 'points': out}, open(os.path.join(CACHE, 'climo.json'), 'w', encoding='utf-8'), ensure_ascii=False)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'build'
    if cmd == 'fetch':
        SRC = os.environ.get('SRC', 'all')   # era5 | chirps | all: run the two sources in parallel processes
        P = json.load(open(os.path.join(CACHE, 'points.json'), encoding='utf-8'))
        ids = sys.argv[2:] or list(P)
        near = json.load(open(os.path.join(CACHE, 'ghcn-near.json'))) if os.path.exists(os.path.join(CACHE, 'ghcn-near.json')) else {}
        for pid in ids:
            p = P[pid]
            try:
                if SRC in ('all', 'era5'): fetch_era5(pid, p)
                if SRC in ('all', 'chirps'):
                    fetch_chirps(pid, p)
                    for dkm, sid, nm, el in near.get(pid, []):
                        if dkm <= 15: fetch_ghcn(sid)
                print('fetched', pid, flush=True)
            except Exception as ex:
                print('FAILED', pid, ex, flush=True)
    else:
        build()
