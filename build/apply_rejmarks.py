# -*- coding: utf-8 -*-
"""علامات الرأي في الملحق — نسخة ٣ (بعد غلط ٢ يناير: العلامة كانت بتتحقن بعد عنوان القسم).

قواعد النسخة دي:
  • مفيش أي علامة جوه قسم «مقدمة الملحق» ولا جوه قسم «رأي الكنيسة القبطية الأرثوذكسية».
  • مفيش أي علامة ملزوقة بعد عنوان (h2) — العلامة تتحط قبل الفقرة اللي بتسمّي التعليم المرفوض نفسه.
  • ✕ قبل الفقرة اللي فيها «نَرْفُض» أو «نَخْتَلِف» أو «لَا نُقِرّ»، و✓ قبل الفقرة اللي فيها «نَتَّفِقُ».
  • النص العقيدي ما بيتغيّرش هنا خالص؛ لو مفيش فقرة مناسبة، مفيش علامة.
تحذير من التشغيل الأعمى على ٠١–٠٨ (٢ يناير): السكربت ده بيشيل العلامات القديمة وبيرجّعها
بس لو لقى فقرة فيها «نَرْفُض» أو «نَخْتَلِف» أو «لَا نُقِرّ». في أعداد مفيش فيها الفقرة دي،
النتيجة إن العلامة تتشال وما تترجعش. عشان كده ٠١–٠٨ محتاجة نفس إعادة الكتابة اليدوية
اللي عملناها في read-09 (build/appendix09_v2.py) قبل تشغيل السكربت ده عليها.
"""
import io, os, re, sys

ROOT = '/tmp/lahoot'
REJ = '<div class="rej"><span class="rejx">✕</span>مرفوض من العقيدة القبطية الأرثوذكسية</div>'
def OK(with88, with89):
    y = ''
    if with88: y += ' — اتِّفَاقِيَّةُ ١٩٨٨ مَعَ الكَاثُولِيك'
    if with89: y += ' — اتِّفَاقِيَّةُ ١٩٨٩ مَعَ الأُرْثُوذُكْسِ الشَّرْقِيِّين'
    return '<div class="agreed"><span class="okx">✓</span>متفق عليه%s</div>' % y

def plain(h): return re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h))

INTRO = 'مُقَدِّمَةُ المَلْحَق'
OURS = 'رَأْيُ الكَنِيسَةِ القِبْطِيَّةِ الأُرْثُوذُكْسِيَّة'

def fix(n):
    f = 'read-%02d.html' % n
    p = os.path.join(ROOT, f)
    if not os.path.exists(p):
        return {}
    s = io.open(p, encoding='utf-8').read()
    # ١) نشيل أي علامة متكررة أو ملزوقة بعد عنوان
    s = re.sub(r'(</h2>\s*)<div class="(rej|agreed)">.*?</div>', r'\1', s, flags=re.S)
    s = re.sub(r'<div class="(rej|agreed)"><span class="(rejx|okx)">[^<]*</span>[^<]*</div>', '', s)
    added = {'rej': 0, 'agreed': 0}
    out = []
    pos = 0
    for m in re.finditer(r'<section class="seg[^"]*"[^>]*>.*?</section>', s, re.S):
        out.append(s[pos:m.start()])
        sec = m.group(0)
        head = plain(re.search(r'<h2>(.*?)</h2>', sec, re.S).group(1)) if re.search(r'<h2>', sec) else ''
        if INTRO in head or OURS in head:
            out.append(sec); pos = m.end(); continue
        paras = list(re.finditer(r'<p(?![^>]*rejwhy)[^>]*>.*?</p>', sec, re.S))
        if not paras:
            out.append(sec); pos = m.end(); continue
        def txt(x): return plain(x.group(0))
        rej_p = next((x for x in paras if re.search(r'نَرْفُض|نَخْتَلِف|لَا نُقِرّ|لَا نُقِرُّ', txt(x))), None)
        agr_p = next((x for x in paras if 'نَتَّفِقُ' in txt(x)), None)
        body = sec
        # نبدأ من الآخر عشان المواضع ما تتزحلقش
        for kind, para in sorted([('rej', rej_p), ('agreed', agr_p)], key=lambda t: -(t[1].start() if t[1] else 0)):
            if not para:
                continue
            body = body[:para.start()] + (REJ if kind == 'rej' else OK('كَاثُولِيك' in plain(sec), 'أُرْثُوذُكْس' in plain(sec) and 'شَرْقِي' in plain(sec))) + body[para.start():]
            added[kind] += 1
        out.append(body); pos = m.end()
    out.append(s[pos:])
    ns = ''.join(out)
    if ns != s:
        io.open(p, 'w', encoding='utf-8').write(ns)
    return added

if __name__ == '__main__':
    args = sys.argv[1:]
    ns = list(range(1, 10)) if (not args or args[0] == '--all') else [int(a) for a in args]
    for n in ns:
        print(n, fix(n))
