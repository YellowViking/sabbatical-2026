# LatAm v7 route OPTIONS map (7 Dec 2026): the parts every option shares in grey, each option's own legs in colour,
# Honduras as a dotted optional extension. Reuses land + CSS from latam_plan_map.py. Usage:
#   python3 tools/route-map/latam_options_map.py /tmp/countries.geojson trips/latam/history/latam-options-map.svg
import sys, os, math
SRC = open(os.path.join(os.path.dirname(__file__), 'latam_plan_map.py')).read()
exec(SRC[:SRC.index("o=[f'<svg")])            # g (geojson), land_paths, ring_path, CSS, …
OUT = sys.argv[2]
LO0, LO1, LA0, LA1 = -97.0, -55.5, -36.6, 17.4
W2 = 760; K2 = math.cos(math.radians(-10)); SX2 = W2 / ((LO1 - LO0) * K2); T2 = 58; HM = (LA1 - LA0) * SX2; H2 = int(T2 + HM + 150)
def Q(la, lo): return ((lo - LO0) * K2 * SX2, T2 + (LA1 - la) * SX2)
C = dict(SCL=(-33.45,-70.66), VAP=(-33.05,-71.62), CAJ=(-33.82,-70.06), LIR=(-35.6,-71.07), SER=(-29.9,-71.25), VIC=(-30.03,-70.71),
         CJC=(-22.46,-68.93), SPA=(-22.91,-68.2), USP=(-32.59,-69.35), MDZ=(-32.89,-68.84), CAF=(-26.07,-65.98), SLA=(-24.79,-65.41),
         TIL=(-23.58,-65.4), IRU=(-22.79,-65.21), PUR=(-23.74,-65.5), UYU=(-20.46,-66.82), POT=(-19.58,-65.75), SUC=(-19.04,-65.26),
         LPB=(-16.5,-68.15), CPC=(-16.17,-69.09), PUN=(-15.84,-70.02), CHV=(-15.64,-71.6), AQP=(-16.4,-71.54), PTY=(8.98,-79.52),
         BOQ=(8.78,-82.44), SGR=(9.47,-83.58), UVI=(9.16,-83.75), MTV=(10.3,-84.82), FOR=(10.47,-84.64), RIN=(10.76,-85.35),
         SJS=(11.25,-85.87), OME=(11.5,-85.6), GRA=(11.93,-85.96), LEO=(12.43,-86.88), EST=(13.09,-86.35), MGA=(12.14,-86.25),
         COP=(14.84,-89.15), YOJ=(14.87,-87.98), LCE=(15.77,-86.79), UTI=(16.1,-86.93), RTB=(16.32,-86.52),
         ANT=(14.56,-90.73), ATI=(14.74,-91.16), GUA=(14.63,-90.51))
LEGS = [  # (style, waypoints, fly?)
 ('all', ['SCL','VAP','SCL','CAJ','SCL'], False),
 ('all', ['SPA','UYU','POT','SUC','LPB','CPC','PUN','CHV','AQP'], False), ('all', ['AQP','PTY'], True),
 ('all', ['PTY','BOQ','SGR','UVI','MTV','FOR','RIN','SJS','OME','GRA','LEO','EST'], False),
 ('o1', ['SCL','LIR','SCL','SER','VIC','SER','CJC','SPA'], False),
 ('o2', ['SCL','USP','MDZ','CAF','SLA','TIL','IRU','TIL','PUR','SPA'], False),
 ('end12', ['EST','MGA'], False), ('o3', ['EST','COP','ANT','ATI','GUA'], False),
 ('hn', ['EST','COP','YOJ','LCE','UTI','RTB'], False),
]
STY = {'all': ('#6b6b6b', '', 3.0), 'o1': ('#1565c0', '', 3.6), 'o2': ('#e65100', '', 3.6), 'end12': ('#6b6b6b', '', 3.0),
       'o3': ('#2e7d32', '', 3.6), 'hn': ('#8e8e8e', '2 5', 2.4)}
LAB = {  # code: (label, dx, dy, anchor, colour key)
 'SCL':('Santiago · 🎄 option 1',-9,4,'end','o1'), 'VAP':('Valparaíso',-9,-6,'end','all'), 'CAJ':('Cajón del Maipo',9,10,'start','all'),
 'LIR':('Altos de Lircay',-9,4,'end','o1'), 'SER':('La Serena + Elqui',-9,4,'end','o1'), 'SPA':('San Pedro · 🎆 option 1',-10,10,'end','all'),
 'USP':('Uspallata · Aconcagua',9,-6,'start','o2'), 'MDZ':('Mendoza · 🎄 option 2',9,8,'start','o2'), 'CAF':('Cafayate',9,4,'start','o2'),
 'SLA':('Salta · 🎆 option 2',9,4,'start','o2'), 'TIL':('Quebrada de Humahuaca',9,2,'start','o2'), 'UYU':('Uyuni',9,8,'start','all'),
 'SUC':('Sucre, Potosí',9,6,'start','all'), 'LPB':('La Paz',9,2,'start','all'), 'PUN':('Titicaca',-6,-9,'end','all'),
 'AQP':('Arequipa, Colca',-9,8,'end','all'), 'PTY':('Panama',9,10,'start','all'), 'SGR':('Costa Rica',-10,12,'end','all'),
 'OME':('Nicaragua',-10,4,'end','all'), 'MGA':('✈ home (options 1, 2)',10,6,'start','end12'), 'GUA':('✈ home (option 3)',-4,18,'end','o3'),
 'ATI':('Atitlán, Acatenango',2,-12,'start','o3'), 'COP':('Copán',8,12,'start','all'), 'UTI':('Utila · ✈ Roatán',9,-4,'start','hn'),
}
def pl(codes): return ' '.join(f'{Q(*C[c])[0]:.1f},{Q(*C[c])[1]:.1f}' for c in codes)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" width="{W2}" height="{H2}" font-family="system-ui, -apple-system, \'Segoe UI\', sans-serif">',
     '<title>LatAm v7 route options: 1) Chile coast north, 2) over the Andes to Mendoza and NW Argentina, 3) option 1 ending in Guatemala; Honduras optional</title>',
     f'<style>{CSS}</style>', f'<rect width="{W2}" height="{H2}" class="page"/>', f'<rect x="0" y="{T2}" width="{W2}" height="{HM:.0f}" class="surface"/>',
     f'<clipPath id="m"><rect x="0" y="{T2}" width="{W2}" height="{HM:.0f}"/></clipPath><g clip-path="url(#m)">']
for name, d in land_paths(Q, (LO0, LO1, LA0, LA1)): o.append(f'<path class="land" d="{d}"><title>{name}</title></path>')
for name, la, lo in [('CHILE',-27.5,-72.6),('ARGENTINA',-30,-64),('BOLIVIA',-17.2,-63.3),('PERU',-10,-75),('BRAZIL',-11,-58.5)]:
    x, y = Q(la, lo); o.append(f'<text x="{x:.0f}" y="{y:.0f}" class="ink3 t-country" text-anchor="middle">{name}</text>')
o.append('</g>')
for sty, codes, fly in LEGS:
    col, dash, w = STY[sty]; da = ' stroke-dasharray="7 6"' if fly else (f' stroke-dasharray="{dash}"' if dash else '')
    o.append(f'<polyline points="{pl(codes)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{da} opacity="0.92"/>')
seen = set()
for sty, codes, _ in LEGS:
    for c in codes:
        if c in seen: continue
        seen.add(c); x, y = Q(*C[c]); col = STY[sty][0]
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="#fff" stroke="{col}" stroke-width="1.8"/>')
for c, (t, dx, dy, a, k) in LAB.items():
    x, y = Q(*C[c]); o.append(f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{a}" font-size="12" class="halo" fill="{STY[k][0] if k != "all" else "#333"}" font-weight="{600 if k != "all" else 400}">{t}</text>')
o.append(f'<text x="16" y="26" font-size="19" font-weight="700" fill="#222">LatAm route options (7 Dec 2026)</text>'
         f'<text x="16" y="47" font-size="12.5" fill="#555">Grey = in every option · colour = where they differ · Day 1 = Thu 10 Dec, lands in Santiago</text>')
ly = T2 + HM + 22
for i, (k, t) in enumerate([('o1', '1 · Chile by the coast: Lircay, Christmas in Santiago, La Serena, New Year in San Pedro · home ≈ Day 77'),
                            ('o2', '2 · Over the Andes: Uspallata, Christmas in Mendoza, NW Argentina, New Year in Salta · home ≈ Day 85'),
                            ('o3', '3 · Option 1, then Guatemala\'s highlands instead of part of Costa Rica · home ≈ Day 84 (not researched yet)'),
                            ('hn', 'Honduras (Copán, Lago de Yojoa, Utila, ✈ Roatán): strictly optional, only if days are left'),
                            ('all', 'Shared: Valparaíso, Cajón del Maipo, Atacama, Uyuni, Bolivia, Titicaca, Arequipa, ✈ Panama, Costa Rica, Nicaragua')]):
    col, dash, w = STY[k]; y = ly + i * 24; da = f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<line x1="18" y1="{y-4}" x2="52" y2="{y-4}" stroke="{col}" stroke-width="{w+0.6}"{da} stroke-linecap="round"/>'
             f'<text x="62" y="{y}" font-size="12.5" fill="#222">{t}</text>')
o.append('</svg>')
open(OUT, 'w').write('\n'.join(o)); print(OUT, W2, H2)
