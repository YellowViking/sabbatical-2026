#!/usr/bin/env python3
"""Big Island 2026: keep "Who paid what" in both guides in step: add rows, then redo the total, each half and the square-up line.

  python3 tools/big-island-2026/costs.py                                              # recompute only (after editing a cell by hand)
  python3 tools/big-island-2026/costs.py '[["EN label","ZH label","Leo-ATP",26.00]]'   # new rows go above the first gas row
  python3 tools/big-island-2026/costs.py '[[...]]' '["| Day 6:", "| 第 6 天："]'         # or right after the row that starts like this

An amount cell that reads "$12.34" counts. A cell that starts with "≈ $" (Chinese guide: "约 $") is a placeholder waiting
for its exact amount: it stays out of the total, and the square-up line also says what the figure becomes with the
placeholders in. Replace such a cell with the exact "$12.34" in both guides and run this again with no arguments.
A row whose "Paid by" cell reads "Leo-ATP → YellowViking" is money one handed the other for that person's own cost
(his laundry): it is not shared, stays out of the total, and is owed back in full in the square-up figure.
It edits the guides of the checkout it is run from, and the "(now: ... owes ... $X)" phrase in HANDOFF.md.
"""
import json, os, re, sys
from decimal import Decimal as D, ROUND_HALF_UP

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'trips', 'big-island-2026')
rows = json.loads(sys.argv[1]) if len(sys.argv) > 1 else []
AFTER = json.loads(sys.argv[2]) if len(sys.argv) > 2 else [None, None]
P = ('YellowViking', 'Leo-ATP')
q = lambda x: x.quantize(D('0.01'), rounding=ROUND_HALF_UP)
fmt = lambda x: f"${q(x):,.2f}"
whole = lambda x: f"${int(x.quantize(D('1'), rounding=ROUND_HALF_UP)):,}"


def owes(diff, zh):
    """diff = what YellowViking paid above his half"""
    a, b = (P[1], P[0]) if diff > 0 else (P[0], P[1])
    return f"{a} 付给 {b}" if zh else f"{a} pays {b}"


def run(fn, gas, total, idx, zh, after):
    L = open(os.path.join(B, fn), encoding='utf-8').read().split('\n')
    t = [i for i, l in enumerate(L) if l.startswith(total)]; assert len(t) == 1, t
    if rows:
        at = [i + 1 for i, l in enumerate(L) if l.startswith(after)] if after else [i for i, l in enumerate(L) if l.startswith(gas)][:1] or t
        assert len(at) == 1, (after, at)
        for k, r in enumerate(rows): L.insert(at[0] + k, f"| {r[idx]} | {r[2]} | {fmt(D(str(r[3])))} |")
        t[0] += len(rows)
    paid, est, lent = {p: D(0) for p in P}, {p: D(0) for p in P}, D(0)   # lent: owed back in full to P[0] (negative: by him)
    i = t[0] - 1
    while not re.match(r'^\|[-| ]+\|$', L[i]):                      # walk up from the total row to the header separator
        c = [x.strip() for x in L[i].strip('|').split('|')]
        m, e = re.fullmatch(r'\$([\d,]+\.\d\d)', c[-1]), re.match(r'^(?:≈|约)\s*\$([\d,]+(?:\.\d\d)?)', c[-1])
        ln = re.fullmatch(r'(\S+) → (\S+)', c[-2])
        if ln:
            assert m and set(ln.groups()) == set(P), ('a lent row needs both names and an exact amount', L[i])
            lent += D(m.group(1).replace(',', '')) * (1 if ln.group(1) == P[0] else -1)
        elif m: paid[c[-2]] += D(m.group(1).replace(',', ''))
        elif e: est[c[-2]] += D(e.group(1).replace(',', ''))
        i -= 1
    tot = sum(paid.values()); half = tot / 2; diff = paid[P[0]] - half + lent
    etot = sum(est.values()); diff2 = paid[P[0]] + est[P[0]] - (tot + etot) / 2 + lent
    a, b, tt, h = fmt(paid[P[0]]), fmt(paid[P[1]]), fmt(tot), fmt(half)
    L[t[0]] = (f"| **合计** | {P[0]} {a} · {P[1]} {b} | **{tt}**（每人 {h}） |" if zh
               else f"| **Total** | {P[0]} {a} · {P[1]} {b} | **{tt}** ({h} each) |")
    key, stop = ('**结清：', '。') if zh else ('**To square up:', '. ')
    s = [i for i, l in enumerate(L) if l.startswith(key)]; assert len(s) == 1, s
    line = L[s[0]]; close = line.index('**', len(key)); end = line.index(stop, close) + len(stop)   # the first sentence
    same = (diff > 0) == (diff2 > 0)
    if zh:
        first = f"**结清：{owes(diff, 1)} {fmt(abs(diff))}**"
        first += (f"；把标着\"约\"的金额（共约 {whole(etot)}）算进去后，{'' if same else owes(diff2, 1) + ' '}大约是 {whole(abs(diff2))}。" if etot else '。')
    else:
        first = f"**To square up: {owes(diff, 0)} {fmt(abs(diff))}**"
        first += (f", or {'' if same else owes(diff2, 0) + ' '}≈ {whole(abs(diff2))} once the amounts marked ≈ ({whole(etot)} in all) are in. " if etot else '. ')
    L[s[0]] = first + line[end:]
    open(os.path.join(B, fn), 'w', encoding='utf-8').write('\n'.join(L))
    return paid, est, tot, half, diff, diff2, lent


r1 = run('README.md', '| Gas', '| **Total** |', 0, False, AFTER[0])
r2 = run('README.zh.md', '| 加油', '| **合计** |', 1, True, AFTER[1])
assert r1 == r2, ('the two guides disagree', r1, r2)
paid, est, tot, half, diff, diff2, lent = r1
hp = os.path.join(B, 'HANDOFF.md'); H = open(hp, encoding='utf-8').read()
a, b = (P[1], P[0]) if diff > 0 else (P[0], P[1])
open(hp, 'w', encoding='utf-8').write(re.sub(r'\(now: [A-Za-z-]+ owes [A-Za-z-]+ \$[\d,.]+\)', f"(now: {a} owes {b} {fmt(abs(diff))})", H))
print({k: str(v) for k, v in paid.items()}, 'placeholders', {k: str(v) for k, v in est.items()}, '| total', tot, 'half', q(half),
      '| lent, owed in full to', P[0], lent, '|', a, 'owes', b, q(abs(diff)), '| with placeholders ≈', whole(abs(diff2)))
