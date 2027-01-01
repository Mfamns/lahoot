# -*- coding: utf-8 -*-
"""تحديث فهارس الموقع بالعدد الثامن."""
import io, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_base9 import *  # noqa
import meta9 as meta

PAGES = json.loads(read('build/pages.json'))
MAP = json.loads(read('build/pagemap.json'))

# ---------- index.json ----------
d = json.loads(read('issues/index.json'))
d['updated'] = ISSUE['date_ar']
entry = {
    'issue': 9,
    'number_ar': ISSUE['number_ar'],
    'title': ISSUE['title'],
    'date': ISSUE['date_ar'],
    'pages': PAGES,
    'page_url': 'issue-09.html',
    'text_url': 'read-09.html',
    'slides_url': 'slides-09.html',
    'pdf_url': 'assets/issues/logos-09.pdf',
    'pdf_viewer_url': 'pdf-09.html',
    'cover_url': 'assets/covers/cover-09.jpg',
    'script_url': 'issues/issue-09-script.txt',
    'audio_ready': False,
    'video_ready': False,
    'duration_seconds': 0,
    'tags': ISSUE['tags'],
    'categories': ISSUE['tags'],
    'segments': [
        {'id': s['id'], 'heading': s['heading'], 'page': MAP[str(i)], 'tags': s.get('tags', [])}
        for i, s in enumerate(SEGS)
    ],
}
d['issues'] = [x for x in d['issues'] if x['issue'] != 9] + [entry]
d['issues'].sort(key=lambda x: x['issue'])
write('issues/index.json', json.dumps(d, ensure_ascii=False, indent=1))

# ---------- toc.json ----------
toc = json.loads(read('issues/toc.json'))
toc['09'] = {'items': [{'title': s['heading'], 'page': MAP[str(i)]} for i, s in enumerate(SEGS)] +
             [{'title': 'المَصَادِرُ', 'page': MAP['S']}]}
write('issues/toc.json', json.dumps(toc, ensure_ascii=False, indent=1))

# ---------- tags.json ----------
TAGMAP = {
    'مُقَدِّمَةُ العَدَدِ': ['الحياة الروحية', 'الرد على الشبهات'],
    'كَلِمَةُ العَدَدِ': ['الحياة الروحية'],
    'آيَةُ العَدَدِ': ['الكتاب المقدس'],
    'لِيهْ الله يِتْجَسَّد أَصْلًا؟': ['الكتاب المقدس', 'الرد على الشبهات'],
    'التَّجَسُّدُ مِشْ حُلُول وَلَا ظُهُور': ['الرد على الشبهات', 'الآباء والكنيسة'],
    '«الكَلِمَةُ صَارَ جَسَدًا» — إِيهْ الِّي حَصَلْ؟': ['الآباء والكنيسة', 'الكتاب المقدس'],
    'أَغْلَاطٌ شَائِعَةٌ عَنِ التَّجَسُّد': ['الرد على الشبهات', 'الآباء والكنيسة'],
    'هَلْ كَانَ يِقْدِر يِخَلِّصْنَا مِنْ غِير تَجَسُّد؟': ['الرد على الشبهات'],
    'لِيهْ مِنْ عَذْرَاء؟ وَلِيهْ المِيلَادْ كِدَه؟': ['الكتاب المقدس', 'الآباء والكنيسة'],
    'لِيهْ فِي الزَّمَنِ وَالمَكَانِ دَه؟': ['الكتاب المقدس'],
    'شَوَاهِدُ مِنَ العَهْدِ القَدِيم': ['الكتاب المقدس'],
    'شَوَاهِدُ مِنَ العَهْدِ الجَدِيد': ['الكتاب المقدس'],
    'شَوَاهِدُ مِنَ الآبَاء': ['الآباء والكنيسة'],
    'فِي المَجَامِعِ وَالقَوَانِين': ['الآباء والكنيسة'],
    'التَّجَسُّدُ وَالفِدَاء: لِيهْ مَاتْ؟': ['الحياة الروحية', 'الكتاب المقدس'],
    'مَاذَا يَتَغَيَّرُ فِي حَيَاتِي؟': ['الحياة الروحية'],
    'أَوَّلًا: أَعْرِفْ مَنْ هُوَ الَّذِي أَعْبُدُه': ['الحياة الروحية'],
    'ثَانِيًا: أَتَعَزَّى فِي ضَعْفِي': ['الحياة الروحية'],
    'ثَالِثًا: أُوَقِّر جَسَدِي وَجَسَدَ كُلِّ إِنْسَان': ['الحياة الروحية'],
    'رَابِعًا: أَحْضُرْ القُدَّاس كَلِقَاء': ['الحياة الروحية', 'الآباء والكنيسة'],
    'مُصْطَلَحَاتُ العَدَدِ': ['الحياة الروحية'],
    'سُؤَالٌ مِنَ الشَّبَاب': ['الرد على الشبهات', 'الحياة الروحية'],
    'قَوْلٌ مِنَ الآبَاءِ': ['الآباء والكنيسة'],
    'كَلِمَةٌ صَغِيرَةٌ لِلْحَيَاة': ['الحياة الروحية'],
    'خِتَامُ العَدَد': ['الحياة الروحية'],
}
tags = json.loads(read('tags.json'))
tags = [x for x in tags if x['issue'] != 9]
for i, s in enumerate(SEGS):
    tags.append({'issue': 9, 'seg': i, 'heading': s['heading'], 'tags': TAGMAP.get(s['heading'], ['الحياة الروحية'])})
write('tags.json', json.dumps(tags, ensure_ascii=False, indent=0))

# ---------- search-index.json ----------
def plain(s):
    out = []
    for b in s['blocks']:
        if b[0] == 'p':
            out.append(b[1])
        elif b[0] == 'say':
            out.append(b[2])
        elif b[0] == 'verse':
            out.append(b[1] + ' ' + b[2])
        elif b[0] == 'fb':
            out.append(b[1])
    return ' '.join(out)

si = json.loads(read('search-index.json'))
si = [x for x in si if x.get('issue') != 8]
for i, s in enumerate(SEGS):
    si.append({'issue': 9, 'seg': i, 'heading': s['heading'], 'text': plain(s), 'page': MAP[str(i)]})
write('search-index.json', json.dumps(si, ensure_ascii=False, indent=0))

# ---------- issues.html ----------
ih = read('issues.html')
card = ('<a class="issue" href="issue-09.html">\n'
        ' <img src="assets/covers/cover-09.jpg" alt="غلاف %s">\n'
        ' <div><div class="t">%s — %s</div>\n'
        ' <div class="s">%s · %s صفحة · %s</div></div></a>\n' % (ISSUE['number_ar'], ISSUE['number_ar'], ISSUE['title'], ISSUE['date_ar'], ar(int(PAGES)), ISSUE['deck']))
ih = re.sub(r'<a class="issue" href="issue-09.html">.*?</a>\n?', '', ih, flags=re.S)
marker = '<a class="issue" href="issue-08.html">'
assert marker in ih
ih = ih.replace(marker, card + marker, 1)
write('issues.html', ih)

# ---------- index.html ----------
idx = read('index.html')
idx = idx.replace('<a class="cta" href="issue-08.html">اقرأ آخر عدد</a>', '<a class="cta" href="issue-09.html">اقرأ آخر عدد</a>')
idx = re.sub(r'<a class="issue" href="issue-09.html">.*?</a>\n?', '', idx, flags=re.S)
marker2 = '<a class="issue" href="issue-08.html">'
assert marker2 in idx
idx = idx.replace(marker2, card + marker2, 1)
write('index.html', idx)

# ---------- mojaz.html ----------
mz = read('mojaz.html')
mcard = ('<a class="issue" href="mojaz-08.html"><div><div class="t">%s — %s</div>'
         '<div class="m">%s · %s صفحة</div><div class="b">افتح الموجز ←</div></div></a>\n'
         % (ISSUE['number_ar'], ISSUE['title'], ISSUE['date_ar'], ar(int(PAGES))))
mz = re.sub(r'<a class="issue" href="mojaz-08.html">.*?</a>\n?', '', mz, flags=re.S)
m = mz.find('<a class="issue" href="mojaz-03.html">')
assert m > 0
mz = mz[:m] + mcard + mz[m:]
write('mojaz.html', mz)

# ---------- version.json ----------
v = json.loads(read('version.json'))
v['build'] = int(v.get('build', 0)) + 1
v['version'] = '1.%d' % v['build']
v['updated_at'] = '2026-12-31T15:05:00'
v['updated_ar'] = '٣١ ديسمبر ٢٠٢٦ · ٣:٠٥ م'
v['issues'] = [x for x in v['issues'] if x['issue'] != 9] + [{'issue': 9, 'pdf_viewer_url': 'pdf-09.html'}]
v['issues'].sort(key=lambda x: x['issue'])
write('version.json', json.dumps(v, ensure_ascii=False, indent=1))

# ---------- sw.js ----------
sw = read('sw.js')
_m = re.search(r"const C='logos-v(\d+)';", sw)
sw = re.sub(r"const C='logos-v\d+';", "const C='logos-v%d';" % (int(_m.group(1)) + 1 if _m else 1), sw)
add = ",'issue-09.html','read-09.html','slides-09.html','pdf-09.html','assets/covers/cover-09.jpg','assets/issues/logos-09.pdf','issues/issue-09-script.txt'"
sw = sw.replace("'issues/issue-07-sync.json']", "'issues/issue-07-sync.json'" + add + "]")
write('sw.js', sw)
print('done')
