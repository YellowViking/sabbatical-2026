# LatAm route map (v9: mid-January start, SOUTH AMERICA FIRST, decided 14 Dec 2026; Guatemala dropped), same style as make_map.py. Usage:
#   curl -sLo /tmp/countries.geojson https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson
#   python3 tools/route-map/latam_plan_map.py /tmp/countries.geojson trips/latam/latam-route-draft.svg
# Edit S (stops), L / CHL / CAL (legs by mode) and the two insets (Central America, central Chile) to redraw the plan.
# Trip days come from trips/latam/schedule.json. The map prints trip days only, never calendar dates.
# Each stop links to its guide on the latam-route-v7-options branch; after merging, set GUIDE_BASE=…/blob/main/trips/latam/ and redraw.
import json, math, sys, os
GEO = sys.argv[1]; OUT = sys.argv[2]
LON0, LON1, LAT0, LAT1 = -96.0, -40.0, -35.2, 19.5
W = 1000; K = math.cos(math.radians(-8)); SX = W / ((LON1 - LON0) * K); H_MAP = (LAT1 - LAT0) * SX
TOP = 96; PAD_B = 330; H = int(TOP + H_MAP + PAD_B)
def P(lat, lon): return ((lon - LON0) * K * SX, TOP + (LAT1 - lat) * SX)

# --- stops: (n, name, trip days, lat, lon, label dx, dy, anchor). '{}' in the days field is filled from schedule.json.
# Stops 1–8 are labelled in the Central America inset, 18–19 in the central Chile inset (their dx, dy, anchor apply there).
S = [
 (1,'León','{}',12.43,-86.88, -10,4,'end'),
 (2,'Granada','{}',11.93,-85.96, 10,2,'start'),
 (3,'Ometepe','{}',11.5,-85.55, 10,6,'start'),
 (4,'Liberia + Rincón de la Vieja','{}',10.63,-85.44, -10,4,'end'),
 (5,'Monteverde','{}',10.3,-84.82, -10,8,'end'),
 (6,'La Fortuna (+ a San José night)','{}',10.47,-84.64, 10,-4,'start'),
 (7,'Boquete','{}',8.78,-82.43, -4,22,'middle'),
 (8,'El Valle de Antón','{}',8.6,-80.13, 4,22,'middle'),
 (9,'Panama City','{}',8.98,-79.52, 0,-12,'middle'),
 (10,'Arequipa','{}',-16.4,-71.54, -12,12,'end'),
 (11,'Colca Canyon (trek)','{}',-15.62,-71.95, -12,-4,'end'),
 (12,'Puno','{}',-15.84,-70.02, 0,21,'middle'),
 (13,'Copacabana + Isla del Sol','{}',-16.0,-69.1, 8,-13,'start'),
 (14,'La Paz','{}',-16.5,-68.15, 12,4,'start'),
 (15,'Sucre','{}',-19.04,-65.26, 12,-2,'start'),
 (16,'Potosí','{}',-19.59,-65.75, 12,10,'start'),
 (17,'Uyuni','town + jeep tour {}',-20.46,-66.83, -12,8,'end'),
 (18,'San Pedro de Atacama','{}',-22.91,-68.2, 12,8,'start'),
 (19,'Santiago','{}',-33.44,-70.65, -11,15,'end'),
 (20,'Valparaíso','{}',-33.04,-71.62, -6,-13,'start'),
]
SHORT = {4:'Liberia', 11:'Colca', 13:'Isla del Sol', 6:'La Fortuna'}
# Internal ids above are the old (Central America first) numbers; DISP gives the stop number shown (South America first, 14 Dec).
DISP = {19:1,20:2,18:3,17:4,16:5,15:6,14:7,13:8,12:9,10:10,11:11,9:12,8:13,7:14,6:15,5:16,4:17,3:18,2:19,1:20}
OPTIONAL = set()
# Trip days come from trips/latam/schedule.json (stop n → guide → its stays), so the map follows a reschedule.
# A guide with two separate stays (e.g. Santiago, either side of Valparaíso) gets both ranges; the night bus Mendoza → Tucumán is nobody's stay.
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
GUIDE_BASE = os.environ.get('GUIDE_BASE', 'https://github.com/YellowViking/sabbatical-2026/blob/latam-route-v7-options/trips/latam/')
GUIDES = dict(enumerate(['leon','granada','ometepe','rincon-de-la-vieja','monteverde','la-fortuna','boquete','el-valle-de-anton','panama-city',
  'arequipa','colca-canyon','puno','copacabana-isla-del-sol','la-paz','sucre','potosi','uyuni-jeep-tour','san-pedro-de-atacama',
  'santiago','valparaiso'], 1))
import datetime as _dt0
TRIP_END = _dt0.date(2027, 3, 16); DAY1 = _dt0.date(2027, 1, 19)
S = from_schedule(S); st = {s[1]: s for s in S}; SN = {s[0]: s for s in S}
TDN = lambda x: (x - DAY1).days + 1
HOME = f"Day {TDN(TRIP_END)}"; SPARE = (_dt0.date(2027, 3, 15) - TRIP_END).days
_dnum = lambda s, i: s[2].replace('Day ', '').replace('–', ' ').replace('·', ' ').split()[i] if 'Day' in s[2] else '?'
CL_RANGE = f"Day 1 → {_dnum(SN[18], 0)}"; CA_RANGE = f"Day {_dnum(SN[9], 0)} → {TDN(TRIP_END)}"
def gurl(page): return GUIDE_BASE + page if page.endswith('.md') or '#' in page else GUIDE_BASE + 'guides/' + page + '.md'
def alink(page, inner): return f'<a href="{gurl(page)}" xlink:href="{gurl(page)}" target="_top">{inner}</a>'
CHI = {s[1] for s in S if s[0] >= 19}
CA = {s[1] for s in S if s[0] <= 9}
# waypoints (lat, lon)
PASO, MDZ, TUC, JUJ, JAMA = (-32.82,-70.07), (-32.89,-68.84), (-26.82,-65.22), (-24.19,-65.3), (-23.24,-67.03)   # used by the alternatives map
CJC, YESO = (-22.5,-68.9), (-33.68,-70.09)
LAG, SALAR, LIMA, PTY = (-22.2,-67.8), (-20.2,-67.6), (-12.02,-77.11), (8.98,-79.52)
L = [
 ('flight',[PTY,LIMA]),
 ('flight',[LIMA,10]),
 ('bus',[10,11,10]),
 ('bus',[10,12,13,14]),
 ('flight',[14,15]),
 ('bus',[15,16,17]),
 ('jeep',[17,SALAR,LAG,18]),
 ('bus',[18,CJC]),
 ('flight',[CJC,19]),
]
CHL = [('bus',[19,20,19])]
DAVID, PCANOAS, SISIDRO, KM80, SJO = (8.43,-82.43), (8.54,-82.84), (9.37,-83.7), (9.57,-83.8), (9.93,-84.08)
CARTI, LIB, PBLANCAS, SJORGE, MGA = (9.45,-78.98), (10.63,-85.44), (11.21,-85.61), (11.43,-85.84), (12.14,-86.25)
PUNTA, ARENAL, IRMA = (9.98,-84.83), (10.52,-84.86), (10.24,-84.99)
SOMOTO, HN, SV, PANA, GUA = (13.48,-86.58), (13.3,-87.2), (13.7,-89.2), (14.76,-91.14), (14.62,-90.45)
CAL = [
 ('bus',[MGA,1]),
 ('bus',[1,MGA,2]),
 ('bus',[2,SJORGE]), ('boat',[SJORGE,3,SJORGE]),
 ('bus',[SJORGE,PBLANCAS,4]),
 ('bus',[4,IRMA,5]),
 ('boat',[5,ARENAL,6]),
 ('bus',[6,SJO]),
 ('bus',[SJO,SISIDRO,PCANOAS,DAVID,7]),
 ('bus',[7,DAVID,8]),
 ('bus',[8,9]),
]
CAL_OPT = []
MODES = {  # light, dark, dash, width, label  (slots 1–5 of the validated categorical palette, fixed order)
 'flight':('#2a78d6','#3987e5','2 6',2.5,'Flight'),
 'bus':   ('#eb6834','#d95926','9 5',3,'Bus / shuttle'),
 'boat':  ('#1baf7a','#199e70','1 4',3.2,'Boat / ferry'),
 'jeep':  ('#eda100','#c98500','10 4 2 4',3,'Jeep tour (3 days)'),
}
def coords(i): return SN[i][3:5] if isinstance(i,int) else st[i][3:5] if isinstance(i,str) else i
def path(mode, items, proj):
    ps=[proj(*coords(i)) for i in items]
    if mode=='flight':
        (x1,y1),(x2,y2)=ps; mx,my=(x1+x2)/2,(y1+y2)/2; dx,dy=x2-x1,y2-y1; nx,ny=-dy,dx; n=math.hypot(nx,ny) or 1
        bend=0.16*math.hypot(dx,dy); sgn=-1 if ny>0 else 1; cx,cy=mx+nx/n*bend*sgn,my+ny/n*bend*sgn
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
    for mode,items in legs:
        c=MODES[mode]; dash=f' stroke-dasharray="{c[2]}"' if c[2] else ''; d=path(mode,items,proj)
        o.append(f'<path class="ring" d="{d}" fill="none" stroke-width="{c[3]+3}" stroke-linecap="round" stroke-linejoin="round" opacity="0.9"/>')
        o.append(f'<path class="m-{mode}" d="{d}" fill="none" stroke-width="{c[3]}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"{dash}><title>{c[4]}</title></path>')
def draw_stop(o, proj, s, label=True, dates=True, r=8.5):
    n,name,dt,la,lo,dx,dy,anc=s; x,y=proj(la,lo)
    g=(f'<g><title>{DISP.get(n, n)}. {name}: {dt} (click for the guide)</title><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="dot ring" stroke-width="2"/>'
             f'<text x="{x:.1f}" y="{y+3.3:.1f}" class="num t-num" text-anchor="middle">{DISP.get(n, n)}</text>'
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
   '<title>Latin America route v9, mid-January start, South America first: ✈ Santiago and Valparaíso → ✈ Calama → San Pedro de Atacama → Uyuni → Potosí → Sucre → ✈ La Paz → Titicaca → Puno → Arequipa and Colca → ✈ Panama → Costa Rica → Ometepe → Granada → León → ✈ home from Managua</title>', f'<style>{CSS}</style>',
   f'<rect width="{W}" height="{H}" class="page"/>', f'<rect x="0" y="{TOP}" width="{W}" height="{H_MAP:.0f}" class="surface"/>',
   f'<clipPath id="map"><rect x="0" y="{TOP}" width="{W}" height="{H_MAP:.0f}"/></clipPath>','<g clip-path="url(#map)">']
for name,d in land_paths(P,(LON0,LON1,LAT0,LAT1)): o.append(f'<path class="land" d="{d}"><title>{name}</title></path>')
for name,la,lo in [('BRAZIL',-10,-52),('BOLIVIA',-17.5,-62.5),('PERU',-9,-74),('CHILE',-29,-71.6),('ARGENTINA',-31,-63),('PARAGUAY',-22.3,-58.5),('ECUADOR',-1.8,-79.6)]:
    x,y=P(la,lo); o.append(f'<text x="{x:.0f}" y="{y:.0f}" class="ink3 t-country" text-anchor="middle">{name}</text>')
o.append('</g>')
draw_legs(o, P, L)
# Central Chile and Central America on the main map: dots only, framed, pointing to the insets
for s_ in S:
    if s_[1] in CA or s_[1] in CHI:
        x,y=P(*s_[3:5]); o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" class="dot ring" stroke-width="1.2"><title>{DISP.get(s_[0], s_[0])}. {s_[1]}: {s_[2]}</title></circle>')
    else:
        draw_stop(o, P, s_, dates=False)
waypoint(o, P, *LIMA, 'Lima (change planes)', -8, 4, 'end', 'Lima: change planes')
waypoint(o, P, *CJC, 'Calama (fly out)', -8, 4, 'end', 'Calama airport: the van from San Pedro, then the flight to Santiago')
# arrival arrow into Santiago
x,y=P(*SN[19][3:5]); o.append(f'<path class="m-flight" d="M{x+6:.0f},{y-6:.0f} Q{x-120:.0f},{y-190:.0f} {x-230:.0f},{y-230:.0f}" fill="none" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round"/>')
o.append(f'<text x="{x-232:.0f}" y="{y-258:.0f}" class="ink2 t-date halo" text-anchor="start">✈ in from Seattle via Dallas,</text><text x="{x-232:.0f}" y="{y-243:.0f}" class="ink2 t-date halo" text-anchor="start">lands Day 1, 08:35 (Alaska award)</text>')

# --- central Chile inset (Pacific, lower left)
CLON0, CLON1, CLAT0, CLAT1 = -71.95, -69.85, -33.85, -32.85
CK = math.cos(math.radians(33.3)); CSX = 165; CW = (CLON1-CLON0)*CK*CSX; CH = (CLAT1-CLAT0)*CSX
CX0 = 14; CY0 = TOP + H_MAP - CH - 10
def PC(lat, lon): return (CX0 + (lon-CLON0)*CK*CSX, CY0 + (CLAT1-lat)*CSX)
zx0,zy0=P(CLAT1,CLON0); zx1,zy1=P(CLAT0,CLON1)
o.append(f'<rect x="{zx0-3:.0f}" y="{zy0-3:.0f}" width="{zx1-zx0+6:.0f}" height="{zy1-zy0+6:.0f}" fill="none" class="frame" stroke-width="1.2" stroke-dasharray="4 3" rx="3"/>')
o.append(f'<line x1="{zx0-3:.0f}" y1="{(zy0+zy1)/2:.0f}" x2="{CX0+CW+1:.0f}" y2="{CY0+CH/2:.0f}" class="frame" stroke-width="1" stroke-dasharray="4 3"/>')
inset_box(o, CX0, CY0, CW, CH, f'Central Chile, {CL_RANGE}', 'chile')
for name,d in land_paths(PC,(CLON0,CLON1,CLAT0,CLAT1)): o.append(f'<path class="land" d="{d}"><title>{name}</title></path>')
for name,la,lo in [('CHILE',-33.78,-71.2),('ARGENTINA',-33.25,-69.95)]:
    x,y=PC(la,lo); o.append(f'<text x="{x:.0f}" y="{y:.0f}" class="ink3 t-date" text-anchor="middle" letter-spacing="1.5">{name}</text>')
draw_legs(o, PC, CHL)
waypoint(o, PC, *YESO, 'El Yeso (day tour)', -8, 4, 'end', 'Embalse El Yeso, Cajón del Maipo: a day tour from Santiago')
for s_ in S:
    if s_[1] in CHI: draw_stop(o, PC, s_, dates=False, r=7.5)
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
for name,la,lo in [('HONDURAS',13.3,-84.2),('NICARAGUA',12.5,-84.4),('COSTA RICA',10.75,-83.95),('PANAMA',7.9,-80.6)]:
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
o.append(f'<text x="32" y="64" class="ink2 t-sub">Day 1 = landing in Santiago, 08:35 · ✈ home from Managua on {HOME} · 🎭 Bolivia’s Carnaval in Sucre · hubs only, Guatemala dropped (a revisit)</text>')
# legend + itinerary list
ly=TOP+H_MAP+30; lx=32
o.append(f'<text x="{lx}" y="{ly}" class="ink t-stop">How each leg is travelled</text>')
for i,(k,v) in enumerate(MODES.items()):
    x0=lx+i*190; y0=ly+20; dash=f' stroke-dasharray="{v[2]}"' if v[2] else ''
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+44}" y2="{y0}" class="m-{k}" stroke-width="{v[3]+0.5}" stroke-linecap="round"{dash}/><text x="{x0+52}" y="{y0+4}" class="ink t-leg">{v[4]}</text>')
ty=ly+56; SD=sorted(S, key=lambda s_: DISP.get(s_[0], s_[0])); cols=[SD[:7],SD[7:14],SD[14:]]
o.append(f'<text x="{lx}" y="{ty}" class="ink t-stop">Stops (trip days)</text>')
for ci,col in enumerate(cols):
    for ri,s_ in enumerate(col):
        x0=lx+(0,290,590)[ci]; y0=ty+20+ri*17
        o.append(alink(GUIDES[s_[0]], f'<text x="{x0}" y="{y0}" class="ink t-list"><tspan font-weight="700">{DISP.get(s_[0], s_[0])}.</tspan> {s_[1]} <tspan class="ink2">{s_[2]}</tspan></text>'))
ny=ty+20+7*17+10
NOTES = [
 'Flights: ✈ in to Santiago, Santiago → Calama, Sucre → La Paz, Arequipa → Lima → Panama City, ✈ home from Managua. The rest is overland or by boat.',
 'Longest days: the 3-day jeep tour from San Pedro across the Lípez to Uyuni, Boquete → San José (Tracopa), and Liberia → Ometepe (the Peñas Blancas border).',
 'Altitude: 4 nights in San Pedro (2,400 m) before the jeep tour climbs to 4,900 m. Click a stop for its guide; extras and fallbacks are in alternatives.md.',
 'Beds, buses and flights re-checked in Dec 2026 for the new days (see itinerary.md). Nothing is booked yet.',
]
for i,t in enumerate(NOTES): o.append(f'<text x="{lx}" y="{ny+i*18}" class="ink2 t-note">{t}</text>')
o.append('</svg>')
open(OUT,'w',encoding='utf-8').write('\n'.join(o)); print(OUT, W, H)
