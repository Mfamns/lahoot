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
  + '.lg-sheet{position:fixed;inset:0;z-index:120;background:transparent;display:flex;align-items:flex-end;justify-content:center}'
  + '.lg-sheet[hidden]{display:none}'
  + '.lg-box{width:100%;max-width:520px;background:#14112B;color:#F3E7C8;border-radius:18px 18px 0 0;padding:14px 16px calc(18px + env(safe-area-inset-bottom));font-family:sans-serif;box-sizing:border-box;max-height:25vh;overflow:auto;box-shadow:0 -8px 30px rgba(0,0,0,.4)}'
  + '.lg-box .hd{display:flex;align-items:center;justify-content:space-between;margin-bottom:6px}'
  + '.lg-box .hd b{font-size:16px;color:#E9C877}'
  + '.lg-box .hd button{background:none;border:0;color:#F3E7C8;font-size:22px;cursor:pointer}'
  + '.lg-row{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:3px 0;border-bottom:1px solid rgba(255,255,255,.08)}'
  + '.lg-row span{font-size:13.5px;color:#D8D2F0}'
  + '.lg-seg{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}'
  + '.lg-seg button{border:1px solid rgba(216,166,58,.4);background:transparent;color:#EDE6FF;font-family:sans-serif;font-size:12.5px;padding:7px 11px;border-radius:9px;cursor:pointer}'
  + '.lg-seg button.on{background:#D8A63A;color:#14112B;font-weight:700;border-color:#D8A63A}'
  + '.lg-hint{font-size:11.5px;color:#A79FC8;margin:10px 0 0;line-height:1.7}'
  + '.appxlink{display:flex;align-items:center;justify-content:space-between;gap:10px;max-width:760px;margin:14px auto 0;padding:11px 16px;border-radius:14px;background:rgba(75,63,207,.08);border:1px solid rgba(75,63,207,.28);color:#3B2FA8;text-decoration:none;font-family:sans-serif;font-size:14px;font-weight:700}'
  + '.appxlink span{font-weight:400;font-size:12.5px;color:#6E6890}'
  + 'body.lg-dark .appxlink,body.lg-church .appxlink{background:rgba(216,166,58,.10);border-color:rgba(216,166,58,.35);color:#E9C877}'
  + 'body.lg-dark .appxlink span,body.lg-church .appxlink span{color:#C9BCFF}'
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
  + '.lg-find{position:fixed;left:0;right:0;top:0;z-index:95;display:flex;gap:6px;align-items:center;padding:8px 10px;background:rgba(18,14,43,.97);border-bottom:1px solid rgba(216,166,58,.4)}'
  + '.lg-find[hidden]{display:none}'
  + '.lg-find input{flex:1;min-width:0;background:#1B1740;color:#F0E6FF;border:1px solid rgba(216,166,58,.45);border-radius:9px;padding:8px 10px;font-family:sans-serif;font-size:13px}'
  + '.lg-find b{font-family:sans-serif;font-size:11.5px;color:#E9C877;min-width:52px;text-align:center}'
  + '.lg-find button{border:1px solid rgba(216,166,58,.45);background:transparent;color:#F0E6FF;border-radius:8px;width:32px;height:32px;font-size:15px;cursor:pointer;flex:0 0 auto}'
  + '.w.lgf{background:rgba(216,166,58,.35);border-radius:4px}'
  + '.w.lgfc{background:#D8A63A;color:#14112C;border-radius:4px}'
  + '.lg-fab .lg-more{display:none;flex-direction:column;gap:9px}'
  + '.lg-fab.open .lg-more{display:flex}'
  + '.lg-fab.open #lgSet{background:#D8A63A;color:#14112B;border-color:#D8A63A}'
  + '@media (max-width:900px){main.wrap{padding-inline-end:58px}}'
  + '.lg-fab button.on{background:#D8A63A;color:#14112C;font-weight:700}'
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

  function _scrollMode(on,y){
    var b=document.body;
    if(on){document.documentElement.style.overflow='hidden';b.style.height='calc(100vh - var(--sheet-h,0px))';b.style.overflowY='auto';void b.offsetHeight;b.scrollTop=y||0;if(y&&Math.abs(b.scrollTop-y)>2)setTimeout(function(){b.scrollTop=y;},0);}
    else{var top=b.scrollTop;b.style.height='';b.style.overflowY='';document.documentElement.style.overflow='';window.scrollTo(0,top||y||0);}
  }
  function openSheet(w){
    if(w.parentNode!==document.documentElement)document.documentElement.appendChild(w);
    var y=window.scrollY||document.documentElement.scrollTop||0;
    w.hidden=false;document.body.classList.add('sheet-open');
    var b=w.querySelector('.lg-box');
    document.documentElement.style.setProperty('--sheet-h',(b?b.offsetHeight:0)+'px');
    _scrollMode(true,y);
  }
  function closeSheet(w){w.hidden=true;document.body.classList.remove('sheet-open');_scrollMode(false,0);document.documentElement.style.setProperty('--sheet-h','0px');}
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
    wrap.addEventListener('click', function (e) { if (e.target === wrap) closeSheet(wrap); });
    wrap.querySelector('#lgX').addEventListener('click', function () { closeSheet(wrap); });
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
  /* الصفحة بقت بتجيب سينك العدد بنفسها (اتصلح في المولّد) — هنا بس بنستنى لحد ما يوصل */
  function loadSync() {
    var tries = 0;
    function ready() {
      var ok = false;
      try { ok = (typeof SEG !== 'undefined' && SEG && SEG.length > 0); } catch (e) {}
      var dlb = document.getElementById('lgDl');
      if (ok) {
        var au = document.getElementById('au');
        var m = au ? /logos-(\d+)/.exec(String(au.getAttribute('src') || '')) : null;
        if (dlb && m) dlb.setAttribute('data-issue', String(+m[1]));
        return;
      }
      if (tries++ > 24) return;
      setTimeout(ready, 160);
    }
    ready();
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
    (function () {
      var dlb = document.getElementById('lgDl');
      if (!dlb) return;
      dlb.addEventListener('click', function () {
        var au = document.getElementById('au');
        var src = au ? String(au.getAttribute('src') || '') : '';
        var m = /logos-(\d+)/.exec(src);
        fetch('issues/index.json?cb=' + Date.now(), { cache: 'no-store' })
          .then(function (r) { return r.ok ? r.json() : null; })
          .then(function (j) {
            var list = (j && j.issues) || [], hit = null;
            list.forEach(function (it) { if (m && String(it.issue) === String(+m[1])) hit = it; });
            var url = (hit && hit.pdf_url) || '';
            if (!url) { flash(document.getElementById('lgNote'), 'مفيش PDF'); return; }
            var a = document.createElement('a');
            a.href = url; a.download = url.split('/').pop();
            document.body.appendChild(a); a.click(); a.remove();
            flash(document.getElementById('lgNote'), 'بينزل…');
          })
          .catch(function () { flash(document.getElementById('lgNote'), 'مش قادر أنزّل'); });
      });
    })();
    apply();
    var fab = document.createElement('div');
    fab.className = 'lg-fab';
    fab.innerHTML = '<div class="lg-more" id="lgMore">'
      + '<button type="button" id="lgFind" aria-label="دوّر في العدد" title="دوّر">🔍</button>'
      + '<button type="button" id="lgSpd" aria-label="سرعة الصوت" title="سرعة الصوت">١×</button>'
      + '<button type="button" id="lgFull" aria-label="ملء الشاشة" title="ملء الشاشة">⛶</button>'
      + '<button type="button" id="lgDl" aria-label="تنزيل العدد" title="تنزيل PDF">⤓</button>'
      + '<button type="button" id="lgOff" aria-label="حمّل للاستخدام من غير نت" title="حمّل للاستخدام من غير نت">⬇</button>'
      + '<button type="button" id="lgShare" aria-label="مشاركة" title="مشاركة">↗</button>'
      + '<button type="button" id="lgRef" aria-label="تحديث" title="تحديث">↻</button>'
      + '</div>'
      + '<button type="button" id="lgSet" aria-label="زرار الإعدادات — يظهر باقي الأزرار" title="الإعدادات" aria-expanded="false">⚙</button>';
    document.body.appendChild(fab);
    var note = document.createElement('div');
    note.className = 'lg-note'; note.id = 'lgNote';
    document.body.appendChild(note);
    var lgSheetEl = sheet();
    var gearBtn = fab.querySelector('#lgSet');
    function setFabOpen(on) {
      on = !!on;
      fab.classList.toggle('open', on);
      document.documentElement.classList.toggle('lg-fabopen', on);
      gearBtn.setAttribute('aria-expanded', String(on));
    }
    function saveFabOpen(on) {
      var p = get(); p.fab = on ? 1 : 0;
      try { localStorage.setItem(K, JSON.stringify(p)); } catch (e) {}
    }
    gearBtn.addEventListener('click', function () {
      var on = !fab.classList.contains('open');
      setFabOpen(on); saveFabOpen(on);
    });
    fab.querySelector('#lgRef').addEventListener('click', function () { refresh(fab.querySelector('#lgRef'), note); });
    /* سطر «الملحق» فوق: زرار بينقّل لأول قسم ملحق — عشان ميتوهش تحت المصادر */
    (function () {
      try {
        function head(sec) {
          var h = sec.querySelector('h2');
          if (!h) return '';
          var c = h.cloneNode(true);
          var d = c.querySelector('.segdl');
          if (d) d.parentNode.removeChild(d);
          return (c.textContent || '').trim();
        }
        var secs = document.querySelectorAll('.seg'), target = null, at = -1;
        for (var i = 0; i < secs.length; i++) {
          if (/مَلْحَق|ملحق/.test(head(secs[i]))) { target = secs[i]; at = i; break; }
        }
        if (!target) return;
        var count = secs.length - at;
        var hero = document.querySelector('.hero');
        if (!hero || document.querySelector('.appxlink')) return;
        var a = document.createElement('a');
        a.className = 'appxlink';
        a.href = '#' + target.id;
        a.innerHTML = 'الملحق: اللَّاهُوتُ المُقَارَن <span>· ' + count + ' أقسام ↓</span>';
        a.addEventListener('click', function (ev) {
          ev.preventDefault();
          target.scrollIntoView({ behavior: 'smooth', block: 'start' });
          try { history.replaceState(null, '', '#' + target.id); } catch (e) {}
        });
        hero.parentNode.insertBefore(a, hero.nextSibling);
      } catch (e) {}
    })();

    /* عدد الصفحات والمدة في سطر العدد: من issues/index.json مش مكتوبين بإيد */
    (function () {
      var deck = document.querySelector('.hero .deck');
      var n = document.body.getAttribute('data-issue');
      if (!deck || !n) return;
      fetch('issues/index.json?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (d) {
        var it = (d.issues || []).filter(function (x) { return String(x.issue) === String(n); })[0];
        if (!it) return;
        var s2 = it.duration_seconds || 0, mm = Math.floor(s2 / 60), ss = Math.round(s2 % 60);
        var ar = function (v) { return String(v).replace(/[0-9]/g, function (c) { return '٠١٢٣٤٥٦٧٨٩'[c]; }); };
        var dur = s2 ? (' · ' + ar(mm) + ':' + (ss < 10 ? '٠' : '') + ar(ss) + ' دقيقة') : '';
        deck.textContent = (it.date || '') + ' · ' + ar(it.pages) + ' صفحة' + dur;
      }).catch(function () {});
    })();

    /* المحمّلة: تنزيل العدد (صوت + PDF) في كاش منفصل يفضل من غير نت */
    (function () {
      if (!window.DL) return;
      var au = document.getElementById('au');
      var issue = parseInt(document.body.getAttribute('data-issue'), 10) || 0;
      var mp3 = au ? (au.getAttribute('src') || '').split('?')[0] : '';
      var pdf = issue ? ('assets/issues/logos-0' + issue + '.pdf') : '';
      var btn = fab.querySelector('#lgOff');
      function say(t) { note.textContent = t; note.classList.add('on'); clearTimeout(say.t); say.t = setTimeout(function () { note.classList.remove('on'); }, 2600); }
      function mark(on) { if (btn) { btn.classList.toggle('on', on); btn.title = on ? 'محمّل — يفتح من غير نت' : 'حمّل للاستخدام من غير نت'; } }
      async function hasAll() { var a = mp3 ? await DL.has(mp3) : true; var b = pdf ? await DL.has(pdf) : true; return a && b; }
      async function refreshMark() { try { mark(await hasAll()); } catch (e) {} }
      if (btn) btn.addEventListener('click', async function () {
        btn.classList.add('busy');
        try {
          if (await hasAll()) { say('محمّل عندك — يفتح من غير نت. امسحه من صفحة المحمّلة.'); }
          else {
            say('بيتحمّل… استنى شوية');
            if (mp3 && !(await DL.has(mp3))) await DL.add(mp3, { issue: issue });
            if (pdf && !(await DL.has(pdf))) await DL.add(pdf, { issue: issue });
            say('خلص — العدد بقى محمّل');
          }
        } catch (err) {
          if (err && err.quota) say('المساحة على الجهاز خلصت — امسح حاجة من المحمّلة.'); else say('التحميل ماقدرش يكمل — جرّب تاني.');
        }
        btn.classList.remove('busy');
        refreshMark();
      });
      /* تلقائي: أول ما الصوت يتشغّل */
      if (au) {
        var once = 0;
        au.addEventListener('play', function () {
          if (once) return; once = 1;
          if (!mp3) return;
          DL.has(mp3).then(function (h) {
            if (h) return;
            return DL.add(mp3, { issue: issue }).then(refreshMark).catch(function () {});
          });
        });
      }
      refreshMark();
    })();
    /* سرعة الصوت */
    var spd = fab.querySelector('#lgSpd');
    spd.addEventListener('click', function () {
      var au = document.getElementById('au'); if (!au) return;
      var rates = [1, 1.25, 1.5], i = rates.indexOf(au.playbackRate), r = rates[(i + 1) % rates.length];
      au.playbackRate = r;
      spd.textContent = (r === 1 ? '١' : r === 1.25 ? '١٫٢٥' : '١٫٥') + '×';
      spd.classList.toggle('on', r !== 1);
    });
    /* ملء الشاشة */
    var full = fab.querySelector('#lgFull');
    full.addEventListener('click', function () {
      if (document.fullscreenElement) { (document.exitFullscreen || function () {}).call(document); full.classList.remove('on'); }
      else { var rq = document.documentElement.requestFullscreen || document.documentElement.webkitRequestFullscreen; if (rq) { rq.call(document.documentElement); full.classList.add('on'); } }
    });
    /* مشاركة */
    var sh = fab.querySelector('#lgShare');
    sh.addEventListener('click', function () {
      var u = location.origin + location.pathname, t = document.title;
      if (navigator.share) navigator.share({ title: t, url: u }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(u).then(function () { flash(note, 'اتنسخ اللينك'); });
    });
    /* تنزيل PDF + بحث */
    var dl = fab.querySelector('#lgDl');
    var findBtn = fab.querySelector('#lgFind'), findBar = null, hits = [], hitAt = -1;
    function flash(n, t) { if (!n) return; n.textContent = t; n.classList.add('on'); setTimeout(function () { n.classList.remove('on'); }, 1800); }
    function normT(s) {
      return String(s || '').replace(/[\u064B-\u0652\u0670\u0640]/g, '')
        .replace(/[\u0623\u0625\u0622\u0671]/g, '\u0627').replace(/\u0649/g, '\u064A')
        .replace(/\u0629/g, '\u0647').replace(/\s+/g, ' ').trim();
    }
    function clearHits() {
      document.querySelectorAll('.w.lgf,.w.lgfc').forEach(function (w) { w.classList.remove('lgf'); w.classList.remove('lgfc'); });
      hits = []; hitAt = -1;
    }
    function runFind(q) {
      clearHits();
      var nq = normT(q); if (nq.length < 2) return;
      var ws = [].slice.call(document.querySelectorAll('.w'));
      var full = '', map = [];
      ws.forEach(function (w, i) {
        var t = normT(w.textContent); if (!t) return;
        if (full) { full += ' '; map.push(i); }
        for (var k = 0; k < t.length; k++) { full += t.charAt(k); map.push(i); }
      });
      var at = full.indexOf(nq), g = 0;
      while (at >= 0 && g < 300) {
        var a = map[at], b = map[Math.min(at + nq.length - 1, map.length - 1)];
        if (a != null && b != null) hits.push([a, b]);
        at = full.indexOf(nq, at + Math.max(1, nq.length)); g++;
      }
      hits.forEach(function (h) { for (var i = h[0]; i <= h[1]; i++) if (ws[i]) ws[i].classList.add('lgf'); });
      var lbl = findBar && findBar.querySelector('b');
      if (!hits.length) { if (lbl) lbl.textContent = 'مفيش'; return; }
      goHit(0);
    }
    function goHit(i) {
      if (!hits.length) return;
      hitAt = ((i % hits.length) + hits.length) % hits.length;
      var ws = [].slice.call(document.querySelectorAll('.w'));
      document.querySelectorAll('.w.lgfc').forEach(function (w) { w.classList.remove('lgfc'); });
      var h = hits[hitAt];
      for (var k = h[0]; k <= h[1]; k++) if (ws[k]) ws[k].classList.add('lgfc');
      if (ws[h[0]]) ws[h[0]].scrollIntoView({ block: 'center', behavior: 'smooth' });
      var lbl = findBar && findBar.querySelector('b');
      if (lbl) lbl.textContent = (hitAt + 1) + ' من ' + hits.length;
    }
    findBtn.addEventListener('click', function () {
      if (!findBar) {
        findBar = document.createElement('div');
        findBar.className = 'lg-find';
        findBar.innerHTML = '<input id="lgFindQ" type="search" placeholder="دوّر في العدد" aria-label="بحث"><b></b>'
          + '<button type="button" id="lgFindPrev" aria-label="اللي فات">›</button>'
          + '<button type="button" id="lgFindNext" aria-label="اللي بعده">‹</button>'
          + '<button type="button" id="lgFindX" aria-label="قفل">✕</button>';
        document.body.appendChild(findBar);
        var q = findBar.querySelector('#lgFindQ'), t = null;
        q.addEventListener('input', function () { clearTimeout(t); t = setTimeout(function () { runFind(q.value); }, 200); });
        q.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); if (hits.length) goHit(hitAt + (e.shiftKey ? -1 : 1)); else runFind(q.value); } });
        findBar.querySelector('#lgFindNext').addEventListener('click', function () { if (!hits.length) runFind(q.value); else goHit(hitAt + 1); });
        findBar.querySelector('#lgFindPrev').addEventListener('click', function () { if (!hits.length) runFind(q.value); else goHit(hitAt - 1); });
        findBar.querySelector('#lgFindX').addEventListener('click', function () { findBar.hidden = true; clearHits(); });
      }
      findBar.hidden = !findBar.hidden;
      if (!findBar.hidden) setTimeout(function () { try { findBar.querySelector('#lgFindQ').focus(); } catch (e) {} }, 60);
    });
    restore();
    setFabOpen(get().fab === 1);
    /* ما نخليش سطر يتقطع نصه على حد لوحة الإعدادات: لو فيه سطر واقع على الحد، نزحزح السكرول لحد ما يبان كامل فوقها */
    function snapLine() {
      try {
        var sh = parseInt(document.documentElement.style.getPropertyValue('--sheet-h'), 10) || 0;
        if (!sh) return;
        var lim = window.innerHeight - sh;
        var ps = document.querySelectorAll('.say p, .textwrap p, .fatherbox p, .verse p');
        for (var i = 0; i < ps.length; i++) {
          var pr = ps[i].getBoundingClientRect();
          if (pr.top >= lim || pr.bottom <= lim) continue;
          var ws = ps[i].querySelectorAll('.w'), hit = null;
          for (var j = 0; j < ws.length; j++) {
            var r = ws[j].getBoundingClientRect();
            if (r.height > 0 && r.top < lim && r.bottom > lim) { hit = r; break; }
          }
          if (hit) { document.body.scrollTop += Math.ceil(hit.bottom - lim + 2); return; }
        }
      } catch (e) {}
    }
    new MutationObserver(function () {
      if (document.body.classList.contains('sheet-open')) setTimeout(snapLine, 80);
    }).observe(document.body, { attributes: true, attributeFilter: ['class'] });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
