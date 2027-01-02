# -*- coding: utf-8 -*-
"""ينقل ملحق العدد ٩ المصحّح من read-09 إلى print-09 (نفس الوسوم، من غير سبانات الكلمات)."""
import io, re

rd = io.open('/tmp/lahoot/read-09.html', encoding='utf-8').read()
pr = io.open('/tmp/lahoot/print-09.html', encoding='utf-8').read()

TITLES = ['١. مُقَدِّمَةُ المَلْحَق',
          '٢. رَأْيُ الكَنِيسَةِ القِبْطِيَّةِ الأُرْثُوذُكْسِيَّة',
          '٣. الكَنِيسَةُ الكَاثُولِيكِيَّة: الاتِّحَادُ الأَقْنُومِيّ',
          '٤. الإِنْجِيلِيَّةُ وَاللُّوثِرِيَّة: التَّجَسُّدُ وَالتَّبْرِير',
          '٥. خُلَاصَةٌ أُرْثُوذُكْسِيَّة']
SIDS = ['s25', 's26', 's27', 's28', 's29']

def section(sid):
    m = re.search(r'<section class="seg[^"]*" id="%s"[^>]*>(.*?)</section>' % sid, rd, re.S)
    return m.group(1)

def to_print(inner):
    inner = re.sub(r'<h2>.*?</h2>', '', inner, flags=re.S)
    inner = re.sub(r'<div class="thchip">.*?</div>', '', inner, flags=re.S)
    inner = re.sub(r'<span class="w"[^>]*>(.*?)</span>', r'\1', inner, flags=re.S)
    return inner

# مواضع عناوين الملحق في print (بعد منطقة الـflow، مش فهرس المحتويات)
first = pr.find(TITLES[0], pr.find('id="flow"'))
pos = []
for t in TITLES:
    i = pr.find(t, first - 500)
    pos.append(i)
assert all(p > 0 for p in pos), pos
assert pos == sorted(pos), pos
# نهاية كل قسم = بداية القسم اللي بعده، وآخر قسم = قبل عنوان مصادر الملحق
endpos = pos[1:] + [pr.find('مَصَادِرُ المَلْحَق', pos[-1])]
new = pr
for i in range(4, -1, -1):
    seg_start = pos[i]
    h2end = new.find('</h2>', seg_start) + 5
    chip = re.search(r'<div style="display:flex;[^>]*>.*?</div>', new[h2end:h2end+800], re.S)
    body_start = h2end + (chip.end() if chip else 0)
    nxt = new.find('<div class="secmark"', body_start)
    body_end = nxt if nxt > 0 else endpos[i]
    new = new[:body_start] + to_print(section(SIDS[i])) + new[body_end:]

css = """<style id="appxfix">.rej{font-family:'KufiAr',sans-serif;font-size:9pt;color:#B3261E;border:.3mm solid #B3261E;border-radius:2mm;padding:1mm 2.5mm;margin:1.5mm 0;display:inline-block}
.rej .rejx{font-weight:700;margin-inline-end:1.5mm}
.agreed{font-family:'KufiAr',sans-serif;font-size:9pt;color:#1B6E3C;border:.3mm solid #1B6E3C;border-radius:2mm;padding:1mm 2.5mm;margin:1.5mm 0;display:inline-block}
.agreed .okx{font-weight:700;margin-inline-end:1.5mm}
p.rejwhy{background:#FBF4E4;border-inline-start:.8mm solid #B3261E;padding:1.2mm 2.5mm;margin:1.2mm 0 2.5mm}
span.rejm{border-bottom:.35mm solid #C62828;padding-bottom:.2mm}</style>"""
if 'id="appxfix"' not in new:
    new = new.replace('</head>', css + '</head>', 1)
io.open('/tmp/lahoot/print-09.html', 'w', encoding='utf-8').write(new)
print('print-09 محدّث | rej:', new.count('class="rej"'), '| agreed:', new.count('class="agreed"'), '| rejm:', new.count('class="rejm"'))
