# -*- coding: utf-8 -*-
import io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_base9 import *   # noqa

PG = str(int(read('build/pages.json')))
NUMS = ['الأَوَّلُ', 'الثَّانِي', 'الثَّالِثُ', 'الرَّابِعُ', 'الخَامِسُ', 'السَّادِسُ', 'السَّابِعُ', 'الثَّامِنُ', 'التَّاسِعُ']

def issel(selected):
    """القائمة المنسدلة تُبنى من issues/index.json — أي عدد جديد يظهر تلقائيًا."""
    import json as _json
    try:
        d = _json.load(open('issues/index.json', encoding='utf-8'))
        rows = sorted(d.get('issues', []), key=lambda x: x['issue'])
    except Exception:
        rows = []
    o = []
    for it in rows:
        v = it.get('text_url') or ('read-%02d.html' % it['issue'])
        sel = ' selected' if v == 'read-%02d.html' % selected else ''
        o.append('<option value="%s"%s>%s</option>' % (v, sel, it.get('number_ar') or ('العَدَدُ %d' % it['issue'])))
    return ''.join(o)

# ================= read-08.html =================
read07 = read('read-08.html')
head = read07[:read07.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>%s — قراءة — لوجوس</title>' % ISSUE['title'], head, flags=re.S)
head = re.sub(r'<meta property="og:title" content="[^"]*">',
              '<meta property="og:title" content="%s — لوجوس">' % ISSUE['title'], head, count=1)
head = re.sub(r'<meta property="og:description" content="[^"]*">',
              '<meta property="og:description" content="%s">' % ISSUE['deck'], head, count=1)

# scripts المكرّرة في نهاية صفحة القراءة (من غير سكربت الصوت)
tail = read07[read07.rfind('<script>'):]
tail_start = read07.find('<script>(function(){const s=document.getElementById(\'issel\')')
tail_scripts = read07[tail_start:]

toc_items = []
for i, s in enumerate(SEGS):
    pre = '<span class="rejx">✕</span> ' if s.get('het') else ''
    toc_items.append('<li><a href="#%s">%s%s</a></li>' % (s['id'], pre, s['heading']))
toc_items.append('<li><a href="#srcs">المَصَادِرُ</a></li>')

srcs = ['<section class="srcs" id="srcs"><h2>المَصَادِرُ</h2>']
for k, (title, host, url) in enumerate(meta.SOURCES, 1):
    srcs.append('<div class="it"><div class="ttl"><span class="num">%s</span>%s</div><div class="host">%s</div>'
                '<a href="%s">%s</a></div>' % (ar(k), title, host, url.replace('&', '&amp;'), url.replace('&', '&amp;')))
srcs.append('</section>')

body = []
body.append('<body data-issue="9"><header class="top">')
body.append(' <div class="bar"><img src="assets/logo-t.png" alt="لوجوس">')
body.append('  <div class="nm">لُوجُوس<small>LOGOS</small></div>')
body.append('  <div class="tag">لاهوت وعقيدة بلغة الشباب</div>')
body.append(' </div>')
body.append(' <nav class="tabs"><a href="index.html" class="">الرئيسية</a><a href="articles.html" class="">المقالات</a>')
body.append('  <a href="issues.html" class="on">الأعداد</a><a href="mojaz.html">الموجز</a><a href="downloaded.html">المحمّلة</a><a href="about.html" class="">عن لوجوس</a></nav><div class="isselwrap"><select id="issel" aria-label="تبديل العدد" data-cur="read-09.html">%s</select>' % issel(9))
body.append(' <a class="sbtn" href="search.html">بحث</a>')
body.append(' <a class="sbtn" style="background:#0E9E88" href="topics.html">أقسام</a></div>')
body.append('</header><main class="wrap"><div class="hero"><span class="kick">%s</span><h1>%s</h1><p class="deck">%s · %s صفحة · قراءة كاملة</p></div>'
            % (ISSUE['number_ar'], ISSUE['title'], ISSUE['date_ar'], PG))
body.append('<a class="appxlink" href="#s25">الملحق: اللَّاهُوتُ المُقَارَن · ٦ أقسام ↓</a>')
body.append('<section class="tocbox"><h2>فِيهِ العَدَد</h2><ul>%s</ul></section>' % ''.join(toc_items))
body.append(''.join(read_section(s, i) for i, s in enumerate(SEGS)))
body.append(''.join(srcs))
body.append('</main>')
body.append(tail_scripts)
i07tail = read('issue-08.html')
_k = i07tail.find("<script>\nif('serviceWorker'")
assert _k > 0
body.append(i07tail[_k:])
body.append('<script src="dl.js"></script><script src="read-ui.js?v=19" defer></script><script src="read-tools.js" defer></script><div class="ver" data-ver-load style="text-align:center;padding:14px"></div>')
read_html = head + ''.join(body)
write('read-09.html', read_html)

# ================= print-08.html =================
p07 = read('print-08.html')
phead = p07[:p07.find('<body')]
phead = re.sub(r'<title>.*?</title>', '<title>%s</title>' % ISSUE['title'], phead, flags=re.S)

toc_print = []
for i, s in enumerate(SEGS):
    pre = '<span class="rx">✕</span> ' if s.get('het') else ''
    toc_print.append('<li><span class="t">%s%s</span><span class="n" data-tocn="%d">—</span></li>' % (pre, s['heading'], i))
toc_print.append('<li><span class="t">المَصَادِرُ</span><span class="n" data-tocn="S">—</span></li>')

cover = ('<div class="pg cover"><div class="frame"></div><div class="mid"><img class="logo" src="assets/logo-t.png" alt="لوجوس">'
         '<div class="nm">لُوجُوس<small>LOGOS</small></div><div class="num">%s</div><h1>%s</h1><div class="deck">%s</div>'
         '<div class="rule"></div><div class="date">%s</div></div>'
         '<div class="foot">نَشْرَةٌ لَاهُوتِيَّةٌ عَقَائِدِيَّةٌ لِلشَّبَابِ · مِينَا فَرَج · ٢٠٢٦</div></div>'
         % (ISSUE['number_ar'], ISSUE['title'], ISSUE['deck'], ISSUE['date_ar']))

tocpage = ('<div class="pg"><img class="wm" src="assets/images/wm-big.png" alt=""><div class="hd"><span>%s</span><span>%s</span></div>'
           '<div class="body toc"><h2>فِيهِ العَدَد</h2><ol>%s</ol></div>'
           '<div class="ft"><span class="no">٢</span><span>%s · %s</span></div></div>'
           % (ISSUE['number_ar'], ISSUE['date_ar'], ''.join(toc_print), ISSUE['number_ar'], ISSUE['date_ar']))

paginator = '''<script>var ISSUE="%s",DATE="%s";</script>''' % (ISSUE['number_ar'], ISSUE['date_ar'])
p_tail = p07[p07.find('<script>var ISSUE='):].replace(
    re.search(r'<script>var ISSUE=.*?</script>', p07, flags=re.S).group(0), paginator, 1)

print_html = (phead + '<body>' + cover + '\n' + tocpage +
              '\n<div id="map" style="display:none"></div>\n<div id="pages"></div>\n<div id="flow" style="position:absolute;left:-9999px;top:0;width:178mm;font-size:12.6pt;line-height:1.95">'
              + print_flow() + '</div>\n' + p_tail)
write('print-09.html', print_html)

# ================= issue-08.html =================
i07 = read('issue-08.html')
s = i07
s = re.sub(r'<title>.*?</title>', '<title>%s — %s — لوجوس</title>' % (ISSUE['title'], ISSUE['number_ar']), s, flags=re.S)
s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s — لوجوس">' % ISSUE['title'], s, count=1)
s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % ISSUE['deck'], s, count=1)
s = s.replace('<body data-issue="8">', '<body data-issue="9">')
s = re.sub(r'<select id="issel" aria-label="تبديل العدد">.*?</select>',
            '<select id="issel" aria-label="تبديل العدد" data-cur="read-09.html">%s</select>' % issel(9), s, count=1, flags=re.S)
s = re.sub(r'<span class="kick">[^<]*</span>', '<span class="kick">%s</span>' % ISSUE['number_ar'], s, count=1)
s = re.sub(r'<h1>[^<]*</h1>', '<h1>%s</h1>' % ISSUE['title'], s, count=1)
s = re.sub(r'<p class="deck" data-issue-deck>[^<]*</p>', '<p class="deck" data-issue-deck>%s · %s صفحة</p>' % (ISSUE['date_ar'], PG), s, count=1)
s = s.replace('assets/covers/cover-08.jpg', 'assets/covers/cover-09.jpg').replace('غلاف العَدَدُ الثَّامِنُ', 'غلاف %s' % ISSUE['number_ar'])
s = s.replace('href="read-08.html">اقرأ', 'href="read-09.html">اقرأ')
s = s.replace('href="pdf-08.html">اقرأ', 'href="pdf-09.html">اقرأ')
s = s.replace('assets/issues/logos-08.pdf', 'assets/issues/logos-09.pdf')
toc_lis = ''.join('<li><span>%s</span><b>ص —</b></li>' % ((('<span class="rx">✕</span> ' if x.get('het') else '') + x['heading'])) for x in SEGS)
toc_lis += '<li><span>المَصَادِرُ</span><b>ص —</b></li>'
s = re.sub(r'<ul data-toc>.*?</ul>', '<ul data-toc>%s</ul>' % toc_lis, s, flags=re.S)
write('issue-09.html', s)

# ================= mojaz-08.html =================
m03 = read('mojaz-03.html')
m = m03
m = re.sub(r'<title>.*?</title>', '<title>%s — الموجز — لوجوس</title>' % ISSUE['title'], m, flags=re.S)
m = re.sub(r'<h1>[^<]*</h1>', '<h1>%s</h1>' % ISSUE['number_ar'], m, count=1)
m = m.replace('<p class="deck">قِرَاءَةٌ سَرِيعَةٌ فِي نِصْفِ دَقِيقَة، ثُمَّ مُلَخَّصُ العَدَد.</p>',
              '<p class="deck">قِرَاءَةٌ سَرِيعَةٌ فِي نِصْفِ دَقِيقَة، ثُمَّ مُلَخَّصُ العَدَد.</p>')
# شيل أزرار الصوت (الصوت بيتسجل برة) + مشغّل الصوت
m = re.sub(r'<div class="audiorow">.*?</div>\s*<audio[^>]*></audio>', '', m, flags=re.S)
m = re.sub(r'<audio[^>]*id="plc"[^>]*>\s*</audio>', '', m)
m = re.sub(r'<button[^>]*id="btn-creed"[^>]*>.*?</button>', '', m, flags=re.S)
m = re.sub(r'<div class="t">[^<]*</div>', '<div class="t">%s — %s</div>' % (ISSUE['number_ar'], ISSUE['title']), m, count=1)
m = re.sub(r'<div class="m">[^<]*</div>', '<div class="m">%s · %s صفحة</div>' % (ISSUE['date_ar'], ar(int(PG))), m, count=1)
m = re.sub(r'<p class="rd">.*?</p>', '<p class="rd">%s</p>' % meta.MOJAZ_QUICK, m, flags=re.S)
m = re.sub(r'<p class="sm">.*?</p>', '<p class="sm">%s</p>' % meta.MOJAZ_SUMMARY, m, flags=re.S)
_uni = []
for _v in THCLASS[9]:
    for _t in _v.split(','):
        if _t and _t != 'تحريري' and _t not in _uni:
            _uni.append(_t)
_mzchip = ('<div style="display:flex;flex-wrap:wrap;gap:6px;margin:2px 0 12px">' + ''.join(
    '<span style="font-family:\'KufiAr\',sans-serif;font-size:11px;padding:3px 10px;border-radius:999px;background:rgba(75,63,207,.10);border:1px solid rgba(75,63,207,.30);color:#3B2FA8">%s</span>' % THLABEL[_t] for _t in _uni) + '</div>')
m = re.sub(r'<div class="m">([^<]*)</div>', lambda mo: '<div class="m">' + mo.group(1) + '</div>' + _mzchip, m, count=1)
write('mojaz-09.html', m)

# ================= pdf-08.html =================
v07 = read('pdf-08.html')
v = v07
v = re.sub(r'<title>.*?</title>', '<title>%s — PDF — لوجوس</title>' % ISSUE['title'], v, flags=re.S)
v = v.replace('assets/issues/logos-08.mp3?v=1', 'assets/issues/logos-09.mp3?v=1')
v = v.replace('href="issue-08.html"', 'href="issue-09.html"')
v = v.replace('assets/pdfimg/issue-08/', 'assets/pdfimg/issue-09/')
v = re.sub(r'<div class="pvwrap" id="wrap">.*?<div c', '<div class="pvwrap" id="wrap">__PAGES__<div c', v, flags=re.S)
v = re.sub(r'<option value="pdf-07.html"[^>]*>.*?</option>', '', v)
write('pdf-09.html', v)

# ================= issues/issue-08-script.txt =================
write('issues/issue-09-script.txt', script_txt())
