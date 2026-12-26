#!/usr/bin/env python3
"""When in the day does it rain? Hourly airport weather reports (METAR) from the Iowa Environmental Mesonet archive.

  python3 tools/latam/metar_rain_hours.py SLLP:-4 SPJL:-5 SPZO:-5 [--months 1,2,3] [--years 2012-2026] [--cache DIR]

Each argument is ICAO:UTC-offset. For every station and month it prints, over all days with enough daytime reports:
  wet     share of days with any rain/drizzle/snow/hail report between 06:00 and 22:00 local
  am-dry  share of days with none between 06:00 and 12:00        to14 / to16: none between 06:00 and 14:00 / 16:00
  washout share of days with precipitation in at least three of the four blocks 06-10, 10-14, 14-18, 18-22
  first   median local hour of the first precipitation report on wet days       thunder: share of days with a TS report
"Vicinity" codes (VCSH, VCTS) are not counted. A day needs at least 5 reports between 06:00 and 14:00 local to count.
Source: https://mesonet.agron.iastate.edu/request/download.phtml (one request per station; cached).
"""
import sys, os, csv, io, re, time, argparse, statistics, urllib.request, datetime as dt, collections

def fetch(icao, y1, y2, cache):
    f = os.path.join(cache, f'metar-{icao}-{y1}-{y2}.csv')
    if not os.path.exists(f):
        url = ('https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=%s&data=wxcodes&year1=%d&month1=1&day1=1&year2=%d&month2=12&day2=31'
               '&tz=Etc%%2FUTC&format=onlycomma&latlon=no&elev=no&missing=M&trace=T&direct=no&report_type=3&report_type=4') % (icao, y1, y2)
        req = urllib.request.Request(url, headers={'User-Agent': 'weather-normals-study'})
        with urllib.request.urlopen(req, timeout=300) as r: txt = r.read().decode('utf-8', 'replace')
        open(f, 'w').write(txt); time.sleep(2)
    return open(f).read()

PRECIP = re.compile(r'(RA|DZ|SN|GR|GS|PL|SG|IC|UP)')
def analyse(txt, off, months):
    days = collections.defaultdict(lambda: collections.defaultdict(list))   # (y,m,d) -> hour -> [bool precip], and thunder
    thunder = collections.defaultdict(bool)
    for row in csv.DictReader(io.StringIO(txt)):
        try: t = dt.datetime.strptime(row['valid'], '%Y-%m-%d %H:%M') + dt.timedelta(hours=off)
        except Exception: continue
        if t.month not in months: continue
        codes = [c for c in (row.get('wxcodes') or '').split() if c != 'M' and not c.startswith('VC')]
        p = any(PRECIP.search(c) for c in codes)
        k = (t.year, t.month, t.day); days[k][t.hour].append(p)
        if any('TS' in c for c in codes): thunder[k] = True
    out = {}
    for m in months:
        n = wet = am = t14 = t16 = wash = th = 0; firsts = []
        for k, hrs in days.items():
            if k[1] != m: continue
            if sum(1 for h in hrs if 6 <= h < 14) < 5: continue
            n += 1
            wet_hours = sorted(h for h, v in hrs.items() if any(v) and 6 <= h < 22)
            if wet_hours: wet += 1; firsts.append(wet_hours[0])
            if not any(6 <= h < 12 for h in wet_hours): am += 1
            if not any(6 <= h < 14 for h in wet_hours): t14 += 1
            if not any(6 <= h < 16 for h in wet_hours): t16 += 1
            blocks = sum(1 for a in (6, 10, 14, 18) if any(a <= h < a + 4 for h in wet_hours))
            if blocks >= 3: wash += 1
            if thunder[k]: th += 1
            # evening coverage note: stations that stop reporting early undercount 'wet'
        late = statistics.mean([1 if any(18 <= h < 22 for h in hrs) else 0 for k, hrs in days.items() if k[1] == m and sum(1 for h in hrs if 6 <= h < 14) >= 5] or [0])
        out[m] = dict(n=n, wet=wet, am=am, t14=t14, t16=t16, wash=wash, th=th, first=(statistics.median(firsts) if firsts else None), late=late)
    return out

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('stations', nargs='+'); ap.add_argument('--months', default='1,2,3'); ap.add_argument('--years', default='2012-2026')
    ap.add_argument('--cache', default=os.path.expanduser('~/.cache/sabbatical-weather'))
    a = ap.parse_args(); os.makedirs(a.cache, exist_ok=True)
    months = [int(x) for x in a.months.split(',')]; y1, y2 = [int(x) for x in a.years.split('-')]
    MN = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
    print(f"{'station':8}{'month':6}{'days':>6}{'wet':>6}{'am-dry':>8}{'to14':>6}{'to16':>6}{'washout':>9}{'thunder':>9}{'first':>7}{'evening reports':>17}")
    for s in a.stations:
        icao, off = s.split(':'); off = int(off)
        r = analyse(fetch(icao, y1, y2, a.cache), off, months)
        for m in months:
            x = r[m]; n = x['n'] or 1
            pc = lambda v: f"{100 * v / n:.0f}%"
            print(f"{icao:8}{MN[m-1]:6}{x['n']:>6}{pc(x['wet']):>6}{pc(x['am']):>8}{pc(x['t14']):>6}{pc(x['t16']):>6}{pc(x['wash']):>9}{pc(x['th']):>9}{(str(x['first']) if x['first'] is not None else '-'):>7}{100 * x['late']:>16.0f}%")
