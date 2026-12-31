# -*- coding: utf-8 -*-
"""مولّد صفحات العدد الثامن من لُوجُوس."""
import io, os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seg_a, seg_b, seg_c, seg_d, seg_e, meta
from theology import LABEL as THLABEL, CLASS as THCLASS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ISSUE = meta.ISSUE
SEGS = seg_a.SEGS + seg_b.SEGS + seg_c.SEGS + seg_d.SEGS
# قسم «ماذا يتغير» + نقاطه + المصطلحات بعد آخر موضوع عادي (قبل سؤال الشباب)
_k = [i for i, x in enumerate(SEGS) if 'سُؤَالٌ مِنَ الشَّبَاب' in x['heading']][0]
SEGS = SEGS[:_k] + seg_e.SEGS + SEGS[_k:]
for _s in SEGS:
    if _s['heading'] == 'آيَةُ العَدَدِ وَقَوْلٌ مِنَ الآبَاء':
        _s['heading'] = 'قَوْلٌ مِنَ الآبَاءِ'

for i, s in enumerate(SEGS):
    s['id'] = 's%d' % i

def read(p):
    return io.open(os.path.join(ROOT, p), encoding='utf-8').read()

def write(p, txt):
    io.open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(txt)
    print('wrote', p, len(txt))

def ar(n):
    return str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

def W(txt, start=0):
    """يلفّ كل كلمة في span"""
    out = []
    n = start
    for w in txt.split(' '):
        if w == '':
            continue
        out.append('<span class="w" data-w="%d">%s</span>' % (n, w))
        n += 1
    return ' '.join(out), n

# ---------- محتوى صفحة القراءة ----------
def read_section(s, i):
    cls = 'seg het' if s.get('het') else 'seg'
    h = ['<section class="%s" id="%s" data-i="%d"><h2>%s</h2>' % (cls, s['id'], i, s['heading'])]
    if s.get('het'):
        h.append('<div class="rej"><span class="x">✕</span> مرفوض من العقيدة القبطية الأرثوذكسية</div>')
    for b in s['blocks']:
        if b[0] == 'p':
            t, _ = W(b[1]); h.append('<p>%s</p>' % t)
        elif b[0] == 'say':
            t, _ = W(b[2]); h.append('<div class="say"><div class="spk">%s</div><p>%s</p></div>' % (b[1], t))
        elif b[0] == 'verse':
            t, _ = W(b[1] + ' — ' + b[2]); h.append('<blockquote>%s</blockquote>' % t)
        elif b[0] == 'fb':
            t, _ = W(b[1]); h.append('<blockquote class="fb">%s</blockquote><p class="src">— %s</p>' % (t, b[2]))
    h.append('</section>')
    return ''.join(h)

# ---------- محتوى صفحة الطباعة (flow) ----------
def print_block(b):
    if b[0] == 'p':
        return '<p>%s</p>' % b[1]
    if b[0] == 'say':
        return '<div class="say"><div class="spk">%s</div><p>%s</p></div>' % (b[1], b[2])
    if b[0] == 'verse':
        return '<blockquote class="verse">%s <span class="src">— %s</span></blockquote>' % (b[1], b[2])
    if b[0] == 'fb':
        return '<div class="fb"><p>%s</p><div class="src">— %s</div></div>' % (b[1], b[2])
    return ''

def thchip(issue, i, printmode=True):
    tt = [x for x in THCLASS[issue][i].split(',') if x]
    if printmode:
        st = "display:flex;flex-wrap:wrap;gap:2mm;margin:-1mm 0 3mm;font-family:'KufiAr',sans-serif;font-size:8pt;color:#7A1F3B"
        sp = 'border:.3mm solid #D8A63A;border-radius:6mm;padding:.6mm 2.2mm;background:#FBF4E4'
    else:
        st = 'display:flex;flex-wrap:wrap;gap:6px;margin:2px 0 12px'
        sp = "font-family:'KufiAr',sans-serif;font-size:11px;padding:3px 10px;border-radius:999px;background:rgba(75,63,207,.10);border:1px solid rgba(75,63,207,.30);color:#3B2FA8"
    return '<div style="%s">%s</div>' % (st, ''.join('<span style="%s">%s</span>' % (sp, THLABEL[t]) for t in tt))

def print_flow():
    out = []
    for i, s in enumerate(SEGS):
        cls = ' class="heth"' if s.get('het') else ' class=""'
        out.append('<div class="secmark" data-sec="%d"></div><h2%s>%s</h2>' % (i, cls, s['heading']))
        out.append(thchip(8, i))
        if s.get('het'):
            out.append('<div class="rej"><span class="x">✕</span> مرفوض من العقيدة القبطية الأرثوذكسية</div>')
        out.extend(print_block(b) for b in s['blocks'])
    # صفحة المصادر
    out.append('<div class="secmark" data-sec="S"></div><div class="src"><h2>المَصَادِرُ</h2><div class="grid">')
    for k, (title, host, url) in enumerate(meta.SOURCES, 1):
        out.append('<div class="it"><div class="ttl"><span class="num">%s</span><span>%s</span></div><a href="%s">%s</a></div>'
                   % (ar(k), title, url.replace('&', '&amp;'), url.replace('&', '&amp;')))
    out.append('</div></div>')
    return ''.join(out)

# ---------- script.txt ----------
def script_txt():
    lines = [ISSUE['number_ar'] + ' — ' + ISSUE['title'], ISSUE['date_ar'], '']
    for s in SEGS:
        lines.append('## ' + s['heading'])
        for b in s['blocks']:
            if b[0] == 'p':
                lines.append(b[1])
            elif b[0] == 'say':
                lines.append('[' + b[1] + '] ' + b[2])
            elif b[0] == 'verse':
                lines.append(b[1] + ' — ' + b[2])
            elif b[0] == 'fb':
                lines.append(b[1] + ' — ' + b[2])
        lines.append('')
    lines.append('## المَصَادِرُ')
    for k, (title, host, url) in enumerate(meta.SOURCES, 1):
        lines.append('%s. %s — %s' % (ar(k), title, url))
    return '\n'.join(lines) + '\n'
