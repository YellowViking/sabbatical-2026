#!/usr/bin/env python3
"""Reschedule the LatAm plan from trips/latam/schedule.json, in TRIP DAYS.

Since 27 Nov 2026 the guides, itinerary, alternatives and budget show no calendar dates for the plan: every plan day
is a trip day, "Day 41" (Day 1 = `trip_day_1` in schedule.json, the arrival day; Day 0 = the flight there). Ranges read
"Day 41 → 45" (arrive → leave) or "Days 41–45". Only three kinds of real date stay in the text:
  * fixed-calendar facts (Christmas, Carnaval, holidays, festivals, a race, the full moon, spring breaks);
  * check dates ("✅ 27 Nov", "checked 26 Nov"), which lie outside the trip window;
  * booking-link dates inside URLs (YYYY-MM-DD, DD-MM-YYYY, Google Flights tfs=), so every link stays one click.

Moving the trip:
  * Whole trip later or earlier: change `start` (and `trip_day_1`) in schedule.json and run --apply. No text changes;
    only the booking links move.
  * One stay longer or shorter: change its `nights`, then run --apply. Later trip days are renumbered in every file,
    day-table rows get their holiday tags recomputed from fixed_events, and links move.

  python3 tools/latam/reschedule.py              # dry run: the calendar, per-stay shifts, what would change
  python3 tools/latam/reschedule.py --apply      # rewrite the files, update schedule.lock.json, redraw both maps
  python3 tools/latam/reschedule.py --to-relative [--apply]   # one-off: turn calendar dates in the text into trip days

After a shift, re-check the lines it prints: weekday-only services and closures may now fall on other days, a festival
written as a trip day ("Carnaval, Days 26–29") keeps its calendar date and so may need a new day number, and when a
stay gets shorter two of its old days land on one new day (the tool lists those rows; merge them by hand).

How a day moves (tests: tools/latam/test_reschedule.py):
  * a day inside a stay keeps its place in that stay (first night → first night); a day-table row's "(Fri)" label
    and holiday tags are recomputed for its new date;
  * the end of a range that is the day a stay ends ("Day 38 → 40") follows that stay's new leaving day, so the
    range grows or shrinks with the stay;
  * in a guide's own file, the day its stay ends is "the day I leave" and stays with that stay, even when a
    different stop follows it now (a stop inserted behind it, or the route reordered);
  * a stay split in two for the same guide (a side trip put in the middle) carries its later days into the new
    second stay, and two stays of one guide merged into one carry the second stay's days into the added nights.
"""
import argparse, base64, datetime as dt, glob, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LATAM = os.path.join(ROOT, 'trips', 'latam'); GUIDES = os.path.join(LATAM, 'guides')
SCHED = os.path.join(LATAM, 'schedule.json'); LOCK = os.path.join(LATAM, 'schedule.lock.json')
FILES = lambda: sorted(glob.glob(os.path.join(GUIDES, '**', '*.md'), recursive=True)) + [os.path.join(LATAM, f) for f in ('itinerary.md', 'alternatives.md', 'budget-forecast.md')]
MON = {'Jan': 1, 'Feb': 2, 'Mar': 3, 'Dec': 12}; MNAME = {v: k for k, v in MON.items()}
WD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
D = dt.date; TD = dt.timedelta
WDR = r'(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)'; MR = r'(?:Dec|Jan|Feb|Mar)'
# lines about fixed-calendar events keep their real dates (only their trip-day tokens move)
EVENT = re.compile(r'Christmas|Navidad|Nochebuena|New Year|Réveillon|Año Nuevo|Carnaval|Carnival|Candelaria|Alasitas|'
                   r'Día del|holiday|feriado|Semana Santa|spring.break|March break|full moon|moon|Carrera|race|festival|'
                   r'Tilcareño|Natal Luz|exodus|\btides?\b', re.I)
TAG_DROP = re.compile(r'^(?:.*(?:Christmas|New Year|Carnaval|Día del Estado|Alasitas).*)$')

def year_for(m): return 2026 if m == 12 else 2027
def fmt(d): return f'{WD[d.weekday()]} {d.day} {MNAME[d.month]}'
def parse_dm(day, mon, yr=None):
    m = MON[mon]; return D(int(yr) if yr else year_for(m), m, int(day))

def compute(S):
    d = D.fromisoformat(S['start']); stays = []
    for s in S['stays']:
        stays.append(dict(s, arr=d, dep=d + TD(days=s['nights']))); d += TD(days=s['nights'])
    return stays

def mapper(old_stays, new_stays, guide=None):
    """old calendar date → new calendar date, following the stay each date belongs to.

    m(d)      a day inside a stay keeps its place in that stay.
    m.end(d)  d as the END of a range: when d is the day a stay ends, it follows that stay's new leaving day.
    m.base(d) the plain mapping with no guide (what a range START uses: "Day 40 → 41" in the Arequipa guide is
              about the next stop, so it follows that stop).
    With `guide`, m is the mapping for that guide's own file: the day one of its stays ends means "the day I leave"
    and stays with that stay, unless the guide's next stay starts that same day.
    """
    new_by = {s['id']: s for s in new_stays}; old_ids = {s['id'] for s in old_stays}
    start_old, end_old = old_stays[0]['arr'], old_stays[-1]['dep']
    start_new, end_new = new_stays[0]['arr'], new_stays[-1]['dep']
    last_night = lambda n: n['arr'] + TD(days=max(n['nights'] - 1, 0))
    def cont(n):
        """later new stays of the same guide that did not exist before: the stay was split in two"""
        i = new_stays.index(n)
        return [t for t in new_stays[i + 1:] if t.get('guide') == n.get('guide') and t['id'] not in old_ids]
    def inside(s, off):
        """night `off` (0 = the arrival day) of old stay s, in the new plan"""
        n = new_by[s['id']]
        if off < n['nights']: return n['arr'] + TD(days=off)
        off -= n['nights']; last = n
        for c in cont(n):
            if off < c['nights']: return c['arr'] + TD(days=off)
            off -= c['nights']; last = c
        return last_night(last)                                   # the stay got shorter: its extra days share the last one
    def dropped(i, off):
        """a stay that is gone: into the added nights of an earlier stay of the same guide (two stays merged),
        else the arrival day of the next stay that survives"""
        s = old_stays[i]
        for j in range(i - 1, -1, -1):
            p = old_stays[j]
            if p.get('guide') != s.get('guide'): continue
            if p['id'] in new_by:
                n = new_by[p['id']]
                if n['nights'] > p['nights']:
                    gone = sum(t['nights'] for t in old_stays[j + 1:i] if t.get('guide') == s.get('guide') and t['id'] not in new_by)
                    return n['arr'] + TD(days=min(p['nights'] + gone + off, n['nights'] - 1))
                break
        for t in old_stays[i + 1:]:
            if t['id'] in new_by: return new_by[t['id']]['arr']
        return end_new
    def base(d):
        if d < start_old - TD(days=1) or d > end_old + TD(days=2): return d          # outside the trip: a fixed date
        if d < start_old: return start_new - (start_old - d)
        if d >= end_old: return end_new + (d - end_old)
        for i, s in enumerate(old_stays):
            if s['arr'] <= d < s['dep']:
                off = (d - s['arr']).days
                return inside(s, off) if s['id'] in new_by else dropped(i, off)
        return d
    def leave(s):
        """the new leaving day of old stay s: the day after the night its last old night landed on, or the end of
        the new stay when that one is longer"""
        x = inside(s, s['nights'] - 1) if s['nights'] else new_by[s['id']]['arr']
        for n in new_stays:
            if n['arr'] <= x < n['dep']: return n['dep']
        return x + TD(days=1)
    def end(d):
        p = d - TD(days=1)
        for s in old_stays:
            if s['arr'] <= p < s['dep']:
                if d == s['dep'] and s['id'] in new_by: return leave(s)
                break
        return base(p) + TD(days=1)
    def m(d):
        if guide:
            for s in old_stays:
                if s.get('guide') == guide and d == s['dep'] and s['id'] in new_by and s['nights'] \
                   and not any(t.get('guide') == guide and t['arr'] <= d < t['dep'] for t in old_stays):
                    return leave(s)
        return base(d)
    m.end = end; m.base = base
    return m

def day_mapper(f, start_old, Tn):
    """the same mapping in trip days: g(n), g.start(n) and g.end(n) for the two ends of a range"""
    conv = lambda fn: (lambda t: Tn(fn(start_old + TD(days=t - 1))))
    g = conv(f); g.start = conv(getattr(f, 'base', f))
    g.end = conv(f.end) if hasattr(f, 'end') else (lambda t: g(t - 1) + 1)
    return g

# ---------- booking links: real dates inside URLs ----------
ISO = re.compile(r'\b(2026-1[12]-\d\d|2027-0[1-3]-\d\d)\b'); DMY = re.compile(r'\b(\d\d)-(\d\d)-(2026|2027)\b')
TFS = re.compile(r'tfs=([A-Za-z0-9_-]+)')
URL = re.compile(r'https?://[^\s)\]>|"]+')
def _dates(u):
    out = [(m.start(), m.end(), D.fromisoformat(m.group(1)), 'iso') for m in ISO.finditer(u)]
    out += [(m.start(), m.end(), D(int(m.group(3)), int(m.group(2)), int(m.group(1))), 'dmy') for m in DMY.finditer(u)]
    return sorted(out)
def _pair_url(mm, f):
    """A check-in/check-out pair inside one link keeps its stay: the last night moves with its stay, check-out = +1 day.
    (Needed when stays are reordered: the old check-out date belongs to the old next stay.)"""
    u = mm.group(0); ds = _dates(u)
    if len(ds) != 2 or not (0 < (ds[1][2] - ds[0][2]).days <= 31): return u
    a = getattr(f, 'base', f)(ds[0][2]); b = f.end(ds[1][2]) if hasattr(f, 'end') else f(ds[1][2] - TD(days=1)) + TD(days=1)
    for (st, en, _, kind), new in sorted(zip(ds, (a, b)), reverse=True):
        txt = new.isoformat() if kind == 'iso' else f'{new.day:02d}-{new.month:02d}-{new.year}'
        u = u[:st] + txt + u[en:]
    return '\x00' + u + '\x01'   # protected from the single-date pass below
def map_urls(s, f):
    s = URL.sub(lambda mm: _pair_url(mm, f), s)
    parts = re.split(r'(\x00[^\x01]*\x01)', s)
    for i, part in enumerate(parts):
        if part.startswith('\x00'): parts[i] = part[1:-1]; continue
        part = ISO.sub(lambda mm: f(D.fromisoformat(mm.group(1))).isoformat(), part)
        parts[i] = DMY.sub(lambda mm: (lambda n: f'{n.day:02d}-{n.month:02d}-{n.year}')(f(D(int(mm.group(3)), int(mm.group(2)), int(mm.group(1))))), part)
    s = ''.join(parts)
    def tfs(mm):
        raw = mm.group(1); pad = '=' * (-len(raw) % 4)
        try: b = base64.urlsafe_b64decode(raw + pad)
        except Exception: return mm.group(0)
        b2 = re.sub(rb'(2026-1[12]-\d\d|2027-0[1-3]-\d\d)', lambda x: f(D.fromisoformat(x.group(1).decode())).isoformat().encode(), b)
        return 'tfs=' + base64.urlsafe_b64encode(b2).decode().rstrip('=')
    return TFS.sub(tfs, s)

# ---------- trip-day tokens ----------
DAYTOK = re.compile(r'\b(?P<w>Days?) (?P<a>\d{1,3})(?:(?P<sep> → |–)(?P<b>\d{1,3}))?\b(?! of the)')
DAYROW = re.compile(rf'^\| \*\*Day (?P<n>\d{{1,3}})\*\*(?: \((?P<wd>{WDR})\))?(?P<tags>(?: · [^|]*)?) ?\|(?P<rest>.*)$')   # tags and a weekday label are optional

def map_days(s, g):
    """g: old trip day → new trip day; a day_mapper also gives the two ends of a range their own rules"""
    start = getattr(g, 'start', g); end = getattr(g, 'end', lambda b: g(b - 1) + 1)
    def rep(mm):
        a = int(mm.group('a'))
        if mm.group('b') is None: return f"{mm.group('w')} {g(a)}"
        b = int(mm.group('b'))
        if b > a: return f"{mm.group('w')} {start(a)}{mm.group('sep')}{end(b)}"   # the leaving day follows its stay
        return f"{mm.group('w')} {g(a)}{mm.group('sep')}{g(b)}"
    return DAYTOK.sub(rep, s)

def collisions(pairs):
    """[(old day, new day)] of one file's day-table rows → [(new day, [old days])] where different old days now share a day"""
    by = {}
    for o, n in pairs: by.setdefault(n, [])
    for o, n in pairs:
        if o not in by[n]: by[n].append(o)
    return [(n, olds) for n, olds in sorted(by.items()) if len(olds) > 1]

def day_row(n, tags, rest, date, events, wd=False):
    """a day-table row for trip day n on `date`: holiday tags recomputed; a "(Fri)" label, if the row had one, too"""
    labels = {e['label'] for e in events}        # every event tag is dropped and added back, so a second run changes nothing
    keep = [x.strip() for x in tags.split(' · ') if x.strip() and not TAG_DROP.match(x.strip()) and x.strip() not in labels]
    ev = [e['label'] for e in events if e['date'] == date.isoformat()]
    return f"| **Day {n}**{' (' + WD[date.weekday()] + ')' if wd else ''}{''.join(' · ' + x for x in keep + ev)} |{rest}"

# ---------- one-off conversion: calendar dates in the text → trip days ----------
_D1 = rf'(?:(?P<wd1>{WDR}) )?(?P<d1>\d{{1,2}})(?: (?P<m1>{MR}))?(?: (?P<y1>2026|2027))?'
_D2 = rf'(?:(?P<wd2>{WDR}) )?(?P<d2>\d{{1,2}}) (?P<m2>{MR})\b(?: (?P<y2>2026|2027))?'
R_ARROW = re.compile(rf'\b{_D1} → {_D2}')
R_DASH = re.compile(rf'\b{_D1} ?[–-] ?{_D2}')
R_ONE = re.compile(rf'\b(?:(?P<wd>{WDR}) )?(?P<d>\d{{1,2}}) (?P<m>{MR})\b(?! (?:19|20)(?!26|27)\d\d)(?: (?P<y>2026|2027))?')   # other years ("1 Mar 2016") are history, not trip dates
URLSPAN = re.compile(r'\]\([^)]*\)|(?:href|src)="[^"]*"|https?://\S+')

def _safe(fn):
    def w(mm):
        try: return fn(mm)
        except (ValueError, KeyError): return mm.group(0)
    return w

def to_rel_text(s, T, inwin):
    def two(mm):
        d2 = parse_dm(mm.group('d2'), mm.group('m2'), mm.group('y2'))
        d1 = parse_dm(mm.group('d1'), mm.group('m1') or mm.group('m2'), mm.group('y1') or (mm.group('y2') if not mm.group('m1') else None))
        if not mm.group('m1') and d1 > d2:
            pm = (d2.month - 2) % 12 + 1
            if pm not in MNAME: return None, None
            d1 = parse_dm(mm.group('d1'), MNAME[pm])
        return d1, d2
    def arrow(mm):
        d1, d2 = two(mm)
        return f'Day {T(d1)} → {T(d2)}' if d1 and inwin(d1) and inwin(d2) else mm.group(0)
    def dash(mm):
        d1, d2 = two(mm)
        return f'Days {T(d1)}–{T(d2)}' if d1 and inwin(d1) and inwin(d2) else mm.group(0)
    def one(mm):
        d = parse_dm(mm.group('d'), mm.group('m'), mm.group('y'))
        return f'Day {T(d)}' if inwin(d) else mm.group(0)
    arrow, dash, one = _safe(arrow), _safe(dash), _safe(one)
    out, last = [], 0
    for u in URLSPAN.finditer(s):           # never touch link targets
        seg = s[last:u.start()]; out.append(R_ONE.sub(one, R_DASH.sub(dash, R_ARROW.sub(arrow, seg)))); out.append(u.group(0)); last = u.end()
    seg = s[last:]; out.append(R_ONE.sub(one, R_DASH.sub(dash, R_ARROW.sub(arrow, seg))))
    return ''.join(out)

_WDD = rf'(?P<wd>{WDR}) (?P<d>\d{{1,2}})\b(?! (?:Dec|Jan|Feb|Mar|Nov))(?!:|\d| ?h\b| ?min| ?km)'
R_WD_ARROW = re.compile(rf'\b(?P<wa>{WDR}) (?P<da>\d{{1,2}}) → (?P<wb>{WDR}) (?P<db>\d{{1,2}})\b(?! (?:Dec|Jan|Feb|Mar|Nov))')
R_WD_ONE = re.compile(rf'\b{_WDD}')

def wd_pass(line, T, window):
    """'Mon 4', 'Mon 4 → Wed 6' with no month: resolve inside the guide's own window (unique weekday + day only)"""
    def find(wd, d):
        hits = [x for x in window if x.day == int(d) and WD[x.weekday()] == wd]
        return hits[0] if len(hits) == 1 else None
    def arrow(mm):
        a, b = find(mm.group('wa'), mm.group('da')), find(mm.group('wb'), mm.group('db'))
        return f'Day {T(a)} → {T(b)}' if a and b else mm.group(0)
    def one(mm):
        a = find(mm.group('wd'), mm.group('d'))
        return f'Day {T(a)}' if a else mm.group(0)
    out, last = [], 0
    for u in URLSPAN.finditer(line):
        seg = line[last:u.start()]; out.append(R_WD_ONE.sub(one, R_WD_ARROW.sub(arrow, seg))); out.append(u.group(0)); last = u.end()
    out.append(R_WD_ONE.sub(one, R_WD_ARROW.sub(arrow, line[last:])))
    return ''.join(out)

def to_relative(text, T, inwin, events, window=()):
    out = []
    for line in text.split('\n'):
        m = re.match(rf'^\| \*\*(?:(?P<lab>[^*|]+?) · )?Day (?P<n>\d+)\*\* · (?P<date>{WDR} \d{{1,2}} {MR})(?P<tags>[^|]*)\|(?P<rest>.*)$', line)
        if m:                                                  # day-table row: per-stop "Day n · date" → trip day
            d = parse_dm(*m.group('date').split()[1:])
            line = day_row(T(d), m.group('tags'), m.group('rest'), d, events)
            out.append(line); continue
        # dated markers "Day n (Ddd D Mon)" → trip day
        line = re.sub(rf'(?:(?P<lab>[A-Z][\w ]+?) · )?Day \d+ \((?P<date>{WDR} \d{{1,2}} {MR})\)',
                      lambda mm: f"Day {T(parse_dm(*mm.group('date').split()[1:]))}", line)
        if line.startswith('> **') or line.startswith('#') or not EVENT.search(line):
            line = to_rel_text(line, T, inwin)
            if window: line = wd_pass(line, T, window)
        line = re.sub(r' ?\(days \d+–\d+\)', '', line)                         # old "(days a–b)" in stop headers
        line = re.sub(r'\bDay (\d+) · Day \1\b', r'Day \1', line)               # "Day 25 · Day 25"
        line = re.sub(r'\bDay (\d+) \(Day \1\)', r'Day \1', line)               # "Day 52 (Day 52)"
        out.append(line)
    return '\n'.join(out)

WEEKDAY_SENSITIVE = re.compile(r'\b(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)(?:day)?s? only|Mon–Fri|Mon–Sat|Tue–Sun|Wed–Sun|weekdays|weekend|'
                               r'Sundays?|Saturdays?|\b(?:Mon|Tues|Wednes|Thurs|Fri)days?\b|\b(?:Wed|Sat)/(?:Wed|Sat)\b|closed (?:on )?(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)|no Sunday|no bus Sat', re.I)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--apply', action='store_true'); ap.add_argument('--to-relative', action='store_true')
    ap.add_argument('--skip', default='', help='comma-separated guide names (or itinerary, alternatives, budget-forecast) to leave untouched, e.g. ones rewritten by hand')
    a = ap.parse_args(); skip = {x.strip() for x in a.skip.split(',') if x.strip()}
    S = json.load(open(SCHED)); new_stays = compute(S); events = S.get('fixed_events', [])
    start_new = D.fromisoformat(S.get('trip_day_1', S['start']))
    end_new = new_stays[-1]['dep']
    Tn = lambda d: (d - start_new).days + 1
    print(f"Trip: Day 1 = {fmt(start_new)} {start_new.year} → home on Day {Tn(end_new)} ({fmt(end_new)}), {(end_new - new_stays[0]['arr']).days} nights")

    if a.to_relative:
        inwin = lambda d: start_new - TD(days=1) <= d <= end_new + TD(days=1)
        trip = [start_new + TD(days=i) for i in range(-1, (end_new - start_new).days + 2)]
        for p in FILES():
            gname = os.path.basename(p)[:-3]
            mine = [s for s in new_stays if s['guide'] == gname]
            if mine:   # the guide's own stays, a week either side
                lo, hi = mine[0]['arr'] - TD(days=7), mine[-1]['dep'] + TD(days=7)
                window = [d for d in trip if lo <= d <= hi]
            else:
                window = trip
            old = open(p).read(); new = to_relative(old, Tn, inwin, events, window)
            if new != old:
                n = sum(1 for x, y in zip(old.split('\n'), new.split('\n')) if x != y)
                print(f'  {os.path.relpath(p, LATAM)}: {n} lines → trip days')
                if a.apply: open(p, 'w').write(new)
        print('\nApplied.' if a.apply else '\nDry run. Add --apply to write.'); return

    L = json.load(open(LOCK)) if os.path.exists(LOCK) else {'start': S['start'], 'stays': S['stays']}
    old_S = dict(S, start=L['start'], stays=L['stays']); old_stays = compute(old_S)
    start_old = D.fromisoformat(L.get('trip_day_1', L['start']))
    f = mapper(old_stays, new_stays)
    g = day_mapper(f, start_old, Tn)                           # old trip day → new trip day
    old_by = {s['id']: s for s in old_stays}; shifts = {}
    for s in new_stays:
        o = old_by.get(s['id']); delta = (Tn(s['arr']) - ((o['arr'] - start_old).days + 1)) if o else None
        flag = '' if delta == 0 else (f'  shift {delta:+d} d' if delta is not None else '  NEW')
        ev = [e['label'] for e in events if s['arr'] <= D.fromisoformat(e['date']) < max(s['dep'], s['arr'] + TD(days=1))]
        print(f"  Day {Tn(s['arr']):>2} → {Tn(s['dep']):>2}  ({fmt(s['arr'])} → {fmt(s['dep'])})  {s['nights']} n  {s['id']:22} {s.get('kind','')}{flag}{'  ⚑ ' + ', '.join(sorted(set(ev))) if ev else ''}")
        shifts[s['guide']] = shifts.get(s['guide']) or (delta not in (0, None))
    opt = {o['guide']: o for o in S.get('optional', [])}
    # Guides whose stays are all new were written for the new trip days already; optional guides with no
    # anchor (dropped or candidate stops) are frozen at their old-plan days.
    old_guides = {s['guide'] for s in old_stays}
    fresh = {s['guide'] for s in new_stays} - old_guides
    frozen = {k for k, o in opt.items() if not o.get('anchor')}
    report = []; clash = []
    for p in FILES():
        gname = os.path.basename(p)[:-3]; ff, gg = f, g
        if gname in skip | fresh | frozen:
            continue
        if gname in old_guides:   # a stop's own guide: the day its stay ends is its leaving day
            ff = mapper(old_stays, new_stays, guide=gname); gg = day_mapper(ff, start_old, Tn)
        if gname in opt:   # optional guides move with their anchor
            anc = opt[gname]['anchor']; nw = next(s for s in new_stays if s['id'] == anc)
            # an anchor that is itself new has no old position: the guide was written for the new days
            if anc not in old_by: continue
            nd = nw['arr'] - old_by[anc]['arr']
            ff = (lambda dlt: (lambda d: d + dlt if D(2026, 12, 1) <= d <= D(2027, 3, 31) else d))(nd)
            gg = lambda t, ff=ff: Tn(ff(start_old + TD(days=t - 1)))
        old = open(p).read(); out = []; rows = []
        for line in old.split('\n'):
            m = DAYROW.match(line)
            if m:
                n = gg(int(m.group('n'))); rows.append((int(m.group('n')), n))
                line = day_row(n, m.group('tags'), m.group('rest'), start_new + TD(days=n - 1), events, wd=bool(m.group('wd')))
            else:
                line = map_days(line, gg)
            out.append(map_urls(line, ff))
        new = '\n'.join(out)
        if new != old:
            n = sum(1 for x, y in zip(old.split('\n'), new.split('\n')) if x != y)
            print(f'  {os.path.relpath(p, LATAM)}: {n} lines change')
            if a.apply: open(p, 'w').write(new)
        for n, olds in collisions(rows):
            clash.append(f"{os.path.relpath(p, LATAM)}: old Days {', '.join(map(str, olds))} are all Day {n} now")
        if shifts.get(gname) or gname in opt:
            for i, l in enumerate(new.split('\n')):
                # a weekday rule, or a fixed-calendar event written as a trip day (its day did not move with the stay)
                if WEEKDAY_SENSITIVE.search(l) or (EVENT.search(l) and DAYTOK.search(l)): report.append(f'{gname}.md:{i+1}: {l.strip()[:150]}')
    if clash:
        print('\n⚠ A stay got shorter: these day-table rows now share a day. Merge them by hand:')
        for c in clash: print('  ' + c)
    if report and any(shifts.values()):
        print('\nRe-check these (weekday-only services, closures, events) in the guides that moved:')
        for r in report[:200]: print('  ' + r)
    if a.apply:
        json.dump({'start': S['start'], 'trip_day_1': S.get('trip_day_1', S['start']), 'stays': S['stays']}, open(LOCK, 'w'), ensure_ascii=False, indent=1)
        geo = os.environ.get('GEO', '/tmp/countries.geojson')   # redraw the route + alternatives maps
        if os.path.exists(geo):
            import subprocess
            for scr, out_ in (('latam_plan_map.py', 'latam-route-draft.svg'), ('latam_alt_map.py', 'latam-alternatives-map.svg')):
                subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'route-map', scr), geo, os.path.join(LATAM, out_)], check=False)
        else:
            print('Maps not redrawn: download the countries file first (see tools/route-map/latam_plan_map.py), or set GEO=…')
        print('\nApplied; schedule.lock.json updated.')
    else:
        print('\nDry run. Add --apply to write.')

if __name__ == '__main__':
    main()
