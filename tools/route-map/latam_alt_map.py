# LatAm alternatives map (v7, the mountain route): the main route faded, the open alternatives and fallbacks in colour,
# and the stops dropped from earlier routes as small grey pins. Reuses the base (projection, land, stops, legs, CSS)
# from latam_plan_map.py, so trip days follow trips/latam/schedule.json. Trip days only, never calendar dates. Usage:
#   python3 tools/route-map/latam_alt_map.py /tmp/countries.geojson trips/latam/latam-alternatives-map.svg
import sys, os, math, json
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'latam_plan_map.py'), encoding='utf-8').read()
exec(SRC[:SRC.index("o=[f'<svg")])          # defines W, P, S, SN, L, CAL, MODES, GUIDES, land_paths, path, alink, CSS, …
LAT0 = -40.3; H_MAP = (LAT1 - LAT0) * SX   # a little further south than the route map, for Pucón

AC = {  # alternative colours: light, dark (legible on both page colours)
 'xmas': ('#c2185b','#f06292'), 'opt1': ('#7b1fa2','#ce93d8'), 'optc': ('#2e7d32','#81c784'),
 'planb':('#00838f','#4dd0e1'), 'hon':  ('#6d4c41','#bcaaa4'), 'day':  ('#c98500','#eda100'),
}
CSS_ALT = (CSS + ''.join(f"  .a-{k} {{ stroke: {v[0]}; }} .af-{k} {{ fill: {v[0]}; }}\n" for k,v in AC.items())
           + "  @media (prefers-color-scheme: dark) {\n" + ''.join(f"    .a-{k} {{ stroke: {v[1]}; }} .af-{k} {{ fill: {v[1]}; }}\n" for k,v in AC.items()) + "  }\n")
# waypoints (lat, lon)
TALCA, LIRCAY, VILOS, SERENA, VICUNA = (-35.43,-71.66), (-35.6,-71.07), (-31.91,-71.51), (-29.9,-71.25), (-30.03,-70.71)
VALLENAR, COPIAPO, CHANARAL, RUTA5, BAQUEDANO, CALAMA = (-28.57,-70.76), (-27.37,-70.33), (-26.35,-70.62), (-25.4,-70.05), (-23.33,-69.85), (-22.46,-68.93)
CHILLAN, TEMUCO, PUCON, OLMUE = (-36.6,-72.1), (-38.74,-72.6), (-39.27,-71.98), (-32.99,-71.19)
CAMANA, CHALA, NAZCA, HUACA, PARACAS = (-16.62,-72.71), (-15.86,-74.25), (-14.83,-74.94), (-14.09,-75.76), (-13.83,-76.25)
GUALACA, FORTUNA_RES, CHIRIQUI_G, ALMIRANTE, BOCAS = (8.53,-82.3), (8.75,-82.22), (8.94,-82.12), (9.3,-82.4), (9.34,-82.24)
OCOTAL, LASMANOS, TEGUS, COMAYAGUA, YOJOA, SPS = (13.63,-86.47), (13.79,-86.53), (14.07,-87.19), (14.46,-87.64), (14.88,-88.0), (15.5,-88.03)
COPAN, CHIQUI, LACEIBA, UTILA = (14.84,-89.15), (14.8,-89.54), (15.77,-86.79), (16.1,-86.93)
# alternative legs: (colour key, drawn like this mode, stops/waypoints, opacity, guide)
ALEGS = [
 ('xmas','bus',[4,5,MDZ],1,'mendoza'),
 ('opt1','bus',[1,TALCA,CHILLAN,TEMUCO,PUCON],0.5,'pucon'),
 ('opt1','bus',[3,1,TALCA,LIRCAY,TALCA,1,VILOS,SERENA,VICUNA,SERENA,VALLENAR,COPIAPO,CHANARAL,RUTA5,BAQUEDANO,CALAMA,9],1,'la-serena-elqui'),
 ('optc','bus',[17,CAMANA,CHALA,NAZCA,HUACA,PARACAS,LIMA],1,'huacachina-paracas'),
 ('planb','bus',[20,GUALACA,FORTUNA_RES,CHIRIQUI_G,ALMIRANTE],1,'bocas-del-toro'), ('planb','boat',[ALMIRANTE,BOCAS],1,'bocas-del-toro'),
 ('planb','bus',[GUALACA,DAVID,PCANOAS,SISIDRO],1,'bocas-del-toro'),
 ('day','bus',[27,SOMOTO],1,'somoto'),
 ('hon','bus',[27,OCOTAL,LASMANOS,TEGUS,COMAYAGUA,YOJOA,SPS,COPAN,CHIQUI,GUA,29],1,'copan-ruinas'),
 ('hon','bus',[SPS,LACEIBA],1,'utila'), ('hon','boat',[LACEIBA,UTILA],1,'utila'),
]
MAIN_KEYS = {'xmas','opt1','optc'}            # drawn on the main map; the rest only in the Central America inset
_days = lambda n: SN[n][2]
_d0 = lambda n: int(SN[n][2].replace('Day ','').split('–')[0])
# lettered pins: (letter, colour key, guide, map label, legend text, (lat, lon), panel, label dx/dy/anchor, pin nudge, opacity)
PINS = [
 ('A','xmas','mendoza','Mendoza', f'🎄 Christmas fallback: Mendoza city, {_days(5)} in Manso Hostel instead of the Las Vegas cabin, then the same night bus to Tucumán', MDZ,'chile',(11,4,'start'),(0,0),1),
 ('B','opt1','olmue-la-campana','Olmué / La Campana', 'Option 1 (not taken): Olmué and La Campana park, the Ocoa palm-valley hike inland from Valparaíso', OLMUE,'chile',(-8,-12,'middle'),(0,0),1),
 ('C','opt1','altos-de-lircay','Altos de Lircay', 'Option 1 (not taken): Altos de Lircay near Talca, the Enladrillado plateau hike', LIRCAY,'chile',(11,4,'start'),(0,0),1),
 ('D','opt1','la-serena-elqui','La Serena + Elqui', 'Option 1 (not taken): La Serena and the Elqui Valley\'s dark skies, then north to San Pedro, skipping Mendoza and the Argentine north-west', SERENA,'chile',(0,-12,'middle'),(0,0),1),
 ('E','opt1','pucon','Pucón (rejected: wet)', 'Pucón (Villarrica, Huerquehue): rejected, wet (38% of days with rain against 6% at Lircay) and the crater climb suspended', PUCON,'main',(11,4,'start'),(0,0),0.75),
 ('F','optc','huacachina-paracas','Huacachina + Paracas', 'Option C, +3 days: Arequipa → Nazca → Huacachina → Paracas → Lima by bus, then ✈ Lima → Panama as planned', HUACA,'main',(-11,4,'end'),(-26,22),1),
 ('G','planb','bocas-del-toro','Bocas del Toro', f'Chirripó Plan B: Boquete → Bocas del Toro instead of San Gerardo de Rivas ({_days(21)}) if there\'s no permit, then back into Costa Rica via David', BOCAS,'ca',(11,4,'start'),(8,-18),1),
 ('H','day','somoto','Somoto Canyon', f'Somoto Canyon: day trip from Estelí (Day {_d0(27)+1}), no extra night', SOMOTO,'ca',(-11,4,'end'),(-18,-14),1),
 ('I','hon','copan-ruinas','Copán Ruinas', 'Honduras, strictly optional, between Nicaragua and Guatemala: Copán Ruinas, the Maya site by the Guatemalan border', COPAN,'ca',(0,-12,'middle'),(0,0),1),
 ('J','hon','lago-de-yojoa','Lago de Yojoa', 'Honduras, strictly optional: Lago de Yojoa (Pulhapanzak falls, cloud-forest trails)', YOJOA,'ca',(11,4,'start'),(0,0),1),
 ('K','hon','utila','Utila', 'Honduras, strictly optional: Utila in the Bay Islands, by ferry from La Ceiba', UTILA,'ca',(11,4,'start'),(0,0),1),
]
# stops dropped from earlier routes: (guide, map label, legend label, (lat, lon) or None = list only, panel)
DROPPED = [
 ('torres-del-paine','','Torres del Paine (far south)',None,None),
 ('foz-do-iguacu','Foz do Iguaçu','Foz do Iguaçu',(-25.55,-54.58),'main'), ('asuncion','Asunción','Asunción',(-25.28,-57.63),'main'),
 ('encarnacion','Encarnación','Encarnación',(-27.33,-55.87),'main'), ('montevideo','Montevideo','Montevideo',(-34.9,-56.16),'main'),
 ('colonia','Colonia','Colonia',(-34.47,-57.84),'main'), ('cordoba','Córdoba','Córdoba',(-31.42,-64.18),'main'),
 ('rio-de-janeiro','Rio','Rio de Janeiro',(-22.91,-43.18),'main'), ('teresopolis','Teresópolis','Teresópolis',(-22.41,-42.97),'main'),
 ('ilha-grande','Ilha Grande','Ilha Grande',(-23.14,-44.17),'main'), ('paraty','Paraty','Paraty',(-23.22,-44.71),'main'),
 ('sao-paulo','São Paulo','São Paulo',(-23.55,-46.63),'main'), ('curitiba','Curitiba','Curitiba',(-25.43,-49.27),'main'),
 ('florianopolis','Florianópolis','Florianópolis',(-27.6,-48.5),'main'), ('porto-alegre','Porto Alegre','Porto Alegre',(-30.03,-51.23),'main'),
 ('punta-del-diablo','Punta del Diablo','Punta del Diablo',(-34.04,-53.54),'main'), ('cabo-polonio','Cabo Polonio','Cabo Polonio',(-34.4,-53.78),'main'),
 ('uvita','Uvita','Uvita',(9.16,-83.74),'ca'), ('la-fortuna','La Fortuna','La Fortuna',(10.47,-84.64),'ca'),
 ('rincon-de-la-vieja','Rincón de la Vieja','Rincón de la Vieja',(10.77,-85.35),'ca'), ('san-juan-del-sur','San Juan del Sur','San Juan del Sur',(11.25,-85.87),'ca'),
]
PLACE_FIRST = ['teresopolis','rio-de-janeiro','ilha-grande','paraty','sao-paulo','cabo-polonio','punta-del-diablo','montevideo','colonia']

# --- label placement: every panel keeps a list of occupied boxes; grey labels take the first free spot around their pin
BOXES = []; PANEL = [0, 0, W, 10**4]
def occupy(x0, y0, x1, y1): BOXES.append((x0, y0, x1, y1))
def occ_dot(x, y, r): occupy(x-r, y-r, x+r, y+r)
def text_box(x, y, txt, anc, fs):
    w = len(txt)*fs*0.56; x0 = x if anc=='start' else x-w if anc=='end' else x-w/2
    return (x0, y-fs*0.8, x0+w, y+fs*0.25)
def overlap(a, b): return max(0, min(a[2],b[2])-max(a[0],b[0])) * max(0, min(a[3],b[3])-max(a[1],b[1]))
def place_label(x, y, txt, r, fs=10.5):
    best = None
    for dx,dy,anc in [(r+3,3.5,'start'),(-r-3,3.5,'end'),(0,-r-4,'middle'),(0,r+11,'middle'),(r+2,-r-2,'start'),(r+2,r+10,'start'),(-r-2,-r-2,'end'),(-r-2,r+10,'end')]:
        b = text_box(x+dx, y+dy, txt, anc, fs)
        out = b[0] < PANEL[0]+2 or b[2] > PANEL[2]-2 or b[1] < PANEL[1]+2 or b[3] > PANEL[3]-2
        cost = sum(overlap(b, ob) for ob in BOXES) + (10**6 if out else 0)
        if best is None or cost < best[0]: best = (cost, dx, dy, anc, b)
        if cost == 0: break
    BOXES.append(best[4]); return best[1:4]

def alt_leg(o, proj, key, style, items, op, guide):
    m = MODES[style]; d = path(style, items, proj)
    o.append(f'<path class="ring" d="{d}" fill="none" stroke-width="{m[3]+3.4}" stroke-linecap="round" stroke-linejoin="round" opacity="{0.9*op:.2f}" pointer-events="none"/>')
    o.append(alink(guide, f'<path class="a-{key}" d="{d}" fill="none" stroke-width="{m[3]+0.4}" stroke-dasharray="{m[2]}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"><title>{m[4]} (click for the guide)</title></path>'))
def faded_stop(o, proj, s_, r=6, op=0.55):
    x,y = proj(*s_[3:5]); occ_dot(x, y, r)
    o.append(alink(GUIDES[s_[0]], f'<g opacity="{op}"><title>{s_[0]}. {s_[1]}: {s_[2]} (main route; click for the guide)</title><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="dot ring" stroke-width="1.5"/>'
                                  f'<text x="{x:.1f}" y="{y+2.7:.1f}" class="num" font-size="7.5" font-weight="700" text-anchor="middle">{s_[0]}</text></g>'))
def tiny(o, proj, la, lo, cls='dot', tip='', op=1):
    x,y = proj(la,lo); occ_dot(x, y, 3)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" class="{cls} ring" stroke-width="1.2" opacity="{op}">' + (f'<title>{tip}</title>' if tip else '') + '</circle>')
def wp_label(o, proj, la, lo, lab, dx=None, dy=None, anc=None, tip=''):
    x,y = proj(la,lo); occ_dot(x, y, 3)
    if dx is None: dx,dy,anc = place_label(x, y, lab, 3)
    else: BOXES.append(text_box(x+dx, y+dy, lab, anc, 10.5))
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" class="dot ring" stroke-width="1.2"><title>{tip or lab}</title></circle>'
             f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" class="ink2 t-date halo" text-anchor="{anc}">{lab}</text>')
def alt_pin(o, proj, p, r=8.5):
    let,key,guide,lab,txt,(la,lo),_,(dx,dy,anc),(ox,oy),op = p
    x0,y0 = proj(la,lo); x,y = x0+ox, y0+oy
    lead = (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y:.1f}" class="a-{key}" stroke-width="1.4"/>'
            f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="2.6" class="af-{key}"/>') if (ox,oy) != (0,0) else ''
    o.append(alink(guide, f'<g opacity="{op}"><title>{let}. {lab}: {txt} (click for the guide)</title>{lead}<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="af-{key} ring" stroke-width="2"/>'
                          f'<text x="{x:.1f}" y="{y+3.4:.1f}" class="num t-num" text-anchor="middle">{let}</text>'
                          f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" class="ink t-leg halo" font-weight="600" text-anchor="{anc}">{lab}</text></g>'))
    occ_dot(x, y, r); occ_dot(x0, y0, 3); BOXES.append(text_box(x+dx, y+dy, lab, anc, 12.5))
def grey_pin(o, proj, dr):
    guide,lab,full,(la,lo),_ = dr; x,y = proj(la,lo)
    dx,dy,anc = place_label(x, y, lab, 3.5)
    o.append(alink(guide, f'<g opacity="0.85"><title>{full}: dropped from an earlier route (click for the old guide)</title><circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" class="ink3 ring" stroke-width="1.2"/>'
                          f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" class="ink3 t-date halo" text-anchor="{anc}">{lab}</text></g>'))
def grey_pins(o, proj, panel):
    drs = [d for d in DROPPED if d[4] == panel]
    for d in drs: occ_dot(*proj(*d[3]), 3.5)
    for d in sorted(drs, key=lambda d: PLACE_FIRST.index(d[0]) if d[0] in PLACE_FIRST else 99): grey_pin(o, proj, d)
def country(o, proj, name, la, lo, cls='t-country', sp=''):
    x,y = proj(la,lo); o.append(f'<text x="{x:.0f}" y="{y:.0f}" class="ink3 {cls}" text-anchor="middle"{sp}>{name}</text>')
    BOXES.append(text_box(x, y, name, 'middle', 13 if cls=='t-country' else 10.5))
def inset_box(o, x0, y0, w, h, title, cid):
    o.append(f'<rect x="{x0-1:.0f}" y="{y0-30:.0f}" width="{w+2:.0f}" height="{h+31:.0f}" rx="6" class="box" stroke-width="1.2"/>')
    o.append(f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}" class="surface"/>')
    o.append(f'<text x="{x0+10:.0f}" y="{y0-10:.0f}" class="ink t-stop">{title}</text>')
    o.append(f'<clipPath id="{cid}"><rect x="{x0:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}"/></clipPath><g clip-path="url(#{cid})">')

# --- layout: main map, central Chile inset (lower left), Central America inset (top right)
CLON0, CLON1, CLAT0, CLAT1 = -73.2, -67.5, -36.0, -29.5
CK = math.cos(math.radians(32.75)); CSX = 58.5; CW = (CLON1-CLON0)*CK*CSX; CH = (CLAT1-CLAT0)*CSX
CX0 = 14; CY0 = TOP + H_MAP - CH - 10
def PC(lat, lon): return (CX0 + (lon-CLON0)*CK*CSX, CY0 + (CLAT1-lat)*CSX)
ILON0, ILON1, ILAT0, ILAT1 = -92.6, -77.9, 7.6, 16.6
IW = 640; IK = math.cos(math.radians(12.1)); ISX = IW/((ILON1-ILON0)*IK); IH = (ILAT1-ILAT0)*ISX
IX0 = W - IW - 14; IY0 = TOP + 40
def PI(lat, lon): return (IX0 + (lon-ILON0)*IK*ISX, IY0 + (ILAT1-lat)*ISX)

ly = TOP + H_MAP + 30; ROW = 18
HH = int(ly + 22 + len(PINS)*ROW + 16 + 20 + 5*17 + 52)
o=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {HH}" width="{W}" height="{HH}" font-family="system-ui, -apple-system, \'Segoe UI\', sans-serif">',
   '<title>Latin America v7, the mountain route: alternatives and fallbacks (Christmas in Mendoza, Option 1 in Chile, option C up the Peruvian coast, Bocas del Toro, Somoto, Honduras) and the stops dropped from earlier routes</title>',
   f'<style>{CSS_ALT}</style>',
   f'<rect width="{W}" height="{HH}" class="page"/>', f'<rect x="0" y="{TOP}" width="{W}" height="{H_MAP:.0f}" class="surface"/>',
   f'<clipPath id="map"><rect x="0" y="{TOP}" width="{W}" height="{H_MAP:.0f}"/></clipPath>','<g clip-path="url(#map)">']
for name,d in land_paths(P,(LON0,LON1,LAT0,LAT1)): o.append(f'<path class="land" d="{d}"><title>{name}</title></path>')
PANEL[:] = [0, TOP, W, TOP+H_MAP]
occupy(CX0-1, CY0-30, CX0+CW+1, CY0+CH+1); occupy(IX0-1, IY0-30, IX0+IW+1, IY0+IH+1)
for name,la,lo in [('BRAZIL',-10,-52),('BOLIVIA',-17.5,-62.5),('PERU',-9,-74),('CHILE',-26.5,-73.8),('ARGENTINA',-37,-66),('PARAGUAY',-21.8,-59),('URUGUAY',-32.4,-55.6),('ECUADOR',-1.8,-79.6)]:
    country(o, P, name, la, lo)
draw_legs(o, P, L, op=0.22)                                  # the main route, faded
for k,st_,items,op,gd in ALEGS:
    if k in MAIN_KEYS: alt_leg(o, P, k, st_, items, op, gd)
for s_ in S:
    if 6 <= s_[0] <= 17: faded_stop(o, P, s_)
    else: tiny(o, P, *s_[3:5], tip=f'{s_[0]}. {s_[1]}: {s_[2]}', op=0.5)
wp_label(o, P, *LIMA, 'Lima', -7, 4, 'end', 'Lima: option C ends here; ✈ to Panama either way')
tiny(o, P, *PARACAS, tip='Paracas (Ballestas islands)')
wp_label(o, P, *NAZCA, 'Nazca', 0, 14, 'middle', 'Nazca (the Lines by plane, with option C)')
for p in PINS:
    if p[6] == 'main': alt_pin(o, P, p)
    else: tiny(o, P, *p[5], cls=f'af-{p[1]}', tip=f'{p[0]}. {p[3]}')
grey_pins(o, P, 'main')
o.append('</g>')

# central Chile + Mendoza inset
BOXES.clear(); PANEL[:] = [CX0, CY0, CX0+CW, CY0+CH]
zx0,zy0 = P(CLAT1,CLON0); zx1,zy1 = P(CLAT0,CLON1)
o.append(f'<rect x="{zx0-2:.0f}" y="{zy0-2:.0f}" width="{zx1-zx0+4:.0f}" height="{zy1-zy0+4:.0f}" fill="none" class="frame" stroke-width="1.2" stroke-dasharray="4 3" rx="3"/>')
o.append(f'<line x1="{zx0-2:.0f}" y1="{(zy0+zy1)/2:.0f}" x2="{CX0+CW+1:.0f}" y2="{CY0+CH/2:.0f}" class="frame" stroke-width="1" stroke-dasharray="4 3"/>')
inset_box(o, CX0, CY0, CW, CH, f'Central Chile + Mendoza, {CL_RANGE}', 'chile')
for name,d in land_paths(PC,(CLON0,CLON1,CLAT0,CLAT1)): o.append(f'<path class="land" d="{d}"><title>{name}</title></path>')
country(o, PC, 'CHILE', -34.9, -72.3, 't-date', ' letter-spacing="1.5"'); country(o, PC, 'ARGENTINA', -34.9, -68.3, 't-date', ' letter-spacing="1.5"')
draw_legs(o, PC, L[:1], op=0.25)
for k,st_,items,op,gd in ALEGS:
    if k in ('xmas','opt1'): alt_leg(o, PC, k, st_, items, op, gd)
for s_ in S:
    if s_[0] <= 5: faded_stop(o, PC, s_, r=7, op=0.6)
tiny(o, PC, *PASO, tip='Paso Cristo Redentor', op=0.5); tiny(o, PC, *TALCA, tip='Talca'); tiny(o, PC, *VICUNA, tip='Vicuña (Elqui Valley)')
for p in PINS:
    if p[6] == 'chile': alt_pin(o, PC, p)
o.append('</g>')

# Central America inset
BOXES.clear(); PANEL[:] = [IX0, IY0, IX0+IW, IY0+IH]
bx0,by0 = P(ILAT1,ILON0); bx1,by1 = P(ILAT0,ILON1)
o.append(f'<rect x="{bx0:.0f}" y="{by0:.0f}" width="{bx1-bx0:.0f}" height="{by1-by0:.0f}" fill="none" class="frame" stroke-width="1.2" stroke-dasharray="4 3" rx="4"/>')
o.append(f'<line x1="{bx1:.0f}" y1="{(by0+by1)/2:.0f}" x2="{IX0-1:.0f}" y2="{IY0+IH/2:.0f}" class="frame" stroke-width="1" stroke-dasharray="4 3"/>')
inset_box(o, IX0, IY0, IW, IH, f'Central America, {CA_RANGE}', 'inset')
for name,d in land_paths(PI,(ILON0,ILON1,ILAT0,ILAT1)): o.append(f'<path class="land" d="{d}"><title>{name}</title></path>')
for name,la,lo in [('GUATEMALA',15.75,-90.4),('HONDURAS',15.15,-85.6),('EL SALVADOR',13.2,-88.95),('NICARAGUA',12.6,-84.5),('COSTA RICA',10.85,-83.75),('PANAMA',7.85,-80.6)]:
    country(o, PI, name, la, lo, 't-date', ' letter-spacing="1.5"')
draw_legs(o, PI, CAL, op=0.22)
for k,st_,items,op,gd in ALEGS:
    if k not in MAIN_KEYS: alt_leg(o, PI, k, st_, items, op, gd)
for s_ in S:
    if s_[0] >= 18: faded_stop(o, PI, s_)
x,y = PI(*GUA); occ_dot(x, y, 3)
o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" class="dot ring" stroke-width="1.2" opacity="0.5"><title>Guatemala City airport: ✈ home, {HOME}</title></circle>')
for p in PINS:
    if p[6] == 'ca': alt_pin(o, PI, p)
for (la,lo),lab in [(SPS,'San Pedro Sula'),(LACEIBA,'La Ceiba'),(TEGUS,'Tegucigalpa'),(ALMIRANTE,'')]:
    if lab: wp_label(o, PI, la, lo, lab)
    else: tiny(o, PI, la, lo, tip='Almirante (water taxi to Bocas)')
grey_pins(o, PI, 'ca')
o.append('</g>')

# title
o.append('<text x="32" y="40" class="ink t-title">Latin America v7: alternatives and fallbacks for the mountain route</text>')
o.append('<text x="32" y="64" class="ink2 t-sub">Faded = main route · coloured lines + lettered pins = alternatives · grey pins = stops dropped from earlier routes · click anything for its guide</text>')
# legend: lettered alternatives, then the dropped stops, then the notes
lx = 32
o.append(f'<text x="{lx}" y="{ly}" class="ink t-stop">Alternatives and fallbacks (click a row for its guide)</text>')
for i,p in enumerate(PINS):
    y0 = ly + 22 + i*ROW
    o.append(alink(p[2], f'<circle cx="{lx+8}" cy="{y0-4}" r="7.5" class="af-{p[1]} ring" stroke-width="1.5" opacity="{p[9]}"/><text x="{lx+8}" y="{y0-0.6:.1f}" class="num t-num" text-anchor="middle">{p[0]}</text>'
                         f'<text x="{lx+24}" y="{y0}" class="ink t-list"><tspan font-weight="700">{p[4].split(": ",1)[0]}:</tspan> {p[4].split(": ",1)[1]}</text>'))
ty = ly + 22 + len(PINS)*ROW + 16
o.append(f'<text x="{lx}" y="{ty}" class="ink t-stop">Dropped from earlier routes (grey pins; click for the old guide)</text>')
for i,d in enumerate(DROPPED):
    col,row = divmod(i, 5); x0 = lx + col*188; y0 = ty + 20 + row*17
    o.append(alink(d[0], f'<text x="{x0}" y="{y0}" class="ink2 t-list">{d[2]}</text>'))
ny = ty + 20 + 5*17 + 8
o.append(alink('alternatives.md', f'<text x="{lx}" y="{ny}" class="ink2 t-note">More on every option, with costs and the reasoning: <tspan class="ink" font-weight="600">alternatives.md</tspan> (click). The numbered faded dots are the route map\'s stops.</text>'))
o.append(f'<text x="{lx}" y="{ny+18}" class="ink2 t-note">Day 1 = landing in Santiago; ✈ home on {HOME}. Extra days come out of the plan\'s {SPARE} spare days. Beds, buses and flights checked live in Nov–Dec 2026.</text>')
o.append('</svg>')
OUT = sys.argv[2]; open(OUT, 'w', encoding='utf-8').write('\n'.join(o)); print(OUT, W, HH)
