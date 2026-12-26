/* أدوات صفحة القراءة: تظليلاتي (تظليل + ملاحظات) + مشاركة */
(function () {
  const ISSUE = document.body.dataset.issue || '1';
  const KEY = 'lg_hl_' + ISSUE;
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; } };
  const save = (a) => { try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) {} };
  let HL = load();

  const segOf = (el) => el.closest('.seg');
  const spanText = (seg, from, to) => {
    const ws = [...seg.querySelectorAll('.w')].filter(w => {
      const i = +w.dataset.w; return i >= from && i <= to;
    });
    return ws.map(w => w.textContent).join(' ');
  };
  const paint = (item) => {
    const seg = document.getElementById('s' + item.seg);
    if (!seg) return;
    seg.querySelectorAll('.w').forEach(w => {
      const i = +w.dataset.w;
      if (i >= item.from && i <= item.to) w.classList.add('hl');
    });
  };
  HL.forEach(paint);

  // ---- التظليل ----
  let pending = null;
  const fab = document.createElement('button');
  fab.className = 'hlfab'; fab.textContent = 'ظلّل';
  fab.style.display = 'none';
  document.body.appendChild(fab);

  const clearFab = () => { fab.style.display = 'none'; pending = null; };

  document.addEventListener('selectionchange', () => {
    const sel = window.getSelection();
    if (!sel || sel.isCollapsed) { clearFab(); return; }
    const r = sel.getRangeAt(0);
    const seg = segOf(r.commonAncestorContainer.nodeType === 1 ? r.commonAncestorContainer : r.commonAncestorContainer.parentElement);
    if (!seg) { clearFab(); return; }
    const ws = [...seg.querySelectorAll('.w')].filter(w => r.intersectsNode(w));
    if (!ws.length) { clearFab(); return; }
    const idx = ws.map(w => +w.dataset.w);
    pending = { seg: +seg.dataset.i, from: Math.min(...idx), to: Math.max(...idx) };
    const rect = r.getBoundingClientRect();
    fab.style.display = 'block';
    fab.style.top = (window.scrollY + rect.top - 46) + 'px';
    fab.style.left = Math.min(window.innerWidth - 90, Math.max(10, rect.left + rect.width / 2 - 30)) + 'px';
  });

  fab.onclick = () => {
    if (!pending) return;
    const item = Object.assign({ id: 'h' + Date.now(), note: '' }, pending);
    HL.push(item); save(HL); paint(item);
    window.getSelection().removeAllRanges();
    clearFab(); renderPanel();
  };

  // ---- لوحة تظليلاتي ----
  const panel = document.createElement('div');
  panel.className = 'hlpanel';
  panel.innerHTML = '<div class="hlhead"><b>تظليلاتي</b><button id="hlclose">×</button></div><div id="hllist"></div>';
  document.body.appendChild(panel);
  const list = panel.querySelector('#hllist');
  panel.querySelector('#hlclose').onclick = () => panel.classList.remove('on');

  function renderPanel() {
    if (!HL.length) { list.innerHTML = '<p class="note">لسه مفيش تظليل. حدّد أي جملة في النص ودوس «ظلّل».</p>'; return; }
    list.innerHTML = HL.map(h => {
      const seg = document.getElementById('s' + h.seg);
      const txt = seg ? spanText(seg, h.from, h.to).slice(0, 140) : '';
      return '<div class="hlitem" data-id="' + h.id + '">' +
        '<a class="hltxt" href="#s' + h.seg + '">' + txt + '…</a>' +
        '<textarea class="hlnote" rows="2" placeholder="اكتب ملاحظة…">' + (h.note || '') + '</textarea>' +
        '<div class="hlrow"><button class="hlgo">روح للموضع</button><button class="hldel">امسح</button></div></div>';
    }).join('');
    list.querySelectorAll('.hlitem').forEach(el => {
      const id = el.dataset.id;
      const item = HL.find(x => x.id === id);
      el.querySelector('.hlnote').onchange = (e) => { item.note = e.target.value; save(HL); };
      el.querySelector('.hlgo').onclick = () => { location.hash = '#s' + item.seg; panel.classList.remove('on'); };
      el.querySelector('.hldel').onclick = () => {
        HL = HL.filter(x => x.id !== id); save(HL);
        const seg = document.getElementById('s' + item.seg);
        if (seg) seg.querySelectorAll('.w').forEach(w => {
          const i = +w.dataset.w;
          if (i >= item.from && i <= item.to) w.classList.remove('hl');
        });
        renderPanel();
      };
    });
  }
  renderPanel();

  const hlBtn = document.getElementById('hlbtn');
  if (hlBtn) hlBtn.onclick = () => { renderPanel(); panel.classList.toggle('on'); };

  // ---- مشاركة ----
  const shBtn = document.getElementById('shbtn');
  if (shBtn) shBtn.onclick = async () => {
    const data = { title: document.title, text: document.querySelector('h1') ? document.querySelector('h1').textContent : document.title, url: location.href };
    try {
      if (navigator.share) await navigator.share(data);
      else { await navigator.clipboard.writeText(location.href); shBtn.textContent = 'اتنسخ ✓'; setTimeout(() => shBtn.textContent = 'مشاركة', 1500); }
    } catch (e) {}
  };
})();
