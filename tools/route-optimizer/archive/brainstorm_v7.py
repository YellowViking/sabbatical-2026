# Route brainstorm v7 (LatAm, 6 Dec 2026): the user now flies Seattle → SANTIAGO (Alaska award, lands ≈ Thu 10 Dec).
# Same scoring as brainstorm_v5.py, plus two southern-Chile regions (Torres del Paine, the Lakes District) with
# Chile's summer-holiday crowd peak (Jan–Feb), a fixed start (Day 1 = 10 Dec) and a SOUTH chain reached by air.
# Weather for the new regions: Open-Meteo 2016–25 (6 Dec): Puerto Natales/Torres del Paine 62/65/61/66 % rain days
# Dec–Mar; Pucón/Puerto Varas/Chiloé ≈ 37/30/29/36 %.
# Run: python3 tools/route-optimizer/brainstorm_v7.py     (env: HR, VISITED, PEAK, BUFFER, MUSTADD, DROP, DAYS, START, END)
import itertools, math, os, datetime as dt
D_ = dt.date
# name: (wet-day % Dec,Jan,Feb,Mar — Open-Meteo 2016-25, day ≥1 mm, averaged over the named places)
#   Titicaca and S Peru use STATION normals instead (24 Nov): reanalysis overstated them badly. Copacabana SENAMHI rain days
#   13.0/19.4/13.6/13.3 (Dec–Mar) vs 81–93% in Open-Meteo; Arequipa WMO 4/28/36/21 mm and 18 rain days a YEAR vs 102 mm in Jan;
#   Colca (Chivay) 54/115/117/86 mm., typical days, (lat,lon), highland, new country, peak periods
R = {
 'Bahia (Salvador, Boipeba/Morerê, Chapada)': ((50,61,58,59),10, (-12.97,-39.5), False, True,  [(D_(2026,12,20), D_(2027,2,10))]),  # a friend's tip, 24 Nov: Morerê (Boipeba) + Chapada
 'Bahia lite (Salvador, Chapada)':            ((50,61,58,59), 7, (-12.6,-40.4), False, True,  [(D_(2026,12,20), D_(2027,2,10))]),  # city + mountains; no 2nd island (Ilha Grande is the beach)
 'Rio–São Paulo (Rio, Ilha Grande, Paraty, SP)': ((61,67,64,57), 9, (-23.0,-44.5), False, True,  [(D_(2026,12,20), D_(2027,2,10))]),
 'Iguaçu (+ Curitiba)':                      ((45,53,46,42), 3, (-25.55,-54.58),False, True,  [(D_(2026,12,20), D_(2027,2,10))]),
 'Paraguay (Asunción, Encarnación)':         ((37,41,38,37), 4, (-26.3,-56.7),  False, True,  []),
 'Buenos Aires':                             ((26,27,25,29), 3, (-34.6,-58.4),  False, False, []),
 'Uruguay (Colonia, Montevideo, Cabo Polonio)': ((28,30,35,35), 6, (-34.6,-55.5), False, True, [(D_(2026,12,24), D_(2027,2,15))]),
 'Central Chile (Santiago, Valparaíso)':     ((3,2,2,3),     5, (-33.2,-71.1),  False, True,  []),
 'Patagonia (Torres del Paine W, Natales)':  ((62,65,61,66), 7, (-51.7,-72.5),  False, True,  [(D_(2027,1,1), D_(2027,3,1))]),  # fly SCL⇄PUQ; Chilean holiday crowds Jan–Feb
 'Chile Lakes (Pucón, Puerto Varas, Chiloé)': ((37,30,29,36), 7, (-40.5,-72.6), False, True,  [(D_(2027,1,1), D_(2027,3,1))]),
 'Córdoba + Sierras (Mendoza = transit)':    ((36,45,42,40), 5, (-31.4,-64.4),  False, False, [(D_(2027,1,1), D_(2027,2,15))]),   # Argentine January holidays fill the Sierras   # replaces Mendoza (visited); Feb/Mar wet % estimated
 'NW Argentina (Salta, Jujuy, Cafayate)':    ((61,67,63,54), 7, (-24.5,-65.5),  True,  False, []),
 'Atacama + Uyuni':                          ((16,33,37,18), 8, (-21.5,-67.5),  True,  True,  []),
 'Bolivia cities (Sucre, Potosí, La Paz)':   ((69,75,78,70), 7, (-18,-66.5),    True,  True,  []),
 'Titicaca (Copacabana, Puno)':              ((42,63,49,43), 2, (-16,-69.5),    True,  True,  []),
 'S Peru highlands (Arequipa, Colca)':       ((19,38,43,34), 4, (-16,-71.6),    True,  False, []),
 'Peru coast (Huacachina, Paracas, Lima)':   ((3,13,17,8),   5, (-13.9,-76),    False, False, []),
 'Panama':                                   ((63,35,22,26), 6, (9,-79.5),      False, True,  [(D_(2026,12,20), D_(2027,1,5))]),
 'Costa Rica':                               ((67,57,50,52),10, (10,-84.3),     False, True,  [(D_(2026,12,20), D_(2027,1,5))]),
 'Nicaragua':                                ((41,28,22,23),14, (12.4,-86.5),   False, True,  [(D_(2026,12,20), D_(2027,1,5))]),
 'Honduras (Copán, Utila)':                  ((62,49,42,33), 8, (15.5,-88),     False, True,  []),
}
MUST = {'Central Chile (Santiago, Valparaíso)','Atacama + Uyuni','Bolivia cities (Sucre, Potosí, La Paz)','Costa Rica','Nicaragua'}
for r in filter(None, os.environ.get('MUSTADD','').split(',')): MUST.add(next(k for k in R if k.startswith(r)))
for r in filter(None, os.environ.get('DROP','').split(',')): R.pop(next(k for k in R if k.startswith(r)))
for kv in filter(None, os.environ.get('DAYS','').split(',')):
    k, v = kv.split('='); k = next(x for x in R if x.startswith(k)); R[k] = R[k][:1] + (int(v),) + R[k][2:]
CHAINS = {  # each chain runs in this order or reversed, skipping unselected regions; chains are permuted
 'EAST':  ['Bahia (Salvador, Boipeba/Morerê, Chapada)','Bahia lite (Salvador, Chapada)','Rio–São Paulo (Rio, Ilha Grande, Paraty, SP)','Iguaçu (+ Curitiba)','Paraguay (Asunción, Encarnación)','Buenos Aires',
           'Uruguay (Colonia, Montevideo, Cabo Polonio)'],
 'SOUTH': ['Patagonia (Torres del Paine W, Natales)','Chile Lakes (Pucón, Puerto Varas, Chiloé)'],
 'CHILE': ['Córdoba + Sierras (Mendoza = transit)','Central Chile (Santiago, Valparaíso)'],
 'ANDES': ['NW Argentina (Salta, Jujuy, Cafayate)','Atacama + Uyuni','Bolivia cities (Sucre, Potosí, La Paz)','Titicaca (Copacabana, Puno)',
           'S Peru highlands (Arequipa, Colca)','Peru coast (Huacachina, Paracas, Lima)'],
 'CA':    ['Panama','Costa Rica','Nicaragua','Honduras (Copán, Utila)'],
}
CHAINS = {c: [r for r in v if r in R] for c, v in CHAINS.items()}
START = D_.fromisoformat(os.environ.get('START','2026-12-10')); START_MAX = START; END = D_.fromisoformat(os.environ.get('END','2027-03-12')); BUFFER = int(os.environ.get('BUFFER', 12)); STEP = 2
HR = float(os.environ.get('HR', 0.5)); PEAK = float(os.environ.get('PEAK', 0.5)); KM_COST = 2/1000
VALUE = {True: 1.0, False: float(os.environ.get('VISITED', 0.8))}
HOME = (47.6,-122.3)
def km(a, b):
    (la1,lo1),(la2,lo2) = a,b; p = math.pi/180
    return 6371*2*math.asin(math.sqrt(math.sin((la2-la1)*p/2)**2+math.cos(la1*p)*math.cos(la2*p)*math.sin((lo2-lo1)*p/2)**2))
NDAYS = (END-START).days + 40; mon = {12:0,1:1,2:2,3:3}
wetp, peakp = {}, {}
for r,(w,_,_,hi,_,pk) in R.items():
    a, b = [0.0], [0.0]
    for i in range(NDAYS):
        d = START + dt.timedelta(days=i)
        a.append(a[-1] + w[mon.get(d.month,3)]/100*(HR if hi else 1)); b.append(b[-1] + any(s <= d < e for s,e in pk))
    wetp[r], peakp[r] = a, b
def evaluate(seq, off):
    day = off; wet = peak = tot = 0; prev = HOME; legs = []
    for r in seq:
        k = km(prev, R[r][2]); tot += k
        if k > 1500: day += 1
        n = R[r][1]; wet += wetp[r][day+n]-wetp[r][day]; peak += peakp[r][day+n]-peakp[r][day]
        legs.append((r, day, day+n)); day += n; prev = R[r][2]
    return wet, peak, tot + km(prev, HOME), day, legs
optional = [r for r in R if r not in MUST]
limit = (END-START).days + 1 - BUFFER
CHI = ('Central Chile','Patagonia','Chile Lakes')
first_ok = lambda s: s[0].startswith(CHI)
has = lambda s, p: any(x.startswith(p) for x in s)
SCEN = {'Santiago entry, best overall': lambda s: first_ok(s),
        'Santiago entry + Patagonia': lambda s: first_ok(s) and has(s, 'Patagonia'),
        'Santiago entry + Patagonia first (Dec)': lambda s: first_ok(s) and s[0].startswith('Patagonia'),
        'Santiago entry + Brazil (Rio corridor)': lambda s: first_ok(s) and has(s, 'Rio'),
        'Santiago entry + Uruguay': lambda s: first_ok(s) and has(s, 'Uruguay'),
        'Santiago entry + Brazil + Uruguay + Paraguay': lambda s: first_ok(s) and has(s, 'Rio') and has(s, 'Uruguay') and has(s, 'Paraguay'),
        'Santiago entry, Central America last': lambda s: first_ok(s) and s[-1] in CHAINS['CA'] and not has(s, 'Rio'),
        'Santiago entry, Brazil last (home from Rio)': lambda s: first_ok(s) and (s[-1].startswith('Rio') or s[-1].startswith('Iguaçu'))}
best = {k: None for k in SCEN}
for mask in range(1 << len(optional)):
    sel = MUST | {optional[i] for i in range(len(optional)) if mask >> i & 1}
    if sum(R[r][1] for r in sel) > limit: continue
    value = sum(R[r][1]*VALUE[R[r][4]] for r in sel)
    units = [c for c in CHAINS if any(r in sel for r in CHAINS[c])]
    for perm in itertools.permutations(units):
        for ds in itertools.product([0,1], repeat=len(perm)):
            seq = []
            for c, d in zip(perm, ds):
                ch = [r for r in CHAINS[c] if r in sel]; seq += ch if d == 0 else ch[::-1]
            tags = [k for k,f in SCEN.items() if f(seq)]
            for off in range(0, (START_MAX-START).days+1, STEP):
                wet, peak, tot, end, legs = evaluate(seq, off)
                if end > limit: continue
                score = value - wet - PEAK*peak - KM_COST*tot
                for k in tags:
                    if best[k] is None or score > best[k][0]: best[k] = (score, wet, peak, tot, off, end, legs, sel)
fmt = lambda o: (START+dt.timedelta(days=o)).strftime('%d %b')
print(f"limit {limit} days of typical stays (window {START:%d %b}–{END:%d %b}, {BUFFER}-day floating buffer); HR={HR} PEAK={PEAK} VISITED={VALUE[False]}")
for k, b in best.items():
    if not b: print(f"\n{k}: no feasible plan"); continue
    score, wet, peak, tot, off, end, legs, sel = b
    print(f"\n{k}: score {score:.1f} | {sum(R[r][1] for r in sel)} days | wet {wet:.1f} | peak days {peak:.0f} | ≈{tot:,.0f} km | {fmt(off)} → {fmt(end)} | dropped: "
          + (', '.join(r.split(' (')[0] for r in optional if r not in sel) or '—'))
    for r, s, e in legs: print(f"   {fmt(s)} → {fmt(e)}  {r}")
