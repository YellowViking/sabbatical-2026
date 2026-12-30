#!/usr/bin/env python3
"""Readability lint for trip guides and itineraries, and a fact check for a rewrite.

  python3 tools/guide_lint.py trips/latam/itinerary.md trips/latam/guides/*.md
  python3 tools/guide_lint.py --base HEAD trips/latam/guides/pucon.md     # compare with the committed version

The style it checks is in .github/copilot-instructions.md → "Writing style: short and scannable".
Per file it prints the size (bytes, and visible characters with links and tags stripped) and warns about:
  * table cells and lines that are paragraphs (> CELL visible characters, default 320);
  * reading dates in the text ("on 19 Dec"), which belong in the one "Prices last checked" line;
  * weekday labels on plan days outside day-table rows ("Day 4 (Fri)"): the reschedule tool only maintains the rows.
With --base REF it also compares against `git show REF:<file>`, so that cutting words doesn't cut facts:
  * links dropped (booking and operator links are listed; Maps links are counted, and places whose only link went are named);
  * links, prices and clock times that are in the new text but not in the old one (a rewrite must not invent any);
  * images dropped, day-table rows lost, and headings other files link to that no longer exist.
It also reports day pages that are out of date: a guide that has a days/ folder made by tools/split_days.py must be
split again after every edit.
Exit code 1 when a file has an error (an invented link/number, a lost day row, a lost linked heading, stale day pages), else 0.
"""
import argparse, glob, os, re, subprocess, sys, unicodedata
from urllib.parse import unquote


def repo_root(path):
    """the git checkout a file is in (the tool may be run from another worktree than the file's)"""
    r = subprocess.run(['git', '-C', os.path.dirname(path), 'rev-parse', '--show-toplevel'], capture_output=True, text=True)
    return r.stdout.strip() or os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

MONTHS = 'Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec'
WD = 'Mon|Tue|Wed|Thu|Fri|Sat|Sun'
URL = re.compile(r'https?://[^\s)<>"\']+')
TAG = re.compile(r'<!--.*?-->|</?[A-Za-z][^<>]*>', re.S)   # real tags only: a bare '<' ("< 7 °C") is text
MDLINK = re.compile(r'!?\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
DAYROW = re.compile(rf'^\| \*\*Day (\d{{1,3}})\*\*')
NUM = re.compile(r'(?:US)?\$ ?\d[\d,]*(?:\.\d+)?|\b(?:CLP|Bs|S/|C\$|₡|PEN|BOB|CRC|NIO) ?\d[\d,.]*|\b\d{1,2}:\d{2}\b')
READ_DATE = re.compile(rf'\b\d{{1,2}} (?:{MONTHS})\b')
WD_LABEL = re.compile(rf'\bDays? \d+ \((?:{WD})[a-z]*\)')


def visible(s):
    """the text a reader sees: link targets, images, tags and bare URLs removed"""
    s = MDLINK.sub(lambda m: m.group(1), s)
    s = TAG.sub(' ', s)
    return URL.sub('', s)


def slug(text):
    text = MDLINK.sub(lambda m: m.group(1), text)
    text = TAG.sub('', text).replace('`', '').replace('*', '').strip().lower()
    return ''.join(ch for ch in text if ch in '-_ ' or unicodedata.category(ch)[0] in 'LN' or unicodedata.category(ch) in ('Mn', 'Mc')).replace(' ', '-')


def anchors(text):
    seen, res = {}, set()
    for line in text.splitlines():
        m = re.match(r'^(#{1,6})\s+(.*?)\s*#*\s*$', line)
        if m:
            s = slug(m.group(2)); n = seen.get(s, 0); seen[s] = n + 1; res.add(s if n == 0 else f'{s}-{n}')
    return res | set(re.findall(r'<a\s+(?:name|id)="([^"]+)"', text))


def inbound(path):
    """anchors of `path` that some markdown file in the same trip (or the file itself) links to"""
    trip = os.path.dirname(path)
    while os.path.basename(os.path.dirname(trip)) != 'trips' and trip not in ('/', ''):
        trip = os.path.dirname(trip)
    want = set()
    for f in glob.glob(os.path.join(trip, '**', '*.md'), recursive=True):
        try: txt = open(f, encoding='utf-8').read()
        except OSError: continue
        for m in re.finditer(r'\]\(([^)\s]*)#([^)\s]+)\)', txt):
            target = os.path.normpath(os.path.join(os.path.dirname(f), unquote(m.group(1)))) if m.group(1) else f
            if os.path.abspath(target) == os.path.abspath(path): want.add(unquote(m.group(2)))
    return want


def nums(text):
    return {re.sub(r'[ ,]', '', n) for n in NUM.findall(URL.sub('', text))}


def place_names(text):
    """Maps place link → the names it is shown under"""
    out = {}
    for m in MDLINK.finditer(text):
        if 'google.com/maps' in m.group(2) and '/dir/' not in m.group(2): out.setdefault(m.group(2), set()).add(m.group(1))
    for m in re.finditer(r'<a href="([^"]+)">(.*?)</a>', text):
        if 'google.com/maps' in m.group(1) and '/dir/' not in m.group(1): out.setdefault(m.group(1).replace('&amp;', '&'), set()).add(re.sub(r'<[^>]+>', '', m.group(2)))
    return out


def lint(path, base, cell_max):
    text = open(path, encoding='utf-8').read(); ROOT = repo_root(path); rel = os.path.relpath(path, ROOT); warn, err = [], []
    vis = visible(text)
    head = f'{rel}: {len(text.encode()):,} bytes, {len(vis):,} visible characters'
    long_cells = []
    for i, line in enumerate(text.splitlines(), 1):
        if line.startswith('|') or line.lstrip().startswith('<td'):
            cells = [c for c in line.strip().strip('|').split('|')] if line.startswith('|') else [line]
            for c in cells:
                for part in re.split(r'<br\s*/?>', c):          # a <br> line is a step, judged on its own
                    n = len(visible(part).strip())
                    if n > cell_max: long_cells.append((n, i))
        elif len(visible(line)) > 2 * cell_max and not line.startswith(('<sub', '!', '[!')):
            long_cells.append((len(visible(line)), i))
        if READ_DATE.search(URL.sub('', line)) and 'Prices last checked' not in line and not line.startswith('<sub'):
            warn.append(f'  date in the text, line {i}: …{READ_DATE.search(URL.sub("", line)).group(0)}…')
        if WD_LABEL.search(line) and not DAYROW.match(line):
            warn.append(f'  weekday label outside a day row, line {i}: {WD_LABEL.search(line).group(0)}')
    if long_cells:
        long_cells.sort(reverse=True)
        warn.insert(0, f'  {len(long_cells)} cells or lines over {cell_max} visible characters; longest: ' + ', '.join(f'{n} (line {i})' for n, i in long_cells[:6]))
    if base:
        try: old = subprocess.run(['git', '-C', ROOT, 'show', f'{base}:{rel}'], capture_output=True, text=True, check=True).stdout
        except subprocess.CalledProcessError: old = None
        if old is None: warn.append(f'  not in {base}: nothing to compare')
        else:
            head += f'  (was {len(old.encode()):,} bytes, {len(visible(old)):,} visible: {100 - round(100 * len(vis) / max(1, len(visible(old))))}% fewer visible characters)'
            norm = lambda u: u.replace('&amp;', '&').rstrip('.,;')
            ou, nu = {norm(u) for u in URL.findall(old)}, {norm(u) for u in URL.findall(text)}
            added = sorted(nu - ou)
            if added: err.append('  links not in the old text:\n' + '\n'.join('    ' + u for u in added[:20]))
            gone = ou - nu; maps = {u for u in gone if 'google.com/maps' in u}; photos = {u for u in gone if 'googleusercontent' in u}
            other = sorted(gone - maps - photos)
            if other: warn.append(f'  {len(other)} non-Maps links dropped:\n' + '\n'.join('    ' + u[:150] for u in other[:40]))
            if photos: warn.append(f'  {len(photos)} photos dropped')
            op = place_names(old); lost = sorted({sorted(v)[0] for u, v in op.items() if norm(u) in maps and '/dir/' not in u})
            if lost: warn.append(f'  {len(lost)} places no longer linked anywhere: ' + ' · '.join(lost[:40]))
            bare = set(re.findall(r'\d[\d,]*(?:\.\d+)?', URL.sub('', old)))          # "CLP 2,500 one way, 4,000 return" → "CLP 4,000" is not new
            new_nums = sorted(n for n in nums(text) - nums(old) if ':' in n or re.sub(r'^[^\d]+', '', n) not in {x.replace(',', '') for x in bare})
            if new_nums: err.append('  prices or times not in the old text: ' + ', '.join(new_nums[:40]))
            oi, ni = set(re.findall(r'\]\((img/[^)\s]+)\)', old)), set(re.findall(r'\]\((img/[^)\s]+)\)', text))
            if oi - ni: warn.append('  local images dropped: ' + ', '.join(sorted(oi - ni)))
            od = [m.group(1) for l in old.splitlines() if (m := DAYROW.match(l))]; nd = [m.group(1) for l in text.splitlines() if (m := DAYROW.match(l))]
            if sorted(set(od)) != sorted(set(nd)): err.append(f'  day rows changed: had Days {",".join(od)}; has Days {",".join(nd)}')
            need = inbound(path) & anchors(old); lost_a = sorted(need - anchors(text))
            if lost_a: err.append('  headings other pages link to are gone: ' + ', '.join('#' + a for a in lost_a))
    print(head)
    for w in warn: print('⚠' + w[1:])
    for e in err: print('✗' + e[1:])
    return bool(err)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('files', nargs='+'); ap.add_argument('--base', help='git ref to compare with, e.g. HEAD')
    ap.add_argument('--cell', type=int, default=320, help='visible characters a table cell (or one <br> line of it) may hold')
    a = ap.parse_args()
    bad = [f for f in a.files if lint(os.path.abspath(f), a.base, a.cell)]
    try:
        import split_days                      # tools/split_days.py: one page per day, generated from the guide
        for msg in sorted({m for m in (split_days.stale(f) for f in a.files) if m}): print(msg); bad.append(msg)
    except ImportError:
        pass
    sys.exit(1 if bad else 0)
