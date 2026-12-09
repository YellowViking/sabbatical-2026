#!/usr/bin/env python3
"""Day-by-day route map for a trip guide: Google Maps base (its own embed) + each day's driving loop drawn along the roads.

Usage:
  python3 tools/route-map/day_routes_map.py plan.json OUTDIR      → OUTDIR/<id>.html (+ OUTDIR/<id>-routes.json cache)
  IDS='["<id>"]' DIR=OUTDIR OUT=<img dir> WAIT=5000 VW=1300 VH=1300 node ~/.local/share/cdp-tools/pw.mjs tools/route-map/stop_map_shot.mjs

plan.json = {"id": "big-island", "w": 1000, "h": 1180, "t": "m",          # t: m roadmap, p terrain
             "bases": [{"lat":.., "lng":.., "label": "Base 1", "color": "#2e7d32", "icon": "★"}],
             "days":  [{"n": "2", "title": "Volcano summit", "color": "#c62828", "via": [[lat,lng], …],   # driving order, base→…→base
                        "stops": [[lat,lng], …], "dash": false}],
             "labels": [{"lat":.., "lng":.., "text": "Hilo", "dx": 8, "dy": 4, "anchor": "start"}],
             "legend": {"x": 640, "y": 16, "title": "Day by day"},
             "fit": [[lat, lng], [lat, lng]]}                                     # optional: frame this box instead of every route

A stop can carry a label: [lat, lng, "name", dx, dy, "start|end|middle", "中文名"] (detail maps); "badge": [lat, lng] puts the day number there.
Bilingual maps: labels and bases take "zh" (drawn after the English, same line; a base with "stack": true puts it on a second line), stops a 7th item (drawn on a second line),
days "zh" and the legend "title_zh" (second line under the English).

Road geometry comes from the public OSRM router (router.project-osrm.org, driving, simplified) and is cached next to the HTML,
so redrawing doesn't call it again. Days that share a road are drawn side by side (offset a few px, like a transit map).
Pins and lines are placed by 256-px Web Mercator at the same integer zoom as the embed (see stop_map.py for the trick that hides
the embed's "View larger map" card).
"""
import json, math, os, subprocess, sys

FONT = 'Helvetica,Arial,&quot;PingFang SC&quot;,&quot;Hiragino Sans GB&quot;,&quot;Noto Sans CJK SC&quot;,sans-serif'


def esc(t):
    return str(t).replace('&', '&amp;').replace('<', '&lt;')


def both(en, zh):
    return f'{en} {zh}' if zh else en

sys.path.insert(0, os.path.dirname(__file__))
from stop_map import px, unpx  # noqa: E402


def osrm(via):
    coords = ';'.join(f'{lng:.6f},{lat:.6f}' for lat, lng in via)
    u = f'https://router.project-osrm.org/route/v1/driving/{coords}?overview=full&geometries=geojson'
    r = json.loads(subprocess.check_output(['curl', '-s', '--max-time', '60', u]))
    if r.get('code') != 'Ok':
        raise SystemExit(f'OSRM: {r.get("code")} {r.get("message")}')
    return [[lat, lng] for lng, lat in r['routes'][0]['geometry']['coordinates']], r['routes'][0]['duration'], r['routes'][0]['distance']


def offset(pts, d, w=6, axis=(0.97, 0.24), thr=0.35):
    """Shift a screen-space polyline sideways by d px. The side is fixed against a common axis, so two days driving the same road in
    opposite directions still get separate lanes; a smoothed tangent plus hysteresis keeps wiggly north-south roads from zigzagging."""
    if d == 0 or len(pts) < 2:
        return pts
    n, flips, flip = len(pts), [], None
    for i in range(n):
        a, b = pts[max(i - w, 0)], pts[min(i + w, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        c = (dx * axis[0] + dy * axis[1]) / (math.hypot(dx, dy) or 1)
        if flip is None or abs(c) > thr:
            flip = c < 0
        flips.append(flip)
    out = []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        if flips[i]:
            dx, dy = -dx, -dy
        L = math.hypot(dx, dy) or 1
        out.append((x - dy / L * d, y + dx / L * d))
    return out


def thin(pts, tol=1.2):
    out = [pts[0]]
    for p in pts[1:]:
        if math.hypot(p[0] - out[-1][0], p[1] - out[-1][1]) >= tol:
            out.append(p)
    return out


def page(m, routes):
    W, H, pad = m.get('w', 1000), m.get('h', 1000), m.get('pad', 40)
    allp = [(b['lat'], b['lng']) for b in m.get('bases', [])]
    for d in m['days']:
        allp += [tuple(p) for p in routes[d['n']]['path']]
    if m.get('fit'):
        allp = [tuple(p) for p in m['fit']]
    z = m.get('z') or 17
    if not m.get('z'):
        while z > 3:
            xs, ys = zip(*[px(a, b, z) for a, b in allp])
            if max(xs) - min(xs) <= W - 2 * pad and max(ys) - min(ys) <= H - 2 * pad:
                break
            z -= 1
    xs, ys = zip(*[px(a, b, z) for a, b in allp])
    cx, cy = (max(xs) + min(xs)) / 2 + m.get('shift_x', 0), (max(ys) + min(ys)) / 2 + m.get('shift_y', 0)
    x0, y0 = cx - W / 2, cy - H / 2
    P = lambda lat, lng: (px(lat, lng, z)[0] - x0, px(lat, lng, z)[1] - y0)
    T = 70
    clat, clng = unpx(cx, cy, z)
    base = (f'<iframe src="https://maps.google.com/maps?ll={clat:.6f},{clng:.6f}&z={z}&t={m.get("t", "m")}&hl=en&output=embed" '
            f'style="position:absolute;left:0;top:-{T}px;width:{W}px;height:{H + 2 * T}px;border:0"></iframe>')
    svg = [f'<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0" xmlns="http://www.w3.org/2000/svg">']
    step = m.get('offset_px', 3.2)
    n = len(m['days'])
    for i, d in enumerate(m['days']):
        pts = thin([P(a, b) for a, b in routes[d['n']]['path']])
        k = d.get('lane', i - (n - 1) / 2)
        pts = offset(pts, k * step)
        dstr = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        dash = ' stroke-dasharray="7 5"' if d.get('dash') else ''
        svg.append(f'<path d="{dstr}" fill="none" stroke="#fff" stroke-width="5.5" stroke-linejoin="round" stroke-linecap="round" opacity=".85"/>')
        svg.append(f'<path d="{dstr}" fill="none" stroke="{d["color"]}" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"{dash}/>')
    for d in m['days']:
        for s in d.get('stops', []):
            x, y = P(s[0], s[1])
            svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{m.get("stop_r", 5)}" fill="{d["color"]}" stroke="#fff" stroke-width="2"/>')
            if len(s) > 2 and s[2]:
                dx, dy, a = (list(s[3:6]) + [9, 4, 'start'][max(len(s) - 3, 0):])[:3]
                zh = s[6] if len(s) > 6 else ''
                tx = x + dx
                if dx * dx + dy * dy > 900:   # label moved away from its dot: draw a thin leader line
                    svg.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{y + dy - 4:.1f}" stroke="#fff" stroke-width="3" opacity=".8"/>'
                               f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{y + dy - 4:.1f}" stroke="{d["color"]}" stroke-width="1.2"/>')
                line2 = f'<tspan x="{tx:.1f}" dy="14">{esc(zh)}</tspan>' if zh else ''
                svg.append(f'<text x="{tx:.1f}" y="{y + dy:.1f}" text-anchor="{a}" style="font:600 12px {FONT};'
                           f'paint-order:stroke;stroke:#fff;stroke-width:3.5px;fill:{d["color"]}">{esc(s[2])}{line2}</text>')
    for l in m.get('labels', []):
        x, y = P(l['lat'], l['lng'])
        a = l.get('anchor', 'start')
        t = esc(both(l['text'], l.get('zh')))
        svg.append(f'<text x="{x + l.get("dx", 8):.1f}" y="{y + l.get("dy", 4):.1f}" text-anchor="{a}" '
                   f'style="font:600 13px {FONT};paint-order:stroke;stroke:#fff;stroke-width:3.5px;fill:#222">{t}</text>')
    for d in m['days']:
        if d.get('badge') is None:
            continue
        x, y = P(*d['badge'])
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{d["color"]}" stroke="#fff" stroke-width="2.5"/>'
                   f'<text x="{x:.1f}" y="{y + 4.6:.1f}" text-anchor="middle" style="font:bold 13px Helvetica,Arial,sans-serif;fill:#fff">{d["n"]}</text>')
    for b in m.get('bases', []):
        x, y = P(b['lat'], b['lng'])
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="{b.get("color", "#2e7d32")}" stroke="#fff" stroke-width="3"/>'
                   f'<text x="{x:.1f}" y="{y + 6:.1f}" text-anchor="middle" style="font:bold 17px Helvetica,Arial,sans-serif;fill:#fff">{b.get("icon", "★")}</text>')
        if b.get('label'):
            a, tx = b.get('anchor', 'start'), x + b.get('dx', 22)
            if b.get('stack') and b.get('zh'):   # Chinese on a second line under the English
                t = f'{esc(b["label"])}<tspan x="{tx:.1f}" dy="16">{esc(b["zh"])}</tspan>'
            else:
                t = esc(both(b['label'], b.get('zh')))
            svg.append(f'<text x="{tx:.1f}" y="{y + b.get("dy", 5):.1f}" text-anchor="{a}" '
                       f'style="font:bold 14px {FONT};paint-order:stroke;stroke:#fff;stroke-width:4px;fill:{b.get("color", "#2e7d32")}">{t}</text>')
    svg.append('</svg>')
    lg = m.get('legend', {})
    rows = ''.join(f'<div style="margin:2px 0;white-space:nowrap"><span style="display:inline-block;width:20px;height:20px;border-radius:50%;background:{d["color"]};'
                   f'color:#fff;font:bold 11px/20px Helvetica,Arial,sans-serif;text-align:center;margin-right:6px;vertical-align:middle">{d["n"]}</span>'
                   f'<span style="vertical-align:middle">{esc(d["title"])}</span>'
                   + (f'<div style="margin:0 0 3px 26px;font-size:12px;color:#555">{esc(d["zh"])}</div>' if d.get('zh') else '')
                   + '</div>' for d in m['days'] if d.get('title'))
    legend = (f'<div style="position:absolute;left:{lg.get("x", 10)}px;top:{lg.get("y", 10)}px;background:rgba(255,255,255,.92);padding:8px 10px;'
              f'border-radius:6px;box-shadow:0 1px 4px rgba(0,0,0,.3);font:13px {FONT};color:#222">'
              f'<div style="font-weight:bold;margin-bottom:4px">{esc(lg.get("title", ""))}'
              + (f'<div style="font-weight:normal;font-size:12px;color:#555">{esc(lg["title_zh"])}</div>' if lg.get('title_zh') else '')
              + f'</div>{rows}{lg.get("foot", "")}</div>')
    credit = (f'<div style="position:absolute;right:6px;bottom:4px;font:11px Helvetica,Arial,sans-serif;color:#444;background:rgba(255,255,255,.75);'
              f'padding:1px 4px">Map data © {__import__("datetime").date.today().year} Google · routes: OSRM / © OpenStreetMap contributors</div>')
    return (f'<!doctype html><html><body style="margin:0"><div id="map" style="position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#e8e4da">'
            + base + ''.join(svg) + legend + credit + '</div></body></html>')


if __name__ == '__main__':
    m, out = json.load(open(sys.argv[1])), sys.argv[2]
    os.makedirs(out, exist_ok=True)
    cache_f = os.path.join(out, m['id'] + '-routes.json')
    cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
    routes = {}
    for d in m['days']:
        key = json.dumps(d['via'])
        if cache.get(d['n'], {}).get('key') != key:
            path, sec, metres = osrm(d['via'])
            cache[d['n']] = {'key': key, 'path': path, 'sec': sec, 'm': metres}
        routes[d['n']] = cache[d['n']]
        print(f"day {d['n']}: {routes[d['n']]['sec'] / 3600:.1f} h, {routes[d['n']]['m'] / 1000:.0f} km by road")
    json.dump(cache, open(cache_f, 'w'))
    open(os.path.join(out, m['id'] + '.html'), 'w').write(page(m, routes))
    print(os.path.join(out, m['id'] + '.html'))
