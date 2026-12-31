# -*- coding: utf-8 -*-
"""وسم كل موضوع في أعداد لُوجُوس ١–٨ بنوع اللاهوت (قايمة المراجع الكنسي) + صفحة تعريف الأنواع."""
import io, json, os, re, sys
sys.path.insert(0, '/tmp/lahoot/build')
from theology import CORE, EXTRA, LABEL, HASH, CLASS

ROOT = '/tmp/lahoot'
FORBIDDEN = ['روحي', 'قانوني', 'مسكوني']
DEFS = [
 ('عقيدي', 'ما تُقرِّره الكنيسة وتُؤمِن به: الله، الثالوث، التجسّد، الفداء، الكنيسة، الأسرار في أصلها. هو الميزان اللي بيتوزن بيه أي كلام تاني.',
  [('كلية اللاهوت القبطية الأرثوذكسية — عن الكلية الإكليريكية', 'https://coptictheo.org/عن-الكلية-الاكليريكية/'),
   ('اللاهوت العقيدي — القمص أنطونيوس فهمي', 'https://st-takla.org/books/fr-antonios-fahmy/servant/dogma.html')]),
 ('مقارن', 'عرض تعليم كنيسة أو طائفة تانية، وتمييز اللي نتّفق فيه واللي نرفضه، وسبب الرفض. وبياخد معاه دايماً نوع الموضوع اللي بيتقارن فيه.',
  [('قانون الإيمان الكاثوليكي — الفاتيكان', 'https://www.vatican.va/archive/ENG0015/__P4B.HTM'),
   ('الاعتراف الأغسبورغي — المادة الحادية عشرة', 'https://bookofconcord.org/augsburg-confession/confession/')]),
 ('طقسي', 'العبادة والطقس: القداس، الأواشي، الأصوام، ترتيب الكنيسة في صلواتها.',
  [('ما هو علم اللاهوت الطقسي — القمص أرشيا', 'https://st-takla.org/Coptic-Faith-Creed-Dogma/Coptic-Rite-n-Ritual-Taks-Al-Kanisa/02-Coptic-Rituals-Theology__Fr-Asheia/Orthodox-Church-Rite_002-What-is-3elm-Al-Lahoot-Al-Taksy.html')]),
 ('كتابي', 'الآية وتفسيرها: نص الكتاب المقدس، وشواهد العهدين، ومصطلحات الكتاب.',
  [('الكتاب المقدس — ترجمة فان دايك', 'https://st-takla.org/Bibles/')]),
 ('آبائي', 'تعليم آباء الكنيسة الأوائل وشرحهم للكتاب والعقيدة.',
  [('كتابات الآباء — New Advent Fathers', 'https://www.newadvent.org/fathers/')]),
 ('أسرار', 'الأسرار السبعة: المعمودية، الميرون، الإفخارستيا، التوبة والاعتراف، الكهنوت، الزيجة، مسحة المرضى.',
  [('الأسرار في الكنيسة القبطية — CopticChurch.net', 'https://copticchurch.net/introduction-to-the-coptic-church/sacraments/')]),
 ('أخلاقي', 'السلوك والحياة العملية: الوصايا، الفضائل، الرذائل، شروط التوبة، أغلاط بنعملها.',
  [('اللاهوت الأدبي — موسوعة الأنبا غريغوريوس', 'https://lib.copticlink.org/belief-doctrine-books/66-ecclesiology/1172-literary-theology.html')]),
 ('أخروي', 'الآخرة: المجيء الثاني، القيامة، الدينونة، الملكوت، الرجاء الأخير.',
  [('الأخرويات (الإسخاتولوجيا) — قاموس المصطلحات الطقسية', 'https://st-takla.org/Coptic-Faith-Creed-Dogma/Coptic-Rite-n-Ritual-Taks-Al-Kanisa/Dictionary-of-Coptic-Ritual-Terms/1-Coptic-Terminology_Alef/Eschatology__Eskhatology.html')]),
 ('رعوي', 'الرعاية العملية: أسئلة الشباب، التعامل مع الناس، التربية، الإرشاد.',
  [('علم اللاهوت الرعوي — مقدمة', 'https://st-takla.org/Full-Free-Coptic-Books/FreeCopticBooks-014-Various-Authors/006-3elm-El-Lahoot-El-Ra3awy/Pastoral-Theology-01-Intro.html')]),
 ('دفاعي', 'الدفاع عن الإيمان والرد على الاعتراضات والشبهات.',
  [('الدفاعيات — القمص فيلوباتير مجدي', 'https://st-takla.org/articles/fr-philopater-magdy/apologetics/defense-1.html')]),
 ('تاريخي', 'تاريخ الكنيسة وأحداثها ومجامعها وانقساماتها.',
  [('قسم تاريخ الكنيسة والآباء — كلية اللاهوت القبطية', 'https://coptictheo.org/')]),
]

def rd(p):
    return io.open(os.path.join(ROOT, p), encoding='utf-8').read()

def wr(p, t):
    io.open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)
    print('wrote', p, len(t))

# ---------- ملف التصنيف ----------
tax = {'site': 'لوجوس',
       'note': 'أنواع اللاهوت المعتمدة في السلسلة (قايمة المراجع الكنسي، ٣١ ديسمبر ٢٠٢٦)',
       'core': [{'id': t, 'label': LABEL[t], 'hashtag': HASH[t],
                 'definition': next(d for x, d, srcs in DEFS if x == t),
                 'sources': [{'label': a, 'url': b} for a, b in next(srcs for x, d, srcs in DEFS if x == t)]} for t in CORE],
       'extra': [{'id': t, 'label': LABEL[t], 'hashtag': HASH[t],
                  'definition': next(d for x, d, srcs in DEFS if x == t),
                  'sources': [{'label': a, 'url': b} for a, b in next(srcs for x, d, srcs in DEFS if x == t)]} for t in EXTRA],
       'forbidden_until_source': FORBIDDEN,
       'editorial': {'id': 'تحريري', 'label': LABEL['تحريري']}}
wr('issues/theology-types.json', json.dumps(tax, ensure_ascii=False, indent=1))

# ---------- صفحة تعريف الأنواع ----------
def rows(items):
    out = []
    for t in items:
        d = next(x for x in DEFS if x[0] == t)
        src = ' · '.join('<a href="%s" target="_blank" rel="noopener">%s</a>' % (u, a) for a, u in d[2])
        out.append('<div class="ty"><div class="th"><span class="nm">%s</span><span class="hs">%s</span></div>'
                   '<p>%s</p><div class="sr">المصدر: %s</div></div>' % (LABEL[t], HASH[t], d[1], src))
    return ''.join(out)

page = """<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>أنواع اللاهوت في لُوجُوس</title><meta name="theme-color" content="#120E2B">
<link rel="stylesheet" href="assets/fonts/fonts.css"><link rel="stylesheet" href="styles.css">
<style>
.ty{background:#FFFDF8;border:1px solid var(--line,#E3DCC9);border-radius:14px;padding:14px 16px;margin:0 0 12px}
.ty .th{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:6px}
.ty .nm{font-family:'KufiAr',sans-serif;font-size:16px;font-weight:700;color:#7A1F3B}
.ty .hs{font-family:'KufiAr',sans-serif;font-size:11.5px;color:#0E9E88;direction:ltr}
.ty p{margin:0 0 8px;font-size:15px;line-height:1.9;color:#141021}
.ty .sr{font-family:'KufiAr',sans-serif;font-size:11.5px;color:#6C5B48}
.ty .sr a{color:#2C4A9A}
.ty .pend{color:#A8341F}
h2.sect{font-family:'KufiAr',sans-serif;font-size:18px;color:var(--deep,#2B1B7A);margin:22px 0 10px}
.note{font-family:'KufiAr',sans-serif;font-size:12.5px;color:#6C5B48;line-height:1.9;background:#FBF4E4;border:1px solid #D8A63A;border-radius:12px;padding:10px 14px}
</style></head><body><header class="top"><div class="bar"><img src="assets/logo-t.png" alt="لوجوس">
<div class="nm">لُوجُوس<small>LOGOS</small></div><div class="tag">لاهوت وعقيدة بلغة الشباب</div></div>
<nav class="tabs"><a href="index.html" class="">الرئيسية</a><a href="articles.html" class="">المقالات</a>
 <a href="issues.html" class="on">الأعداد</a><a href="mojaz.html">الموجز</a><a href="downloaded.html">المحمّلة</a><a href="about.html" class="">عن لوجوس</a></nav><div class="isselwrap"><select id="issel" aria-label="تبديل العدد"><option value="read-01.html">العَدَدُ الأَوَّلُ</option><option value="read-02.html">العَدَدُ الثَّانِي</option><option value="read-03.html">العَدَدُ الثَّالِثُ</option><option value="read-04.html">العَدَدُ الرَّابِعُ</option><option value="read-05.html">العَدَدُ الخَامِسُ</option><option value="read-06.html">العَدَدُ السَّادِسُ</option><option value="read-07.html">العَدَدُ السَّابِعُ</option><option value="read-08.html">العَدَدُ الثَّامِنُ</option></select>
 <a class="sbtn" href="search.html">بحث</a>
 <a class="sbtn" style="background:#0E9E88" href="topics.html">أقسام</a></div>
</header>
<main class="wrap"><div class="hero"><span class="kick">تصنيف</span><h1>أنواع اللاهوت في لُوجُوس</h1>
<p class="deck">كل موضوع في كل عدد بياخد نوعه: النوع الأساسي اللي بيتكلم فيه، وأكتر من نوع لو الموضوع فعلًا فيهم. والأنواع دي ثابتة على السلسلة كلها.</p></div>
<h2 class="sect">الأنواع الأساسية (٨)</h2>__CORE__
<h2 class="sect">أنواع إضافية</h2>__EXTRA__
<h2 class="sect">تحريري</h2>
<div class="ty"><div class="th"><span class="nm">تحريري (بدون نوع)</span><span class="hs"></span></div>
<p>مقدمة العدد وكلمة العدد وختام العدد: كلام تحريري بيربط العدد، مش موضوع لاهوتي في نفسه، فمابياخدش نوع.</p><div class="sr">المصدر: قاعدة تحريرية</div></div>
<h2 class="sect">أنواع ممنوعة لحد ما يلاقي لها المراجع مصدر</h2>
<p class="note">روحي (نسكي) · قانوني · مسكوني — ممنوعة لحد ما يلاقي لها المراجع مصدر أرثوذكسي. أي موضوع محتاج واحد منها بيتحط في الجدول «محتاج قرار» بدل ما نخترع نوع.</p>
<p class="note">الجدول الكامل لكل موضوع في الأعداد ١–٨: <a href="issues/theology-map.csv">theology-map.csv</a></p>
<p class="back"><a href="issues.html">→ كل الأعداد</a></p></main>
<footer class="end"><div class="wrap">لُوجُوس — نَشْرَةٌ لَاهُوتِيَّةٌ عَقَائِدِيَّةٌ لِلشَّبَابِ<br>مينا فرج · ٢٠٢٦</div></footer>
<script>(function(){var s=document.getElementById('issel');if(!s)return;s.onchange=function(){if(s.value)location.href=s.value;};})();</script>
</body></html>"""
page = page.replace('__CORE__', rows(CORE)).replace('__EXTRA__', rows(EXTRA))
wr('theology.html', page)
if os.path.exists(os.path.join(ROOT,'issues/theology-types.html')):
    os.remove(os.path.join(ROOT,'issues/theology-types.html'))
    print('removed issues/theology-types.html')

# ---------- index.json + tags + search ----------
d = json.loads(rd('issues/index.json'))
d['theology_types'] = [LABEL[t] for t in CORE] + [LABEL[t] for t in EXTRA] + [LABEL['تحريري']]
for it in d['issues']:
    n = it['issue']
    segs = it.get('segments') or []
    assert len(CLASS[n]) == len(segs), (n, len(CLASS[n]), len(segs))
    union = []
    for i, s in enumerate(segs):
        tt = [x for x in CLASS[n][i].split(',') if x]
        s['tags'] = tt
        s['theology'] = tt
        s['theology_labels'] = [LABEL[t] for t in tt]
        for x in tt:
            if x != 'تحريري' and x not in union:
                union.append(x)
    it['tags'] = union
    it['categories'] = union
wr('issues/index.json', json.dumps(d, ensure_ascii=False, indent=1))

tags = json.loads(rd('tags.json'))
by = {(e['issue'], e['seg']): e for e in tags}
for it in d['issues']:
    for i, s in enumerate(it['segments']):
        k = (it['issue'], i)
        if k in by:
            by[k]['theology'] = s['theology']; by[k]['theology_labels'] = s['theology_labels']
        else:
            tags.append({'issue': it['issue'], 'seg': i, 'heading': s['heading'], 'tags': [],
                         'theology': s['theology'], 'theology_labels': s['theology_labels']})
wr('tags.json', json.dumps(tags, ensure_ascii=False, indent=0))

si = json.loads(rd('search-index.json'))
sby = {(e['issue'], e['seg']): e for e in si}
for it in d['issues']:
    for i, s in enumerate(it['segments']):
        e = sby.get((it['issue'], i))
        if e is not None:
            e['theology'] = s['theology']; e['theology_labels'] = s['theology_labels']
wr('search-index.json', json.dumps(si, ensure_ascii=False, indent=0))

# ---------- شارة النوع في صفحات القراءة ----------
def chip(tt):
    out = []
    for t in tt:
        cls = ' th-ed' if t == 'تحريري' else ''
        out.append('<span class="%s">%s</span>' % (cls.strip(), LABEL[t]))
    return '<div class="thchip">' + ''.join(out) + '</div>'

for it in d['issues']:
    n = it['issue']
    p = 'read-%02d.html' % n
    s = rd(p)
    s = re.sub(r'<div class="thchip">.*?</div>', '', s, flags=re.S)
    for i, seg in enumerate(it['segments']):
        k = s.find('id="s%d"' % i)
        assert k > 0, (p, i)
        h2end = s.find('</h2>', k) + len('</h2>')
        s = s[:h2end] + chip(seg['theology']) + s[h2end:]
    wr(p, s)

css = rd('styles.css')
rule = ('.thchip{display:flex;flex-wrap:wrap;gap:6px;margin:2px 0 12px}'
        '.thchip span{font-family:\'KufiAr\',sans-serif;font-size:11px;line-height:1.6;padding:3px 10px;border-radius:999px;'
        'background:rgba(75,63,207,.10);border:1px solid rgba(75,63,207,.30);color:#3B2FA8;white-space:nowrap}'
        '.thchip span.th-ed{background:transparent;border-style:dashed;color:#8A8070}'
        'body.lg-dark .thchip span,body.lg-church .thchip span{background:rgba(216,166,58,.12);border-color:rgba(216,166,58,.38);color:#E9C877}'
        '@media print{.thchip span{border:.3mm solid #7A1F3B;color:#7A1F3B;background:#FBF4E4}}\n')
css = re.sub(r'\.thchip\{.*?(?=\n|$)', '', css, flags=re.S) if '.thchip{' in css else css
css = re.sub(r'\n*\.thchip\{.*?\n(?=[^.]|$)', '\n', css, flags=re.S) if '.thchip{' in css else css
if '.thchip{' not in css:
    css = css + '\n' + rule
    wr('styles.css', css)

# ---------- الجدول ----------
import csv
rows_out = [['issue', 'seg', 'heading', 'theology', 'needs_decision', 'page_url']]
for it in d['issues']:
    for i, s in enumerate(it['segments']):
        rows_out.append([it['issue'], i, s['heading'], ' · '.join(s['theology_labels']), '', it['page_url']])
with io.open(os.path.join(ROOT, 'issues/theology-map.csv'), 'w', encoding='utf-8', newline='') as f:
    csv.writer(f).writerows(rows_out)
print('DONE')
