/* لُوجُوس — زرار التحديث + إعدادات العرض لصفحات القراءة (read-01 / read-02) */
(function () {
  'use strict';
  var K = 'logos-read-prefs';
  function get() { try { return JSON.parse(localStorage.getItem(K) || '{}'); } catch (e) { return {}; } }
  function set(k, v) { var p = get(); p[k] = v; try { localStorage.setItem(K, JSON.stringify(p)); } catch (e) {} apply(); }

  var CSS = ''
  + '.lg-fab{position:fixed;left:12px;bottom:calc(16px + env(safe-area-inset-bottom));z-index:90;display:flex;flex-direction:column;gap:9px}'
  + '.lg-fab button{width:46px;height:46px;border-radius:50%;border:1px solid rgba(216,166,58,.55);background:rgba(18,14,43,.92);color:#F0D79A;font-size:21px;line-height:1;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(10,8,30,.35);cursor:pointer;padding:0}'
  + '.lg-fab button:active{transform:scale(.94)}'
  + '.lg-fab button.busy{opacity:.65;pointer-events:none}'
  + '.lg-note{position:fixed;left:12px;bottom:calc(122px + env(safe-area-inset-bottom));z-index:90;background:rgba(18,14,43,.95);color:#F3E7C8;font-family:sans-serif;font-size:12.5px;padding:8px 12px;border-radius:10px;opacity:0;transform:translateY(6px);transition:.2s;pointer-events:none;max-width:70vw}'
  + '.lg-note.on{opacity:1;transform:none}'
  + '.lg-sheet{position:fixed;inset:0;z-index:120;background:rgba(8,6,20,.55);display:flex;align-items:flex-end;justify-content:center}'
  + '.lg-sheet[hidden]{display:none}'
  + '.lg-box{width:100%;max-width:520px;background:#14112B;color:#F3E7C8;border-radius:18px 18px 0 0;padding:14px 16px calc(18px + env(safe-area-inset-bottom));font-family:sans-serif;max-height:86vh;overflow:auto;box-shadow:0 -8px 30px rgba(0,0,0,.4)}'
  + '.lg-box .hd{display:flex;align-items:center;justify-content:space-between;margin-bottom:6px}'
  + '.lg-box .hd b{font-size:16px;color:#E9C877}'
  + '.lg-box .hd button{background:none;border:0;color:#F3E7C8;font-size:22px;cursor:pointer}'
  + '.lg-row{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:11px 0;border-bottom:1px solid rgba(255,255,255,.08)}'
  + '.lg-row span{font-size:13.5px;color:#D8D2F0}'
  + '.lg-seg{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}'
  + '.lg-seg button{border:1px solid rgba(216,166,58,.4);background:transparent;color:#EDE6FF;font-family:sans-serif;font-size:12.5px;padding:7px 11px;border-radius:9px;cursor:pointer}'
  + '.lg-seg button.on{background:#D8A63A;color:#14112B;font-weight:700;border-color:#D8A63A}'
  + '.lg-hint{font-size:11.5px;color:#A79FC8;margin:10px 0 0;line-height:1.7}'
  /* حجم الخط وتباعد السطور */
  + 'body.lg-on .seg p,body.lg-on .fatherbox p,body.lg-on .verse p,body.lg-on .textwrap p{font-size:calc(19px * var(--lg-fs,1)) !important;line-height:calc(2.05 * var(--lg-lh,1)) !important}'
  + 'body.lg-on .seg h2{font-size:calc(23px * var(--lg-fs,1)) !important}'
  + 'body.lg-on .hero h1{font-size:calc(34px * var(--lg-fs,1)) !important}'
  + 'body.lg-on .w{font-size:inherit}'
  /* الثيمات */
  + 'body.lg-dark{--cream:#0E0C1C;--ink:#ECE8FF;--muted:#A9A2CC;--line:#2A2547;--deep:#C9BCFF;--violet:#7A63F0}'
  + 'body.lg-dark .fatherbox{background:#181430 !important;border-color:#D8A63A}'
  + 'body.lg-dark .fatherbox .src{color:#C9B37A}'
  + 'body.lg-dark .card,body.lg-dark .textwrap{background:transparent}'
  + 'body.lg-dark .seg.on{background:rgba(216,166,58,.10)}'
  + 'body.lg-dark .seg .w.cur{background:#6C5CE7 !important;box-shadow:0 0 0 2px #6C5CE7 !important;color:#fff}'
  + 'body.lg-church{--cream:#2A0711;--ink:#F6E7CE;--muted:#C6A98F;--line:#4A2230;--deep:#E9C877;--violet:#8E1E33}'
  + 'body.lg-church .fatherbox{background:#3A0D1A !important;border-color:#D8A63A}'
  + 'body.lg-church .fatherbox .src{color:#E0C48A}'
  + 'body.lg-church .card,body.lg-church .textwrap{background:transparent}'
  + 'body.lg-church .seg.on{background:rgba(216,166,58,.10)}'
  + 'body.lg-church .seg .w.cur{background:#D8A63A !important;box-shadow:0 0 0 2px #D8A63A !important;color:#2A0711}'
  + 'body.lg-church .hero .kick{background:#4A1424;color:#F0D79A}'
  + 'body.lg-sepia{--cream:#F4EADA;--ink:#2A2118;--muted:#6B5B45;--line:#DCCBAE;--deep:#5A3A16}'
  + 'body.lg-sepia .fatherbox{background:#FBF1DE !important}'
  + '.lg-nav{display:flex;gap:8px;align-items:center;padding:8px 12px;background:rgba(18,14,43,.96);border-bottom:1px solid rgba(216,166,58,.28);}'
  + '.lg-nav select{flex:1;min-width:0;background:#1B1740;color:#F0E6FF;border:1px solid rgba(216,166,58,.4);border-radius:9px;padding:8px 10px;font-family:sans-serif;font-size:12.5px;max-width:49%}'
  + '.lg-nav .lg-lbl{font-family:sans-serif;font-size:11px;color:#B9AEDC;flex:0 0 auto}'
  + '@media (prefers-reduced-motion:reduce){.lg-note{transition:none}}';

  function inject() {
    var st = document.createElement('style');
    st.id = 'lgUiCss'; st.textContent = CSS;
    document.head.appendChild(st);
  }

  var THEMES = [['light', 'فاتح'], ['sepia', 'ورقي'], ['dark', 'ليلي'], ['church', 'كنسي']];
  var SIZES = [['0.9', 'صغير'], ['1', 'عادي'], ['1.15', 'كبير'], ['1.3', 'كبير جدًا']];
  var LHS = [['0.85', 'مضغوط'], ['1', 'عادي'], ['1.2', 'واسع']];

  function apply() {
    var p = get(), b = document.body;
    b.classList.add('lg-on');
    b.classList.remove('lg-dark', 'lg-church', 'lg-sepia');
    if (p.theme === 'dark') b.classList.add('lg-dark');
    else if (p.theme === 'church') b.classList.add('lg-church');
    else if (p.theme === 'sepia') b.classList.add('lg-sepia');
    b.style.setProperty('--lg-fs', p.fs || '1');
    b.style.setProperty('--lg-lh', p.lh || '1');
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', p.theme === 'church' ? '#2A0711' : (p.theme === 'dark' ? '#0E0C1C' : (p.theme === 'sepia' ? '#F4EADA' : '#120E2B')));
  }

  function seg(key, opts, cur) {
    return '<div class="lg-seg">' + opts.map(function (o) {
      return '<button type="button" data-k="' + key + '" data-v="' + o[0] + '" class="' + (String(cur || '') === o[0] ? 'on' : '') + '">' + o[1] + '</button>';
    }).join('') + '</div>';
  }

  function sheet() {
    var p = get();
    var wrap = document.createElement('div');
    wrap.className = 'lg-sheet'; wrap.hidden = true; wrap.id = 'lgSheet';
    wrap.innerHTML = '<div class="lg-box"><div class="hd"><b>إعدادات العرض</b><button type="button" id="lgX" aria-label="قفل">✕</button></div>'
      + '<div class="lg-row"><span>الثيم</span>' + seg('theme', THEMES, p.theme || 'light') + '</div>'
      + '<div class="lg-row"><span>حجم الخط</span>' + seg('fs', SIZES, p.fs || '1') + '</div>'
      + '<div class="lg-row"><span>تباعد السطور</span>' + seg('lh', LHS, p.lh || '1') + '</div>'
      + '<p class="lg-hint">الإعدادات بتتسجل على الجهاز وبتفضل زي ما هي مع كل عدد.</p></div>';
    document.body.appendChild(wrap);
    wrap.addEventListener('click', function (e) { if (e.target === wrap) wrap.hidden = true; });
    wrap.querySelector('#lgX').addEventListener('click', function () { wrap.hidden = true; });
    wrap.querySelectorAll('[data-k]').forEach(function (b) {
      b.addEventListener('click', function () {
        set(b.getAttribute('data-k'), b.getAttribute('data-v'));
        var k = b.getAttribute('data-k'), v = b.getAttribute('data-v');
        wrap.querySelectorAll('[data-k="' + k + '"]').forEach(function (x) { x.classList.toggle('on', x === b); });
      });
    });
    return wrap;
  }

  function refresh(fab, note) {
    var au = document.getElementById('au');
    try {
      sessionStorage.setItem('lgRefresh', JSON.stringify({
        y: window.scrollY, t: au ? au.currentTime : 0, playing: au ? !au.paused : false, at: Date.now()
      }));
    } catch (e) {}
    fab.classList.add('busy');
    note.textContent = 'بيتحدث…'; note.classList.add('on');
    var u = location.pathname + '?r=' + Date.now();
    setTimeout(function () { location.replace(u); }, 180);
  }

  function restore() {
    var raw = null;
    try { raw = sessionStorage.getItem('lgRefresh'); sessionStorage.removeItem('lgRefresh'); } catch (e) {}
    if (!raw) return;
    var s = null;
    try { s = JSON.parse(raw); } catch (e) { return; }
    if (!s || !s.at || Date.now() - s.at > 120000) return;
    var au = document.getElementById('au');
    if (au && s.t > 1) {
      var setT = function () { try { au.currentTime = s.t; } catch (e) {} };
      if (au.readyState >= 1) setT(); else au.addEventListener('loadedmetadata', setT, { once: true });
    }
    if (s.y) setTimeout(function () { window.scrollTo(0, s.y); }, 60);
    var note = document.getElementById('lgNote');
    if (note) { note.textContent = 'اتحدّث'; note.classList.add('on'); setTimeout(function () { note.classList.remove('on'); }, 1800); }
  }


  /* قايمة العناوين + قايمة الأعداد */
  function norm(s) { return String(s || '').replace(/\s+/g, ' ').trim(); }
  /* سينك الصفحة نفسها بيجي بمسار غلط من المولّد (issue-%02d-sync.json) — بنجيبه إحنا */
  function loadSync() {
    var au = document.getElementById('au');
    var src = au ? (au.getAttribute('src') || '') : '';
    var m = /logos-(\d+)/.exec(src);
    if (!m) return;
    var n = m[1]; if (n.length < 2) n = '0' + n;
    fetch('issues/issue-' + n + '-sync.json?cb=' + Date.now(), { cache: 'no-store' })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) {
        if (!d || !d.segments || !d.segments.length) return;
        try { SEG = d.segments; } catch (e) { try { window.SEG = d.segments; } catch (e2) {} }
        var seek = document.getElementById('seek');
        if (seek && d.duration) seek.max = d.duration;
        document.querySelectorAll('.tocbox a').forEach(function (a) {
          if (a.getAttribute('data-lgwired')) return;
          a.setAttribute('data-lgwired', '1');
          a.addEventListener('click', function (e) {
            e.preventDefault();
            var i = +(a.getAttribute('href') || '').replace(/^#s/, '');
            seekSection(i);
          });
        });
      })
      .catch(function () {});
  }
  function seekSection(idx) {
    var segs = document.querySelectorAll('section.seg');
    var sec = segs[idx]; if (!sec) return;
    var t = 0;
    try {
      if (typeof SEG !== 'undefined' && SEG && SEG[idx]) {
        var g = SEG[idx];
        if (g.words && g.words.length) t = +g.words[0].s || 0;
        else if (g.start != null) t = +g.start || 0;
      }
    } catch (e) {}
    var au = document.getElementById('au');
    if (au && t > 0) { try { au.currentTime = t + 0.05; } catch (e) {} if (au.paused) { var pb = document.getElementById('pb'); if (pb) pb.click(); } }
    sec.scrollIntoView({ block: 'start', behavior: 'smooth' });
    var nh = document.getElementById('nh');
    if (nh) { var h2 = sec.querySelector('h2'); if (h2) nh.textContent = h2.textContent; }
  }
  function goIssue(url) { if (!url) return; location.href = url; }
  function navBar() {
    var head = document.querySelector('header.top');
    if (!head) return;
    var bar = document.createElement('div');
    bar.className = 'lg-nav';
    bar.innerHTML = '<span class="lg-lbl">العنوان</span><select id="lgToc" aria-label="عناوين العدد"></select>'
      + '<span class="lg-lbl">العدد</span><select id="lgIss" aria-label="تبديل العدد"></select>';
    head.insertAdjacentElement('afterend', bar);
    var toc = bar.querySelector('#lgToc'), iss = bar.querySelector('#lgIss');
    var segs = document.querySelectorAll('section.seg');
    toc.innerHTML = '<option value="">— كل العناوين —</option>' + [].map.call(segs, function (sec, i) {
      var h = sec.querySelector('h2');
      return '<option value="' + i + '">' + (h ? norm(h.textContent) : 'قسم ' + (i + 1)) + '</option>';
    }).join('');
    toc.addEventListener('change', function () { if (toc.value !== '') seekSection(+toc.value); });
    var here = (location.pathname.split('/').pop() || '').toLowerCase();
    fetch('issues/index.json?cb=' + Date.now(), { cache: 'no-store' })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) {
        if (!j || !j.issues || !j.issues.length) { iss.innerHTML = '<option value="">—</option>'; return; }
        iss.innerHTML = j.issues.map(function (it) {
          var n = it.issue || it.n || 0;
          var url = it.text_url || it.read_url || '';
          var lbl = (it.number_ar || (n ? 'العدد ' + n : '')) + (it.title ? ' — ' + it.title : '');
          var sel = url && here && url.toLowerCase().indexOf(here) >= 0 ? ' selected' : '';
          return '<option value="' + url + '"' + sel + '>' + lbl + '</option>';
        }).join('');
        iss.addEventListener('change', function () { goIssue(iss.value); });
      })
      .catch(function () { iss.innerHTML = '<option value="">—</option>'; });
  }

  function boot() {
    inject();
    navBar();
    loadSync();
    apply();
    var fab = document.createElement('div');
    fab.className = 'lg-fab';
    fab.innerHTML = '<button type="button" id="lgSet" aria-label="إعدادات العرض" title="إعدادات العرض">⚙</button>'
      + '<button type="button" id="lgRef" aria-label="تحديث" title="تحديث">↻</button>';
    document.body.appendChild(fab);
    var note = document.createElement('div');
    note.className = 'lg-note'; note.id = 'lgNote';
    document.body.appendChild(note);
    var sh = sheet();
    fab.querySelector('#lgSet').addEventListener('click', function () { sh.hidden = false; });
    fab.querySelector('#lgRef').addEventListener('click', function () { refresh(fab.querySelector('#lgRef'), note); });
    restore();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
