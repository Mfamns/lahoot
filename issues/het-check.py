#!/usr/bin/env python3
"""فحص علامة الرفض في ملحق لُوجُوس: النص الحرفي + العدد + تطابق الفهرس."""
import re, sys, os
T = 'مرفوض من العقيدة القبطية الأرثوذكسية'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
bad = 0
for i in ('01', '02', '03'):
    f = 'read-%s.html' % i
    if not os.path.exists(f):
        print(f, 'MISSING'); bad += 1; continue
    s = open(f, encoding='utf-8').read()
    banners = [b.strip() for b in re.findall(r'<div class="rej"><span class="x">✕</span>([^<]*)</div>', s)]
    wrong = [b for b in banners if b != T]
    het = len(re.findall(r'class="seg het"', s))
    rejx = len(re.findall(r'class="rejx"', s))
    ok = (len(banners) == het == rejx) and not wrong
    print('%s  banners=%d het=%d rejx=%d wrong_text=%d  %s' % (i, len(banners), het, rejx, len(wrong), 'OK' if ok else 'FAIL'))
    for w in wrong:
        print('   wrong:', repr(w))
    if not ok:
        bad += 1
sys.exit(1 if bad else 0)
