# -*- coding: utf-8 -*-
"""المرحلة ١: تنضيف علامات الملحق في ٠١–٠٨ — شيل أي ✕/✓ مش على تعبير مرفوض/متفق عليه بالظبط.
مفيش علامة تحت عنوان، ولا في المقدمة، ولا في قسم رأي كنيستنا، ولا تحت فقرة اتفاق. النص ما بيتغيّرش."""
import io, re, sys

def plain(h): return re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h))

def clean(n):
    f = 'read-%02d.html' % n
    s = io.open(f, encoding='utf-8').read()
    secs = list(re.finditer(r'<section class="seg[^"]*" id="s\d+"[^>]*>.*?</section>', s, re.S))
    start = None
    for i, m in enumerate(secs):
        if 'مُقَدِّمَةُ المَلْحَق' in plain(m.group(0)):
            start = i; break
    if start is None:
        return 'مفيش ملحق', 0
    removed = 0
    repl = []
    for m in secs[start:]:
        sec = m.group(0)
        h = plain(re.search(r'<h2>(.*?)</h2>', sec, re.S).group(1)) if '<h2>' in sec else ''
        if 'مَصَادِرُ المَلْحَق' in h:
            break
        new = sec
        is_intro = 'مُقَدِّمَةُ المَلْحَق' in h
        is_ours = 'رَأْيُ الكَنِيسَةِ القِبْطِيَّة' in h
        # ١) أي علامة ملزوقة بعد العنوان أو بعد شريط الأنواع
        new, k = re.subn(r'(</h2>\s*(?:<div class="thchip">.*?</div>)?\s*)<div class="(?:rej|agreed)">.*?</div>', r'\1', new, flags=re.S)
        removed += k
        if is_intro or is_ours:
            new, k = re.subn(r'<div class="(?:rej|agreed)">.*?</div>', '', new, flags=re.S)
            removed += k
        else:
            # ٢) ✕ قبل فقرة اتفاق = غلط
            for mk in list(re.finditer(r'<div class="rej">.*?</div>', new, re.S)):
                before = new[:mk.start()]
                pv = re.findall(r'<p[^>]*>(.*?)</p>', before, re.S)
                if pv and re.search(r'نَتَّفِقُ|نُقِرُّهُ كَمَا هُوَ', plain(pv[-1])):
                    new = new.replace(mk.group(0), '', 1); removed += 1
            # ٣) ✓ قبل فقرة اختلاف = غلط
            for mk in list(re.finditer(r'<div class="agreed">.*?</div>', new, re.S)):
                before = new[:mk.start()]
                pv = re.findall(r'<p[^>]*>(.*?)</p>', before, re.S)
                nxt = re.search(r'<p[^>]*>(.*?)</p>', new[mk.end():], re.S)
                if (pv and re.search(r'نَخْتَلِفُ|نَرْفُض', plain(pv[-1]))) or (nxt and re.search(r'نَخْتَلِفُ|نَرْفُض', plain(nxt.group(1)))):
                    new = new.replace(mk.group(0), '', 1); removed += 1
        if new != sec:
            repl.append((m.start(), m.end(), new))
    ns = s
    for st, en, new in reversed(repl):
        ns = ns[:st] + new + ns[en:]
    if ns != s:
        io.open(f, 'w', encoding='utf-8').write(ns)
    return 'اتشالت %d' % removed, removed

if __name__ == '__main__':
    for n in ([int(a) for a in sys.argv[1:]] or range(1, 9)):
        print(n, clean(n)[0])
