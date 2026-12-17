// Google Maps saved-lists client: paste/evaluate inside a signed-in google.com/maps tab.
// No UI harvesting needed: session tokens come from the page (kEI + the AMAbHI… at-token in the HTML).
// Usage: const L = await (MAPS_LISTS)(); await L.getList(id, type); await L.add(id, type, place); await L.remove(id, type, place); await L.resolve(query)
async () => {
  const ei = window.kEI || (window.google && google.kEI);
  // Per-action XSRF tokens: an array of "AMAbHI…:<ms>" strings in the page HTML, in a fixed order.
  // Observed 2026-10-06: index 8 = createitem, index 6 = deleteitem (verified by probing; others → HTTP 400).
  const toks = [...document.documentElement.innerHTML.matchAll(/AMAbHI[A-Za-z0-9_-]{20,}:\d{10,}/g)].map(m => m[0]);
  if (!ei || toks.length < 9) throw new Error('missing kEI or action tokens; reload maps');
  const TOK = { createitem: toks[8], deleteitem: toks[6] };
  let n = 1;
  const tail = ep => { const t = Math.floor(performance.now()); const p = `${ei}:${n++}`; return `!3m6!1s${p}!2z${btoa(`1i:2,t:${t},e:1,p:${p}`).replace(/=+$/, '')}!4m1!2i${t}!7e81!28e2!4s${TOK[ep]}`; };
  const enc = s => encodeURIComponent(s).replace(/%20/g, '+');
  const placePb = (ep, listId, type, p) => `!1m6!1s${listId}!2e${type}!3m1!1e1!3m1!1e9!2m14!2m6!6m2!3d${p.lat}!4d${p.lng}!7m2!1y${p.y1}!2y${p.y2}!3s${String(p.name).replace(/!/g, "")}!9m5!1m1!1e1!2m2!1y${p.y1}!2y${p.y2}` + tail(ep);
  const call = async (ep, pb) => { const r = await fetch(`/maps/preview/entitylist/${ep}?authuser=0&hl=en&gl=us&pb=${encodeURIComponent(pb)}`, { credentials: 'include', headers: { 'x-same-domain': '1' } }); const t = await r.text(); return { status: r.status, ok: r.status === 200 && t.startsWith(")]}'"), text: t }; };
  const unsigned = s => (BigInt(s) < 0n ? BigInt(s) + (1n << 64n) : BigInt(s)).toString();
  return {
    ei, tokens: toks.length,
    async resolve(query, name) {
      const t = await (await fetch(`/search?tbm=map&authuser=0&hl=en&gl=us&q=${encodeURIComponent(query)}`, { credentials: 'include' })).text();
      // Prefer a full feature id: "spotlight" answers (landmark queries) list `0x0:0x<cid>` first, which saves a broken item.
      const all = [...t.matchAll(/0x([0-9a-fA-F]+):0x([0-9a-fA-F]+)/g)];
      const f = all.find(m => m[1] !== '0') || all[0];
      if (!f) return null;
      const after = t.slice(t.indexOf(f[0])); const c = after.match(/\[null,null,(-?\d+\.\d+),(-?\d+\.\d+)\]/) || t.match(/\[null,null,(-?\d+\.\d+),(-?\d+\.\d+)\]/);
      if (!c) return null;
      return { name: name || query, lat: c[1], lng: c[2], y1: BigInt('0x' + f[1]).toString(), y2: BigInt('0x' + f[2]).toString() };
    },
    async getList(listId, type) {
      const pb = `!1m4!1s${listId}!2e${type}!3m1!1e1!2e2!3e2!4i500!6m3!1s${ei}!15i${Math.floor(performance.now())}!28e2!16b1`;
      const r = await call('getlist', pb); const j = JSON.parse(r.text.slice(r.text.indexOf('\n') + 1))[0];
      return { name: j[4], items: (j[8] || []).map(e => ({ name: e[2], address: e[1]?.[4], lat: e[1]?.[5]?.[2], lng: e[1]?.[5]?.[3], y1: e[1]?.[6] && unsigned(e[1][6][0]), y2: e[1]?.[6] && unsigned(e[1][6][1]) })) };
    },
    add: (listId, type, p) => { if (!p || !p.name) throw new Error('add(): place.name is required — it becomes the saved label'); return call('createitem', placePb('createitem', listId, type, p)); },
    remove: (listId, type, p) => call('deleteitem', placePb('deleteitem', listId, type, p)),
    // If a build reshuffles tokens: probe with a no-op (remove a place that is NOT in the list) and keep the token that returns 200.
    async probeDeleteToken(listId, type, absentPlace) { for (const [i, tk] of toks.entries()) { TOK.deleteitem = tk; if ((await this.remove(listId, type, absentPlace)).status === 200) return i; } return -1; },
  };
}
