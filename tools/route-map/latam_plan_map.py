# LatAm route map (v12: mid-January start, SOUTH AMERICA FIRST; Chile rebuilt 14 Dec 2026 with the Lake District and Torres del Paine;
# 18 Dec 2026: the Andes north of Sucre were cut for a few hours and put back: La Paz, Titicaca, Puno, Arequipa and the Colca, out by air from Lima;
# 19 Dec 2026, after the blog check: Copacabana is the bed (Isla del Sol by day), Arequipa is the base with the Colca as an out-and-back, Liberia is a transit night;
# 22 Dec 2026: Chile runs south-first: ✈ Santiago → Puerto Natales, ✈ Punta Arenas → Puerto Montt, the bus Puerto Varas → Pucón, ✈ Temuco → Santiago → Calama;
# 22 Dec 2026 (evening): no night in Lima (both flights on one day), and Panama City → David by coach instead of a flight),
# same style as make_map.py. Usage:
#   curl -sLo /tmp/countries.geojson https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson
#   python3 tools/route-map/latam_plan_map.py /tmp/countries.geojson trips/latam/latam-route-draft.svg
# Edit S (stops), L / CHL / CAL (legs by mode) and the two insets (Chile, Central America) to redraw the plan.
# Trip days come from trips/latam/schedule.json. The map prints trip days only, never calendar dates.
# Each stop links to its guide on the latam-route-v8 branch; after merging, set GUIDE_BASE=…/blob/main/trips/latam/ and redraw.
import json, math, sys, os
GEO = sys.argv[1]; OUT = sys.argv[2]
LON0, LON1, LAT0, LAT1 = -96.0, -40.0, -48.3, 19.5
W = 1000; K = math.cos(math.radians(-8)); SX = W / ((LON1 - LON0) * K); H_MAP = (LAT1 - LAT0) * SX
TOP = 96; PAD_B = 345; H = int(TOP + H_MAP + PAD_B)
def P(lat, lon): return ((lon - LON0) * K * SX, TOP + (LAT1 - lat) * SX)

# --- stops in trip order: (n, name, trip days, lat, lon, label dx, dy, anchor). '{}' in the days field is filled from schedule.json.
# Stops 1–4 are labelled in the Chile inset, 13–20 in the Central America inset (their dx, dy, anchor apply there).
S = [
 (1,'Santiago','{}',-33.44,-70.65, 10,4,'start'),
 (2,'Torres del Paine','{}',-51.73,-72.5, 10,4,'start'),     # drawn at Puerto Natales, the base
 (3,'Puerto Varas','{}',-41.32,-72.98, 10,4,'start'),
 (4,'Pucón','{}',-39.27,-71.98, 10,4,'start'),
 (5,'San Pedro de Atacama','{}',-22.91,-68.2, 12,8,'start'),
 (6,'Uyuni','town + jeep tour {}',-20.46,-66.83, -12,8,'end'),
 (7,'Sucre','{}',-19.04,-65.26, 12,-2,'start'),
 (8,'La Paz','{}',-16.5,-68.15, 12,4,'start'),
 (9,'Copacabana (Isla del Sol by day)','{}',-16.0,-69.1, 8,-13,'start'),   # since 19 Dec 2026 Copacabana is the bed and the island a day trip
 (10,'Puno','{}',-15.84,-70.02, 0,21,'middle'),
 (11,'Arequipa','{}',-16.4,-71.54, -12,12,'end'),   # since 19 Dec 2026 the base: reached from Puno by bus, two stays around the Colca trek; since 22 Dec no Lima night
 (12,'Colca Canyon (2-day trek)','{}',-15.62,-71.95, -12,-4,'end'),     # since 19 Dec 2026 a guided out-and-back from Arequipa (it was reached from Puno by Chivay on 18 Dec)
 (13,'Panama City','{}',8.98,-79.52, 0,-12,'middle'),
 (14,'Boquete','{}',8.78,-82.43, 0,-12,'middle'),
 (15,'La Fortuna (+ a San José night)','{}',10.47,-84.64, 10,-4,'start'),
 (16,'Monteverde','{}',10.28,-84.84, -11,8,'end'),     # nudged ≈ 3 km south-west so its pin clears La Fortuna's
 (17,'Liberia (a transit night)','{}',10.63,-85.44, -10,4,'end'),   # Rincón de la Vieja dropped on 19 Dec 2026
 (18,'Ometepe','{}',11.5,-85.55, 10,6,'start'),
 (19,'Granada','{}',11.93,-85.96, 10,2,'start'),
 (20,'León','{}',12.43,-86.88, -10,4,'end'),
]
SHORT = {9:'Copacabana', 11:'Arequipa', 12:'Colca', 15:'La Fortuna', 17:'Liberia'}
OPTIONAL = set()
# Trip days come from trips/latam/schedule.json (stop n → guide → its stays), so the map follows a reschedule.
# A guide with two separate stays gets both ranges; a night bus is nobody's stay.
def from_schedule(S_):
    import datetime as _dt
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'trips', 'latam', 'schedule.json')
    if not os.path.exists(p): return [s_[:2] + (s_[2].replace('{}', '').strip(),) + s_[3:] for s_ in S_]
    global TRIP_END, DAY1
    sch = json.load(open(p, encoding='utf-8')); d = _dt.date.fromisoformat(sch['start']); blocks = {}
    for s in sch['stays']:
        e = d + _dt.timedelta(days=s['nights'])
        if not s.get('kind', '').startswith('night bus'):
            b = blocks.setdefault(s['guide'], [])
            if b and b[-1][1] == d: b[-1][1] = e
            else: b.append([d, e])
        d = e
    TRIP_END = d
    DAY1 = _dt.date.fromisoformat(sch.get('trip_day_1', sch['start']))
    TD_ = lambda x: (x - DAY1).days + 1          # trip day (Day 1 = landing in Santiago)
    out = []
    for s_ in S_:
        bl = blocks.get(GUIDES.get(s_[0]))
        if not bl or s_[0] in OPTIONAL: out.append(s_[:2] + (s_[2].replace('{}', '').strip(),) + s_[3:]); continue
        txt = ' · '.join(f'Day {TD_(a)}–{TD_(b)}' if b > a else f'Day {TD_(a)}' for a, b in bl)
        out.append(s_[:2] + (s_[2].format(txt),) + s_[3:])
    return out

# each stop links to its guide when the SVG is opened on its own (GitHub shows embedded SVGs as plain images)
GUIDE_BASE = os.environ.get('GUIDE_BASE', 'https://github.com/YellowViking/sabbatical-2026/blob/latam-route-v8/trips/latam/')
GUIDES = dict(enumerate(['santiago','torres-del-paine','puerto-varas','pucon','san-pedro-de-atacama','uyuni-jeep-tour','sucre',
  'la-paz','copacabana-isla-del-sol','puno','arequipa','colca-canyon','panama-city','boquete','la-fortuna',
  'monteverde','rincon-de-la-vieja','ometepe','granada','leon'], 1))
import datetime as _dt0
TRIP_END = _dt0.date(2027, 3, 23); DAY1 = _dt0.date(2027, 1, 12)
S = from_schedule(S); st = {s[1]: s for s in S}; SN = {s[0]: s for s in S}
TDN = lambda x: (x - DAY1).days + 1
HOME = f"Day {TDN(TRIP_END)}"
_dnum = lambda s, i: s[2].replace('Day ', '').replace('–', ' ').replace('·', ' ').split()[i] if 'Day' in s[2] else '?'
CL_RANGE = f"Day 1 → {_dnum(SN[5], 0)}"; CA_RANGE = f"Day {_dnum(SN[13], 0)} → {TDN(TRIP_END)}"
_GDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'trips', 'latam', 'guides')
def gurl(page):   # a bare name is a guide; guides of stops that left the route are in guides/alternatives/
    if page.endswith('.md') or '#' in page: return GUIDE_BASE + page
    sub = 'guides/alternatives/' if os.path.exists(os.path.join(_GDIR, 'alternatives', page + '.md')) else 'guides/'
    return GUIDE_BASE + sub + page + '.md'
def alink(page, inner): return f'<a href="{gurl(page)}" xlink:href="{gurl(page)}" target="_top">{inner}</a>'
CHI = {s[1] for s in S if s[0] <= 4}
CA = {s[1] for s in S if s[0] >= 13}
# waypoints (lat, lon)
PASO, MDZ, TUC, JUJ, JAMA = (-32.82,-70.07), (-32.89,-68.84), (-26.82,-65.22), (-24.19,-65.3), (-23.24,-67.03)   # used by the alternatives map
CJC = (-22.5,-68.9)
POTOSI = (-19.59,-65.75)   # cut as a stop on 14 Dec 2026: a lunch stop on the Day 24 buses Uyuni → Sucre
LAG, SALAR, LIMA, PTY = (-22.2,-67.8), (-20.2,-67.6), (-12.02,-77.11), (8.98,-79.52)
# Chile, Day 1 → 16, south first since 22 Dec 2026: ✈ Santiago → Puerto Natales (nonstop, a Friday), the park by bus and boat (one hut night on the W), the bus to Punta Arenas,
# ✈ Punta Arenas → Puerto Montt, the transfer to Puerto Varas, the bus to Pucón, the van to Temuco airport, ✈ Temuco → Santiago → Calama
TALCA, CHILLAN, OSORNO = (-35.43,-71.66), (-36.6,-72.1), (-40.57,-73.13)
PMC, PUQ, TDP, ZCO = (-41.44,-73.09), (-53.0,-70.85), (-50.94,-72.97), (-38.93,-72.65)
L = [                       # main map (a leg tuple may end with 'e' / 'w': the side a flight arc bulges to)
 ('flight',[1,CJC],'e'),
 ('bus',[CJC,5]),
 ('jeep',[5,LAG,SALAR,6]),
 ('bus',[6,POTOSI,7]),
 ('flight',[7,8]),
 ('bus',[8,9,10,11]),
 ('bus',[11,12]),                 # the Colca: out and back from Arequipa on the trek's bus
 ('flight',[11,LIMA]),
 ('flight',[LIMA,PTY]),
]
CHL = [                     # Chile inset
 ('flight',[1,2],'e'),            # ✈ Santiago → Puerto Natales
 ('bus',[2,TDP]),
 ('bus',[2,PUQ]),
 ('flight',[PUQ,PMC],'w'),        # ✈ Punta Arenas → Puerto Montt
 ('bus',[PMC,3]),
 ('bus',[3,OSORNO,4]),
 ('bus',[4,ZCO]),
 ('flight',[ZCO,1],'w'),          # ✈ Temuco → Santiago, the first flight of the ticket to Calama
]
DAVID, PCANOAS, SISIDRO, KM80, SJO = (8.43,-82.43), (8.54,-82.84), (9.37,-83.7), (9.57,-83.8), (9.93,-84.08)
PENONOME, SANTIAGO_PA = (8.52,-80.36), (8.1,-80.98)
CARTI, LIB, PBLANCAS, SJORGE, MGA = (9.45,-78.98), (10.63,-85.44), (11.21,-85.61), (11.43,-85.84), (12.14,-86.25)
PUNTA, ARENAL, IRMA = (9.98,-84.83), (10.52,-84.86), (10.24,-84.99)
SOMOTO, HN, SV, PANA, GUA = (13.48,-86.58), (13.3,-87.2), (13.7,-89.2), (14.76,-91.14), (14.62,-90.45)
CAL = [                     # Panama City → David by coach along the Interamericana (since 22 Dec 2026; it was a Copa flight), then the bus up to Boquete
 ('bus',[13,PENONOME,SANTIAGO_PA,DAVID]),
 ('bus',[DAVID,14]),
 ('bus',[14,DAVID,PCANOAS,SISIDRO,SJO]),
 ('bus',[SJO,15]),
 ('boat',[15,ARENAL,16]),
 ('bus',[16,IRMA,17]),
 ('bus',[17,PBLANCAS,SJORGE]), ('boat',[SJORGE,18,SJORGE]),
 ('bus',[SJORGE,19]),
 ('bus',[19,MGA,20]),
 ('bus',[20,MGA]),
]
CAL_OPT = []
MODES = {  # light, dark, dash, width, label  (slots 1–5 of the validated categorical palette, fixed order)
 'flight':('#2a78d6','#3987e5','2 6',2.5,'Flight'),
 'bus':   ('#eb6834','#d95926','9 5',3,'Bus / shuttle'),
 'boat':  ('#1baf7a','#199e70','1 4',3.2,'Boat / ferry'),
 'jeep':  ('#eda100','#c98500','10 4 2 4',3,'Jeep tour (3 days)'),
}
def coords(i): return SN[i][3:5] if isinstance(i,int) else st[i][3:5] if isinstance(i,str) else i
def path(mode, items, proj, side=None):
    ps=[proj(*coords(i)) for i in items]
    if mode=='flight':
        (x1,y1),(x2,y2)=ps; mx,my=(x1+x2)/2,(y1+y2)/2; dx,dy=x2-x1,y2-y1; nx,ny=-dy,dx; n=math.hypot(nx,ny) or 1
        bend=0.16*math.hypot(dx,dy); sgn=-1 if ny>0 else 1
        if side in ('e','w') and nx: sgn = (1 if nx > 0 else -1) * (1 if side == 'e' else -1)
        cx,cy=mx+nx/n*bend*sgn,my+ny/n*bend*sgn
        return f'M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}'
    return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in ps)

g=json.load(open(GEO, encoding='utf-8'))
def ring_path(r, proj):
    out=[]; last=None
    for lon,lat in r:
        x,y=proj(lat,lon); q=(round(x,1),round(y,1))
        if last and abs(q[0]-last[0])<0.8 and abs(q[1]-last[1])<0.8: continue
        out.append(q); last=q
    return ('M'+' L'.join(f'{x},{y}' for x,y in out)+'Z') if len(out)>2 else ''
def land_paths(proj, b):
    res=[]
    for f in g['features']:
        geom=f['geometry']; polys=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
        d=''
        for poly in polys:
            lons=[c[0] for c in poly[0]]; lats=[c[1] for c in poly[0]]
            if max(lons)<b[0]-2 or min(lons)>b[1]+2 or max(lats)<b[2]-2 or min(lats)>b[3]+2: continue
            for r in poly: d+=ring_path(r, proj)
        if d: res.append((f['properties'].get('NAME'), d))
    return res
CSS = """
  :root { color-scheme: light dark; }
  .surface { fill: #e6edf2; } .page { fill: #fcfcfb; } .land { fill: #fcfcfb; stroke: #d6d4cc; stroke-width: 0.8; }
  .ink { fill: #0b0b0b; } .ink2 { fill: #52514e; } .ink3 { fill: #8a8984; } .halo { stroke: #fcfcfb; } .frame { stroke: #52514e; }
  .ring { stroke: #fcfcfb; } .dot { fill: #0b0b0b; } .num { fill: #fcfcfb; } .box { fill: #fcfcfb; stroke: #52514e; }
""" + ''.join(f"  .m-{k} {{ stroke: {v[0]}; }} .mf-{k} {{ fill: {v[0]}; }}\n" for k,v in MODES.items()) + """
  @media (prefers-color-scheme: dark) {
    .surface { fill: #0f1418; } .page { fill: #1a1a19; } .land { fill: #1a1a19; stroke: #383835; }
    .ink { fill: #f0efec; } .ink2 { fill: #c3c2b7; } .ink3 { fill: #8f8e86; } .halo { stroke: #1a1a19; } .frame { stroke: #c3c2b7; }
    .ring { stroke: #1a1a19; } .dot { fill: #f0efec; } .num { fill: #1a1a19; } .box { fill: #1a1a19; stroke: #c3c2b7; }
""" + ''.join(f"    .m-{k} {{ stroke: {v[1]}; }} .mf-{k} {{ fill: {v[1]}; }}\n" for k,v in MODES.items()) + """  }
  .t-title { font-size: 22px; font-weight: 700; } .t-sub { font-size: 13px; }
  .t-stop { font-size: 12.5px; font-weight: 650; } .t-date { font-size: 10.5px; font-weight: 400; }
  .t-num { font-size: 9.5px; font-weight: 700; } .t-leg { font-size: 12.5px; } .t-note { font-size: 11.5px; }
  .t-country { font-size: 13px; font-weight: 600; letter-spacing: 2px; } .t-list { font-size: 11.5px; }
  .halo { stroke-width: 3.5px; stroke-linejoin: round; paint-order: stroke; }
  a { cursor: pointer; } a:hover .t-stop, a:hover .t-list, a:hover .t-date, a:hover .t-leg { text-decoration: underline; } a:hover circle { stroke-width: 3.5px; }
"""
def draw_legs(o, proj, legs, op=1.0):
    for leg in legs:
        mode,items=leg[:2]; c=MODES[mode]; dash=f' stroke-dasharray="{c[2]}"' if c[2] else ''; d=path(mode,items,proj,*leg[2:3])
        o.append(f'<path class="ring" d="{d}" fill="none" stroke-width="{c[3]+3}" stroke-linecap="round" stroke-linejoin="round" opacity="{0.9*op:.2f}"/>')
        o.append(f'<path class="m-{mode}" d="{d}" fill="none" stroke-width="{c[3]}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"{dash}><title>{c[4]}</title></path>')
def draw_stop(o, proj, s, label=True, dates=True, r=8.5):
    n,name,dt,la,lo,dx,dy,anc=s; x,y=proj(la,lo)
    g=(f'<g><title>{n}. {name}: {dt} (click for the guide)</title><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="dot ring" stroke-width="2"/>'
             f'<text x="{x:.1f}" y="{y+3.3:.1f}" class="num t-num" text-anchor="middle">{n}</text>'
             + (f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" class="ink t-stop halo" text-anchor="{anc}">{SHORT.get(n, name)}'
                + (f' <tspan class="ink2 t-date">{dt}</tspan>' if dates else '') + '</text>' if label else '') + '</g>')
    o.append(alink(GUIDES[n], g) if n in GUIDES else g)
def waypoint(o, proj, la, lo, lab='', dx=8, dy=4, anc='start', tip=''):
    x,y=proj(la,lo)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" class="dot ring" stroke-width="1.2"><title>{tip or lab}</title></circle>'
             + (f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" class="ink2 t-date halo" text-anchor="{anc}">{lab}</text>' if lab else ''))
def inset_box(o, x0, y0, w, h, title, cid):
    o.append(f'<rect x="{x0-1:.0f}" y="{y0-30:.0f}" width="{w+2:.0f}" height="{h+31:.0f}" rx="6" class="box" stroke-width="1.2"/>')
    o.append(f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}" class="surface"/>')
    o.append(f'<text x="{x0+10:.0f}" y="{y0-10:.0f}" class="ink t-stop">{title}</text>')
    o.append(f'<clipPath id="{cid}"><rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}"/></clipPath><g clip-path="url(#{cid})">')

o=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="system-ui, -apple-system, \'Segoe UI\', sans-serif">',
   '<title>Latin America route v10, mid-January start, South America first: ✈ Santiago → ✈ Puerto Natales and Torres del Paine → ✈ Puerto Varas → Pucón → ✈ Calama → San Pedro de Atacama → Uyuni → Sucre (by bus via Potosí) → ✈ La Paz → Titicaca → Puno → Arequipa and Colca → ✈ Panama → Costa Rica → Ometepe → Granada → León → ✈ home from Managua</title>', f'<style>{CSS}</style>',
   f'<rect width="{W}" height="{H}" class="page"/>', f'<rect x="0" y="{TOP}" width="{W}" height="{H_MAP:.0f}" class="surface"/>',
   f'<clipPath id="map"><rect x="0" y="{TOP}" width="{W}" height="{H_MAP:.0f}"/></clipPath>','<g clip-path="url(#map)">']
for name,d in land_paths(P,(LON0,LON1,LAT0,LAT1)): o.append(f'<path class="land" d="{d}"><title>{name}</title></path>')
for name,la,lo in [('BRAZIL',-10,-52),('BOLIVIA',-17.5,-62.5),('PERU',-9,-74),('CHILE',-28.5,-71.9),('ARGENTINA',-37,-65.5),('PARAGUAY',-22.3,-58.5),('URUGUAY',-32.6,-55.9),('ECUADOR',-1.8,-79.6)]:
    x,y=P(la,lo); o.append(f'<text x="{x:.0f}" y="{y:.0f}" class="ink3 t-country" text-anchor="middle">{name}</text>')
o.append('</g>')
draw_legs(o, P, L)
# Chile and Central America on the main map: dots only, framed, pointing to the insets
for s_ in S:
    if s_[1] in CHI and s_[3] < LAT0: continue      # Torres del Paine lies south of the main map; it's in the inset
    if s_[1] in CA or s_[1] in CHI:
        x,y=P(*s_[3:5]); o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" class="dot ring" stroke-width="1.2"><title>{s_[0]}. {s_[1]}: {s_[2]}</title></circle>')
    else:
        draw_stop(o, P, s_, dates=False)
waypoint(o, P, *LIMA, 'Lima (change)', -8, 4, 'end', 'Lima: ✈ in from Arequipa in the morning and ✈ Copa on to Panama City that afternoon, on two tickets, with no night')
waypoint(o, P, *CJC, 'Calama (✈ in)', -8, 4, 'end', 'Calama airport: ✈ from Temuco by Santiago, then the van to San Pedro')
waypoint(o, P, *POTOSI, 'Potosí', 8, 13, 'start', 'Potosí: a lunch stop on the Day 24 buses Uyuni → Sucre (cut as a stop on 14 Dec 2026)')

# --- Chile inset (Pacific, lower left): Santiago to Punta Arenas
CLON0, CLON1, CLAT0, CLAT1 = -76.3, -66.0, -53.4, -31.0
CK = math.cos(math.radians(43)); CSX = 32; CW = (CLON1-CLON0)*CK*CSX; CH = (CLAT1-CLAT0)*CSX
CX0 = 14; CY0 = TOP + H_MAP - CH - 10
def PC(lat, lon): return (CX0 + (lon-CLON0)*CK*CSX, CY0 + (CLAT1-lat)*CSX)
zx0,zy0=P(CLAT1+0.1,-75.9); zx1,zy1=P(max(CLAT0,LAT0+0.1),-69.3)          # the frame on the main map: the part of the inset with the route
o.append(f'<rect x="{zx0:.0f}" y="{zy0:.0f}" width="{zx1-zx0:.0f}" height="{zy1-zy0:.0f}" fill="none" class="frame" stroke-width="1.2" stroke-dasharray="4 3" rx="3"/>')
o.append(f'<line x1="{zx0:.0f}" y1="{(zy0+zy1)/2:.0f}" x2="{CX0+CW+1:.0f}" y2="{(zy0+zy1)/2:.0f}" class="frame" stroke-width="1" stroke-dasharray="4 3"/>')
inset_box(o, CX0, CY0, CW, CH, f'Chile, {CL_RANGE}', 'chile')
for name,d in land_paths(PC,(CLON0,CLON1,CLAT0,CLAT1)): o.append(f'<path class="land" d="{d}"><title>{name}</title></path>')
for name,la,lo in [('CHILE',-37.6,-74.6),('ARGENTINA',-43.0,-68.6),('PACIFIC',-44.6,-74.9)]:
    x,y=PC(la,lo); o.append(f'<text x="{x:.0f}" y="{y:.0f}" class="ink3 t-date" text-anchor="middle" letter-spacing="1.5">{name}</text>')
draw_legs(o, PC, CHL)
# ✈ in from Seattle, and ✈ on to Calama on the last day
x,y=PC(*SN[1][3:5])
for i,t in enumerate(['✈ in from Seattle via Dallas', '(Alaska award), lands', 'Day 1, 08:35']):
    o.append(f'<text x="{CX0+8:.0f}" y="{CY0+16+i*14:.0f}" class="ink2 t-date halo">{t}</text>')
o.append(f'<path class="m-flight" d="M{CX0+82:.0f},{CY0+46:.0f} Q{(CX0+82+x)/2:.0f},{y-12:.0f} {x-8:.0f},{y:.0f}" fill="none" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round"/>')
o.append(f'<path class="m-flight" d="M{x+3:.0f},{y-8:.0f} Q{x+8:.0f},{y-30:.0f} {x+22:.0f},{CY0-2:.0f}" fill="none" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round"/>')
for i,t in enumerate(['✈ on to Calama,', f'Day {_dnum(SN[5], 0)}']):
    o.append(f'<text x="{CX0+CW-6:.0f}" y="{CY0+16+i*14:.0f}" class="ink2 t-date halo" text-anchor="end">{t}</text>')
waypoint(o, PC, *PMC, '✈ Puerto Montt', -9, 12, 'end', f'Puerto Montt airport (El Tepual): ✈ in from Punta Arenas (Day {_dnum(SN[3], 0)}), then the transfer to Puerto Varas')
waypoint(o, PC, *ZCO, '✈ Temuco', -9, 4, 'end', f'Temuco airport: the van from Pucón, then ✈ to Santiago and Calama (Day {_dnum(SN[5], 0)})')
waypoint(o, PC, *PUQ, 'Punta Arenas ✈', 8, 4, 'start', 'Punta Arenas airport: the 08:00 bus from Puerto Natales (≈ 2 h 30), then ✈ to Puerto Montt')
waypoint(o, PC, *TDP, 'the park', -8, 4, 'end', 'Torres del Paine: one hut night at Paine Grande (the Grey glacier, the Valle del Francés), then Base Torres as a day trip from town, by park bus in and catamaran out')
for s_ in S:
    if s_[1] in CHI: draw_stop(o, PC, s_, dates=False, r=7.5)
x,y=PC(*st['Torres del Paine'][3:5]); o.append(f'<text x="{x-10:.0f}" y="{y+18:.0f}" class="ink2 t-date halo" text-anchor="end">Puerto Natales</text>')
o.append('</g>')

# --- Central America inset (top right)
ILON0, ILON1, ILAT0, ILAT1 = -88.6, -77.9, 7.6, 13.6
IW = 560; IK = math.cos(math.radians(11.5)); ISX = IW/((ILON1-ILON0)*IK); IH = (ILAT1-ILAT0)*ISX
IX0 = W - IW - 14; IY0 = TOP + 40
def PI(lat, lon): return (IX0 + (lon-ILON0)*IK*ISX, IY0 + (ILAT1-lat)*ISX)
bx0,by0=P(ILAT1,ILON0); bx1,by1=P(ILAT0,ILON1)
o.append(f'<rect x="{bx0:.0f}" y="{by0:.0f}" width="{bx1-bx0:.0f}" height="{by1-by0:.0f}" fill="none" class="frame" stroke-width="1.2" stroke-dasharray="4 3" rx="4"/>')
o.append(f'<line x1="{bx1:.0f}" y1="{(by0+by1)/2:.0f}" x2="{IX0-1:.0f}" y2="{IY0+IH/2:.0f}" class="frame" stroke-width="1" stroke-dasharray="4 3"/>')
inset_box(o, IX0, IY0, IW, IH, f'Central America, {CA_RANGE}', 'inset')
for name,d in land_paths(PI,(ILON0,ILON1,ILAT0,ILAT1)): o.append(f'<path class="land" d="{d}"><title>{name}</title></path>')
for name,la,lo in [('NICARAGUA',12.5,-84.4),('COSTA RICA',10.75,-83.95),('PANAMA',7.72,-80.5)]:
    x,y=PI(la,lo); o.append(f'<text x="{x:.0f}" y="{y:.0f}" class="ink3 t-date" text-anchor="middle" letter-spacing="1.5">{name}</text>')
draw_legs(o, PI, CAL)
draw_legs(o, PI, CAL_OPT, op=0.45)
waypoint(o, PI, *SJO, 'San José (1 night)', 8, 12, 'start', 'San José: the Tracopa bus from David arrives; one night, then the bus to La Fortuna')
for s_ in S:
    if s_[1] in CA: draw_stop(o, PI, s_, dates=False, r=7.5)
x,y=PI(*MGA); ax,ay=IX0+40,IY0+48
o.append(f'<path class="m-flight" d="M{ax:.0f},{ay:.0f} Q{(ax+x)/2-10:.0f},{ay-5:.0f} {x-4:.0f},{y-4:.0f}" fill="none" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round"/>')
o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" class="dot ring" stroke-width="1.2"><title>Managua airport: a night by the terminal, then ✈ home on {HOME} at 06:00</title></circle>')
o.append(f'<text x="{IX0+8:.0f}" y="{IY0+18:.0f}" class="ink2 t-date halo">✈ home from Managua, {HOME} 06:00,</text><text x="{IX0+8:.0f}" y="{IY0+32:.0f}" class="ink2 t-date halo">via Miami and New York (Alaska award)</text>')
o.append('</g>')

# title
o.append(f'<text x="32" y="40" class="ink t-title" style="font-size:20px">Latin America, mid-January start: Chile → the Andes → Central America</text>')
o.append(f'<text x="32" y="64" class="ink2 t-sub">Day 1 = landing in Santiago, 08:35 · ✈ home from Managua on {HOME} · Torres del Paine and the Lake District · 🎭 Bolivia’s Carnaval in Sucre</text>')
# legend + itinerary list
ly=TOP+H_MAP+30; lx=32
o.append(f'<text x="{lx}" y="{ly}" class="ink t-stop">How each leg is travelled</text>')
for i,(k,v) in enumerate(MODES.items()):
    x0=lx+i*190; y0=ly+20; dash=f' stroke-dasharray="{v[2]}"' if v[2] else ''
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+44}" y2="{y0}" class="m-{k}" stroke-width="{v[3]+0.5}" stroke-linecap="round"{dash}/><text x="{x0+52}" y="{y0+4}" class="ink t-leg">{v[4]}</text>')
ty=ly+56; SD=sorted(S); ROWS=8; cols=[SD[:ROWS],SD[ROWS:2*ROWS-1],SD[2*ROWS-1:]]
o.append(f'<text x="{lx}" y="{ty}" class="ink t-stop">Stops (trip days)</text>')
for ci,col in enumerate(cols):
    for ri,s_ in enumerate(col):
        x0=lx+(0,290,590)[ci]; y0=ty+20+ri*17
        o.append(alink(GUIDES[s_[0]], f'<text x="{x0}" y="{y0}" class="ink t-list"><tspan font-weight="700">{s_[0]}.</tspan> {s_[1]} <tspan class="ink2">{s_[2]}</tspan></text>'))
ny=ty+20+ROWS*17+10
NOTES = [
 'Flights: ✈ in to Santiago, on to Puerto Natales, Punta Arenas → Puerto Montt, Temuco → Calama, Sucre → La Paz, Arequipa → Lima → Panama City, ✈ home from Managua.',
 'The rest is overland or by boat. Buses link Puerto Natales, the park and Punta Arenas airport; a van links Pucón and Temuco airport.',
 'Longest days: Pucón → San Pedro (a van, two flights), the 3-day jeep tour to Uyuni, Arequipa → Panama City (two flights), Boquete → San José, Liberia → Ometepe.',
 'Altitude: 4 nights in San Pedro (2,400 m) before the jeep tour climbs to 4,900 m. Click a stop for its guide; extras and dropped stops are in alternatives.md.',
]
for i,t in enumerate(NOTES): o.append(f'<text x="{lx}" y="{ny+i*18}" class="ink2 t-note">{t}</text>')
o.append('</svg>')
open(OUT,'w',encoding='utf-8').write('\n'.join(o)); print(OUT, W, H)
