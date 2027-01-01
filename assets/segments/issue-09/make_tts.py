# -*- coding: utf-8 -*-
"""إخراج ملفات التسجيل للعدد ٩: مقاطع (TSV) + نطق المصطلحات (TSV)."""
import io, re, sys
sys.path.insert(0,'build')
from gen_base9 import SEGS

AR_DIGITS = '٠١٢٣٤٥٦٧٨٩'

def clean(t):
    for _ in range(4):
        t = re.sub(r'\([^()]*\)', ' ', t)    # حذف المراجع بين الأقواس (متداخلة)
    t = re.sub(r'\[[^\]]*\]', ' ', t)         # حذف أي أقواس مربعة
    t = re.sub(r'[A-Za-z][A-Za-z\s\.\-,]*', ' ', t)  # حذف اللاتيني
    t = re.sub(r'[%s0-9]+' % AR_DIGITS, ' ', t)      # حذف الأرقام
    t = t.replace('«','').replace('»','').replace('"','')
    t = re.sub(r'\.{2,}', ' ', t)
    t = t.replace('—',' ').replace('-',' ').replace('؛','،')
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r'^[)\]،\s]+', '', t)
    t = re.sub(r'[)\]،\s]+$', '', t)
    t = re.sub(r'\s([،.؟!:])', r'\1', t)
    return t

def sentences(t):
    parts = []
    for chunk in re.split(r'(?<=[.؟!])\s+', t):
        if len(chunk) > 320:
            parts += re.split(r'(?<=[،])\s+', chunk)
        else:
            parts.append(chunk)
    return [p.strip() for p in parts if len(p.strip()) > 1]

rows = []
for i, s in enumerate(SEGS):
    if s['heading'].startswith('مَصَادِرُ المَلْحَق'): continue
    texts = []
    for b in s['blocks']:
        if b[0] == 'say': texts.append(b[2])
        elif b[0] == 'verse': texts.append(b[1])
        else: texts.append(b[1])
    for t in texts:
        for sent in sentences(clean(t)):
            rows.append((s['heading'], sent))

out = ['# ملف مقاطع التسجيل — العدد التاسع — لوجوس', '# الأعمدة: اسم الملف\tالقسم\tالنص المشكّل']
for n, (head, sent) in enumerate(rows, 1):
    out.append('logos09-%03d.wav\t%s\t%s' % (n, head, sent))
io.open('/tmp/lahoot/build/segments9.tsv','w',encoding='utf-8').write('\n'.join(out)+'\n')
io.open('/downloads/logos09-segments.tsv','w',encoding='utf-8').write('\n'.join(out)+'\n')
print('segments rows', len(rows), 'sections', len(SEGS))

PRON = [
 ('التَّجَسُّد','ات تَ جَس سُد'),
 ('الاتِّحَادُ الأَقْنُومِيّ','الِات تِ حَا دُل أَق نُو مِي'),
 ('أَقْنُوم','أَق نُوم'),
 ('طَبِيعَة','طَ بِي عَة'),
 ('نَاسُوت','نَا سُوت'),
 ('لَاهُوت','لَا هُوت'),
 ('التَّفْرِيغُ الكِينُوسِيسِيّ','ات تَف رِيغ — كِي نُو سِيس'),
 ('الفِدَاء','ال فِ دَاء'),
 ('البَتُولِيَّةُ الدَّائِمَة','ال بَ تُو لِي يَةُد دَا ئِ مَة'),
 ('وَالِدَةُ الإِلَه','وَا لِ دَتُل إِلَه'),
 ('ثِيُوطُوكُوس','ثِيُو طُو كُوس'),
 ('مَجْمَعُ نِيقِيَة','مَج مَعُ نِي قِيَة'),
 ('مَجْمَعُ القُسْطَنْطِينِيَّة','مَج مَعُ ل قُس طَن طِي نِي يَة'),
 ('مَجْمَعُ أَفَسُس','مَج مَعُ أَ فَ سُس'),
 ('مَجْمَعُ خَلْقِيدُونِيَّة','مَج مَعُ خَل قِي دُو نِي يَة'),
 ('نِسْطُور','نِس طُور'),
 ('نِسْطُورِيَّة','نِس طُو رِي يَة'),
 ('آرِيُوس','آ رِي يُوس'),
 ('أُوطَاخِيَّة','أُو طَا خِي يَة'),
 ('أَبُولِينَارْيُوس','أَ بُو لِي نَار يُوس'),
 ('الدُّوكِيتِيَّة','دُو كِي تِي يَة'),
 ('القِدِّيسُ أَثْنَاسِيُوس','أَث نَا سِي يُوس'),
 ('القِدِّيسُ كِيرِلُّس','كِي رِل لُس'),
 ('غِرِيغُورِيُوسُ النَّزِيَانْزِيّ','غِرِي غُو رِي يُوسُ ن نَزِيَان زِي'),
 ('إِغْنَاطِيُوسُ الأَنْطَاكِيّ','إِغ نَا طِي يُوسُ ل أَن طَا كِي'),
 ('كِلِيدُونْيُوس','كِلِي دُون يُوس'),
 ('بَيْتَ لَحْمِ أَفْرَاتَة','بَي تَ لَح مِ أَف رَا تَة'),
 ('عِمَّانُوئِيل','عِم مَا نُو ئِيل'),
 ('الإِفْخَارِسْتِيَا','إِف خَا رِس تِيَا'),
 ('الاعْتِرَافُ الأَغْسْبُورْغِيّ','ال أَغ س بُور غِي'),
 ('صُكُوكُ الغُفْرَان','صُ كُوكُ ل غُف رَان'),
]
p = ['# ملف نطق المصطلحات وأسماء الآباء — العدد التاسع', '# الأعمدة: المصطلح\tالنطق']
for a,b in PRON: p.append('%s\t%s' % (a,b))
io.open('/tmp/lahoot/build/pron9.tsv','w',encoding='utf-8').write('\n'.join(p)+'\n')
io.open('/downloads/logos09-pronunciation.tsv','w',encoding='utf-8').write('\n'.join(p)+'\n')
print('pron rows', len(PRON))
