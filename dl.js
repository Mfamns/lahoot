/* لُوجُوس — «المحمّلة»: كاش منفصل عن كاش الموقع، ميتأثرش بأي تحديث للنسخة */
(function () {
  'use strict';
  var C = 'logos-dl-v1', M = 'logos-dl-meta';
  function meta() { try { return JSON.parse(localStorage.getItem(M) || '{}'); } catch (e) { return {}; } }
  function saveMeta(o) { try { localStorage.setItem(M, JSON.stringify(o)); } catch (e) {} }
  function full(u) { try { return new URL(u, location.href).href; } catch (e) { return u; } }
  function kindOf(u) { return /\.pdf($|\?)/i.test(u) ? 'pdf' : 'audio'; }
  function issueOf(u) { var m = /(?:logos|issue)-0?(\d+)\.(?:mp3|pdf)/i.exec(u); return m ? +m[1] : 0; }
  async function list() {
    var c = await caches.open(C), ks = await c.keys(), m = meta(), out = [];
    for (var i = 0; i < ks.length; i++) {
      var u = ks[i].url, r = m[u] || {};
      out.push({ url: u, issue: r.issue || issueOf(u), kind: r.kind || kindOf(u), size: r.size || 0, at: r.at || 0 });
    }
    out.sort(function (a, b) { return (a.issue - b.issue) || (a.kind === 'audio' ? -1 : 1); });
    return out;
  }
  async function has(u) { var c = await caches.open(C); return !!(await c.match(full(u), { ignoreSearch: true })); }
  async function add(u, opt) {
    var url = full(u), c = await caches.open(C);
    var res = await fetch(url, { cache: 'reload' });
    if (!res.ok) throw new Error('HTTP ' + res.status);
    var buf = await res.arrayBuffer(), size = buf.byteLength;
    var ct = res.headers.get('content-type') || (kindOf(url) === 'pdf' ? 'application/pdf' : 'audio/mpeg');
    try {
      await c.put(url, new Response(buf, { headers: { 'content-type': ct, 'content-length': String(size) } }));
    } catch (err) {
      if (err && (err.name === 'QuotaExceededError' || /quota/i.test(err.message || ''))) { var q = new Error('QUOTA'); q.quota = true; throw q; }
      throw err;
    }
    var m = meta();
    m[url] = { size: size, kind: kindOf(url), issue: (opt && opt.issue) || issueOf(url), at: Date.now() };
    saveMeta(m);
    return size;
  }
  async function remove(u) {
    var url = full(u), c = await caches.open(C);
    await c.delete(url, { ignoreSearch: true });
    var m = meta(); delete m[url]; saveMeta(m);
  }
  async function clear() { await caches.delete(C); try { localStorage.removeItem(M); } catch (e) {} }
  async function total() { var l = await list(), t = 0; for (var i = 0; i < l.length; i++) t += (l[i].size || 0); return t; }
  function fmt(b) {
    if (!b) return '—';
    var mb = b / 1048576;
    return mb < 1 ? Math.round(b / 1024) + ' كيلو' : (Math.round(mb * 10) / 10) + ' ميجا';
  }
  window.DL = { CACHE: C, list: list, has: has, add: add, remove: remove, clear: clear, total: total, fmt: fmt, kindOf: kindOf, issueOf: issueOf, full: full };
})();
