# -*- coding: utf-8 -*-
"""ينقل علامات ✕/✓ من تحت العناوين لمكانها الصح: قبل الفقرة اللي بتسمّي التعليم المرفوض/المتفق عليه.
من غير أي تغيير في النص. الأقسام: مقدمة الملحق ورأي كنيستنا من غير أي علامة."""
import io, re, sys, glob

REJ = '<div class="rej"><span class="rejx">✕</span>مرفوض من العقيدة القبطية الأرثوذكسية</div>'
AGREE = re.compile(r'<div class="agreed"><span class="okx">✓</span>.*?</div>', re.S)
def plain(h): return re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h))

def fix(n):
    f = 'read-%02d.html' % n
    s = io.open(f, encoding='utf-8').read()
    secs = list(re.finditer(r'<section class="seg[^"]*" id="s\d+"[^>]*>.*?</section>', s, re.S))
    start = None
    for i, m in enumerate(secs):
        if 'مُقَدِّمَةُ المَلْحَق' in plain(m.group(0)):
            start = i; break
    if start is None:
        return 'مفيش ملحق'
    moved = 0; removed = 0
    out = []; pos = 0
    for i, m in enumerate(secs):
        if i < start:
            continue
        sec = m.group(0)
        h = plain(re.search(r'<h2>(.*?)</h2>', sec, re.S).group(1)) if '<h2>' in sec else ''
        if 'مَصَادِرُ المَلْحَق' in h:
            break
        newsec = sec
        has_rej = 'class="rej"' in sec
        has_ok = 'class="agreed"' in sec
        # ١) شيل العلامات الملزوقة بعد العنوان
        newsec = re.sub(r'(</h2>\s*(?:<div class="thchip">.*?</div>)?\s*)(?:<div class="(?:rej|agreed)">.*?</div>)',
                        r'\1', newsec, flags=re.S)
        is_intro = 'مُقَدِّمَةُ المَلْحَق' in h
        is_ours = 'رَأْيُ الكَنِيسَةِ القِبْطِيَّة' in h
        if is_intro or is_ours:
            # ممنوع أي علامة هنا
            if has_rej or has_ok:
                newsec = re.sub(r'<div class="(?:rej|agreed)">.*?</div>', '', newsec, flags=re.S)
                removed += 1
        else:
            paras = list(re.finditer(r'<p[^>]*>.*?</p>', newsec, re.S))
            if paras:
                def tx(p): return plain(p.group(0))
                if has_rej:
                    tgt = next((p for p in paras if re.search(r'نَرْفُض|نَخْتَلِف|لَا نُقِرّ|لَا نُقِرُّ', tx(p))), None)
                    if tgt:
                        newsec = newsec[:tgt.start()] + REJ + newsec[tgt.start():]
                        moved += 1
                if has_ok:
                    tgt = next((p for p in paras if 'نَتَّفِقُ' in tx(p)), None)
                    if tgt:
                        ok = AGREE.search(sec)
                        if ok:
                            newsec = newsec[:tgt.start()] + ok.group(0) + newsec[tgt.start():]
                            moved += 1
        out.append((m.start(), m.end(), newsec))
    if not out:
        return 'مفيش أقسام'
    ns = s
    for st, en, newsec in reversed(out):
        ns = ns[:st] + newsec + ns[en:]
    if ns != s:
        io.open(f, 'w', encoding='utf-8').write(ns)
    return f'نُقلت {moved} · اتشالت {removed}'

if __name__ == '__main__':
    for n in ([int(a) for a in sys.argv[1:]] or range(1, 9)):
        print(n, fix(n))
