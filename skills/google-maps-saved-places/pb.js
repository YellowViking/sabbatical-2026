// pb.js — encode/decode Google's "protobuf-in-URL" format used by Maps (`pb=` params, `data=` URL segments).
// Works in Node (require/import) and in the browser (paste; exposes globalThis.PB).
//
// Wire format: a flat list of tokens "!<field><type><value>".
//   m = message: value = number of FOLLOWING tokens (all descendants, flattened) that belong to it
//   s = string (Google escapes "*" → "*2A", "!" → "*21"; on the wire it is also URL-encoded inside a query param)
//   z = base64 string · b = bool (0/1) · e = enum · i/j/u/v/x/y/g/h = integer kinds (64-bit kept as strings)
//   d/f = double/float (kept as strings to round-trip exactly)
// Unknown type letters are preserved verbatim.
//
// API:
//   PB.decode(str)            → [{f, t, v} | {f, t:'m', c:[...]}]   (str may start with "!" or not; URL-decoded or not)
//   PB.encode(nodes)          → "!1m6!1s…" (recomputes every m-count)
//   PB.get(nodes, path)       → node at path, e.g. [2, 2, 6] = field 2 → field 2 → field 6 (first match at each level)
//   PB.set(nodes, path, v)    → sets a leaf value (path must exist)
//   PB.toJSON(nodes)          → readable nested object {"1s": "...", "3m": {...}} (repeated fields → arrays)
//   PB.unescape(s)/escape(s)  → string-value escaping
(function (root) {
  const unescape = s => s.replace(/\*21/g, '!').replace(/\*2A/gi, '*');
  const escape = s => String(s).replace(/\*/g, '*2A').replace(/!/g, '*21');

  function tokenize(str) {
    let s = String(str);
    if (/%21/i.test(s) && !s.includes('!')) s = decodeURIComponent(s);
    return s.split('!').filter(Boolean).map(tok => {
      const m = tok.match(/^(\d+)([a-zA-Z])(.*)$/s);
      if (!m) throw new Error('bad token: ' + tok);
      return { f: +m[1], t: m[2], raw: m[3] };
    });
  }

  function decode(str) {
    const toks = tokenize(str);
    let i = 0;
    const read = count => {
      const out = [];
      const end = count === Infinity ? toks.length : i + count;
      while (i < end && i < toks.length) {
        const tk = toks[i++];
        if (tk.t === 'm') { const n = +tk.raw; out.push({ f: tk.f, t: 'm', c: read(n) }); }
        else out.push({ f: tk.f, t: tk.t, v: tk.t === 's' ? unescape(tk.raw) : tk.raw });
      }
      return out;
    };
    return read(Infinity);
  }

  const size = nodes => nodes.reduce((n, x) => n + 1 + (x.t === 'm' ? size(x.c) : 0), 0);

  function encode(nodes) {
    return nodes.map(x => x.t === 'm'
      ? `!${x.f}m${size(x.c)}${encode(x.c)}`
      : `!${x.f}${x.t}${x.t === 's' ? escape(x.v) : x.v}`).join('');
  }

  function get(nodes, path) {
    let cur = { c: nodes };
    for (const f of path) { cur = (cur.c || []).find(x => x.f === f); if (!cur) return undefined; }
    return cur;
  }
  function set(nodes, path, v) { const n = get(nodes, path); if (!n || n.t === 'm') throw new Error('no leaf at ' + path); n.v = String(v); return nodes; }

  function toJSON(nodes) {
    const o = {};
    for (const x of nodes) {
      const k = x.f + x.t, v = x.t === 'm' ? toJSON(x.c) : x.v;
      if (k in o) o[k] = [].concat(o[k], [v]); else o[k] = v;
    }
    return o;
  }

  const PB = { decode, encode, get, set, toJSON, escape, unescape, tokenize };
  if (typeof module !== 'undefined' && module.exports) module.exports = PB;
  root.PB = PB;
})(typeof globalThis !== 'undefined' ? globalThis : this);
