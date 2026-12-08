# Score LatAm route orders on climate, using the per-day climatology from weather_study.py (climo.json).
#
# Each region is a block of stays (nights) with its own weather points: where you sleep, and the hike or pass a
# particular day depends on. A route = Day-1 calendar date + an ordered list of blocks + the transfer days between them.
# For every night/day the score looks up that calendar day's climatology at the right point, so the same block scores
# differently in December than in February.
#
# Metrics (matching what the traveller ranked, Dec 2026):
#   rain    expected rain days, CHIRPS ≥ 1 mm (gauge where there is one), over every night in the block
#   hike    chance the key hike/summit day has a clear, dry morning (ERA5 low cloud < 30 % and < 0.5 mm, 06–12 h)
#   heat    expected days with a high ≥ 30 °C (and mean high over the block)
#   close   closure risk on weather-sensitive legs: heavy-rain days (CHIRPS ≥ 10 mm) on mudslide roads, snow days on passes
# Usage:
#   python tools/latam/weather_route_score.py               # score the candidate orders, print a table
#   python tools/latam/weather_route_score.py --json OUT    # also dump per-block detail
import json, os, sys, datetime as dt, itertools

CACHE = os.path.join(os.environ.get('LOCALAPPDATA') or os.path.expanduser('~/.cache'), 'sabbatical-weather')
C = json.load(open(os.path.join(CACHE, 'climo.json'), encoding='utf-8'))['points']
DAY1 = dt.date(2026, 12, 10)          # schedule.json start; only used to look up the season's climatology


def idx(d):
    """Day-of-season index (1 Dec = 0) for a calendar date in Dec–Apr."""
    md = dt.date(2001 if d.month == 12 else 2002, d.month, min(d.day, 28) if d.month == 2 else d.day)
    return max(0, min(135, (md - dt.date(2001, 12, 1)).days))


def wet(p, i):
    d = C[p]['days'][i]
    return d.get('gauge_wet', d.get('chirps_wet', d['era5_wet']))


def get(p, i, k, default=0.0):
    return C[p]['days'][i].get(k, default)


# Blocks: (key, label, [(bed point, nights)], [(hike point, day offset inside the block)], closure legs [(point, kind)])
# kind: 'mud' = heavy rain cuts the road · 'snow' = snow closes the pass
B = {
 'chile':    ('Central Chile (Santiago, Valparaíso, Cajón)', [('santiago', 3), ('valparaiso', 3), ('banos-morales', 3)], [('el-morado', 7)], []),
 'mendoza':  ('Mendoza Andes (Uspallata, Las Vegas)', [('uspallata', 3), ('las-vegas', 4)], [('confluencia', 2)], [('cristo-redentor', 'snow')]),
 'nwa':      ('NW Argentina (Cafayate, Salta, Quebrada, Iruya)', [('cafayate', 3), ('salta', 3), ('tilcara', 3), ('iruya', 2), ('purmamarca', 1)], [('hornocal', 9)], [('iruya', 'mud'), ('tilcara', 'mud')]),
 'atacama':  ('Atacama + Uyuni tour', [('san-pedro', 4), ('laguna-colorada', 1), ('salar-incahuasi', 1)], [('cerro-toco', 3)], [('paso-jama', 'snow')]),
 'bolivia':  ('Bolivia (Potosí, Sucre, La Paz, Isla del Sol)', [('potosi', 2), ('sucre', 4), ('la-paz', 5), ('isla-del-sol', 1)], [('maragua', 3), ('pico-austria', 8), ('la-cumbre', 9)], [('la-cumbre', 'mud'), ('sucre', 'mud')]),
 'peru':     ('Southern Peru (Puno, Colca, Arequipa)', [('puno', 1), ('chivay', 2), ('arequipa', 2)], [('sangalle', 2)], [('chivay', 'mud')]),
 'panama':   ('Panama (city, San Blas, Boquete)', [('panama-city', 2), ('san-blas', 1), ('boquete', 4)], [('baru', 5)], []),
 'costa':    ('Costa Rica (Chirripó, Dota, Monteverde)', [('san-gerardo-rivas', 4), ('dota', 2), ('monteverde', 3)], [('chirripo', 3)], []),
 'nica':     ('Nicaragua (Ometepe, Granada, Miraflor, Estelí, León)', [('ometepe', 3), ('granada', 1), ('miraflor', 2), ('esteli', 2), ('leon', 1)], [('concepcion', 1)], []),
 'guate':    ('Guatemala (Antigua, Acatenango, Xela, trek, Atitlán)', [('antigua', 2), ('acatenango', 1), ('xela', 2), ('xela-trek', 2), ('atitlan', 2)], [('acatenango', 2), ('volcan-san-pedro', 8)], []),
 # alternatives that can be swapped in
 'lima-coast': ('Peru coast (Huacachina, Paracas, Lima)', [('huacachina', 3), ('lima', 1)], [], []),
 'serena':   ('La Serena + Elqui', [('la-serena', 3)], [], []),
 'lircay':   ('Altos de Lircay', [('lircay', 3)], [('lircay', 1)], []),
 'pucon':    ('Pucón', [('pucon', 4)], [('pucon', 2)], []),
 'tdp':      ('Torres del Paine W', [('torres-del-paine', 5)], [('torres-del-paine', 2)], []),
 'cordoba':  ('Córdoba sierras', [('cordoba', 4)], [], []),
 'cusco':    ('Cusco (Sacred Valley)', [('cusco', 4)], [], []),
 'honduras': ('Honduras (Copán, Yojoa, Utila)', [('copan', 2), ('yojoa', 2), ('utila', 3)], [], []),
 'cr-north': ('Costa Rica north (Arenal, Rincón)', [('la-fortuna', 3), ('rincon', 2)], [('rincon', 1)], []),
}
# transfer days between consecutive blocks (night buses, flights). Default 0: the move happens on a stay's last day.
FLY = {('peru', 'panama'): 0, ('chile', 'panama'): 1, ('guate', 'chile'): 1}


def score(order, day1=DAY1):
    day = 1; tot = dict(rain=0.0, nights=0, hike=[], heat=0.0, tmax=[], close=0.0); blocks = []
    for n, k in enumerate(order):
        if n and (order[n - 1], k) in FLY: day += FLY[(order[n - 1], k)]
        label, beds, hikes, legs = B[k]
        start = day; brain = bheat = 0.0; btmax = []
        for p, nights in beds:
            for j in range(nights):
                i = idx(day1 + dt.timedelta(days=day - 1 + j))
                brain += wet(p, i); bheat += get(p, i, 'hot'); btmax.append(get(p, i, 'tmax'))
            day += nights
        bh = []
        for p, off in hikes:
            i = idx(day1 + dt.timedelta(days=start - 1 + off))
            bh.append((p, round(get(p, i, 'lowclear_am'), 2), round(wet(p, i), 2)))
        bclose = 0.0
        for p, kind in legs:
            i0 = idx(day1 + dt.timedelta(days=start - 1))
            if kind == 'snow': bclose += get(p, i0, 'snow')
            else: bclose += sum(get(p, idx(day1 + dt.timedelta(days=start - 1 + j)), 'chirps_heavy') for j in range(day - start))
        tot['rain'] += brain; tot['nights'] += day - start; tot['hike'] += [h[1] for h in bh]; tot['heat'] += bheat; tot['tmax'] += btmax; tot['close'] += bclose
        blocks.append(dict(block=k, label=label, days=(start, day), rain_days=round(brain, 1), rain_pct=round(100 * brain / max(1, day - start)),
                           hikes=bh, hot_days=round(bheat, 1), tmax=round(sum(btmax) / len(btmax), 1), close=round(bclose, 2)))
    s = dict(order=order, home=day, rain=round(tot['rain'], 1), rain_pct=round(100 * tot['rain'] / tot['nights']),
             hike_clear=round(sum(tot['hike']) / len(tot['hike']), 2), hot_days=round(tot['heat'], 1), tmax=round(sum(tot['tmax']) / len(tot['tmax']), 1),
             close=round(tot['close'], 2), blocks=blocks)
    # One number to rank by, per 10 nights so shorter routes don't win by being short (weights follow the traveller's
    # priorities, Dec 2026: clear summit mornings and few rain days first, then heat, then road and pass closures).
    per = 10 / tot['nights']
    s['score'] = round(per * (s['rain'] + 0.7 * s['hot_days'] + 3 * s['close']) + 10 * (1 - s['hike_clear']), 2)
    return s


CORE = ['chile', 'mendoza', 'nwa', 'atacama', 'bolivia', 'peru', 'panama', 'costa', 'nica', 'guate']
# Orders that keep the fixed start (Day 1 = landing in Santiago) and ≈ 88 days. Extra flight days are in FLY.
FLY.update({('chile', 'peru'): 1, ('mendoza', 'panama'): 1, ('guate', 'peru'): 1, ('nwa', 'panama'): 1, ('atacama', 'panama'): 1,
            ('nica', 'peru'): 1, ('mendoza', 'atacama'): 1})
CANDIDATES = {
 'A · current plan': CORE,
 'B · Central America first (fly SCL → PTY after Chile), then the Andes north → south, home from Santiago':
     ['chile', 'panama', 'costa', 'nica', 'guate', 'peru', 'bolivia', 'atacama', 'nwa', 'mendoza'],
 'C · Andes reversed: Chile → ✈ Arequipa → Bolivia → Uyuni → Atacama → NW Argentina → Mendoza → ✈ Panama':
     ['chile', 'peru', 'bolivia', 'atacama', 'nwa', 'mendoza', 'panama', 'costa', 'nica', 'guate'],
 'D · current, Central America reversed (Guatemala → Panama)': ['chile', 'mendoza', 'nwa', 'atacama', 'bolivia', 'peru', 'guate', 'nica', 'costa', 'panama'],
 'E · current minus NW Argentina (bus Mendoza → San Pedro), +12 days to Peru coast + Honduras':
     ['chile', 'mendoza', 'atacama', 'bolivia', 'peru', 'lima-coast', 'panama', 'costa', 'nica', 'honduras', 'guate'],
 'F · Atacama first: Chile → ✈ Calama → Atacama/Uyuni → Bolivia → Peru → ✈ Panama …, NW Argentina dropped':
     ['chile', 'atacama', 'bolivia', 'peru', 'lima-coast', 'panama', 'costa', 'cr-north', 'nica', 'guate'],
}
FLY.update({('chile', 'atacama'): 1, ('bolivia', 'panama'): 0, ('guate', 'bolivia'): 1, ('guate', 'atacama'): 1})
CANDIDATES.update({
 'G · Central America in the middle, Peru + Bolivia last (home from La Paz)': ['chile', 'mendoza', 'nwa', 'atacama', 'panama', 'costa', 'nica', 'guate', 'peru', 'bolivia'],
 'H · Central America in the middle, then Peru → Bolivia → Uyuni → Atacama last': ['chile', 'mendoza', 'nwa', 'panama', 'costa', 'nica', 'guate', 'peru', 'bolivia', 'atacama'],
 'J · drop southern Peru (✈ La Paz → Panama), add Honduras': ['chile', 'mendoza', 'nwa', 'atacama', 'bolivia', 'panama', 'costa', 'nica', 'honduras', 'guate'],
 'K · drop NW Argentina (Mendoza → ✈ Calama), add Honduras': ['chile', 'mendoza', 'atacama', 'bolivia', 'peru', 'panama', 'costa', 'nica', 'honduras', 'guate'],
})


def shift_test(order=CORE, deltas=(-14, -7, 7, 14)):
    """Climate of each block if it alone happened N days earlier or later (others fixed): where is the plan in a bad window?"""
    base = score(order); out = []
    for blk in base['blocks']:
        k = blk['block']; s0, e0 = blk['days']; row = {'block': k, 'label': blk['label'], 'days': (s0, e0), 'base_rain_pct': blk['rain_pct'],
                                                        'base_hike': [h[1] for h in blk['hikes']]}
        for dlt in deltas:
            sub = score([k], day1=DAY1 + dt.timedelta(days=s0 - 1 + dlt))['blocks'][0]
            row[dlt] = (sub['rain_pct'], [h[1] for h in sub['hikes']], sub['hot_days'])
        out.append(row)
    return out


if __name__ == '__main__':
    res = [(name, score(o)) for name, o in CANDIDATES.items()]
    res.sort(key=lambda x: x[1]['score'])
    print(f"{'route':70} home  rain%  hikeOK  hot  close  score")
    for name, s in res:
        print(f"{name[:70]:70} {s['home']:4}  {s['rain_pct']:4}%  {s['hike_clear']:.2f}  {s['hot_days']:4}  {s['close']:5}  {s['score']}")
    print()
    print('Shift test: each block alone moved N days (rain % of nights · clear-morning odds on its hike days)')
    for r in shift_test():
        cells = '  '.join(f"{d:+d}: {r[d][0]:3}% {r[d][1]}" for d in (-14, -7, 7, 14))
        print(f"{r['label'][:44]:44} Day {r['days'][0]:2}–{r['days'][1]:2}  now {r['base_rain_pct']:3}% {r['base_hike']}  |  {cells}")
    if '--json' in sys.argv:
        json.dump([{'name': n, **s} for n, s in res], open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
