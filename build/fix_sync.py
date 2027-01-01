# -*- coding: utf-8 -*-
"""يضمن أن كل ملف سينك فيه start/end لكل قسم، ويطابق عدد الكلمات مع spans الصفحة."""
import json, io, re, glob, os

for sp in sorted(glob.glob('issues/issue-*-sync.json')):
    d = json.load(io.open(sp, encoding='utf-8'))
    num = re.search(r'issue-(\d+)-sync', sp).group(1)
    page = 'read-%s.html' % num
    html = io.open(page, encoding='utf-8').read() if os.path.exists(page) else ''
    ch = 0
    for g in d['segments']:
        w = g.get('words') or []
        if 'start' not in g or 'end' not in g:
            g['start'] = w[0]['s'] if w else 0
            g['end'] = w[-1]['e'] if w else 0
            ch += 1
        g.setdefault('id', 's%d' % d['segments'].index(g))
    # مطابقة عدد الكلمات مع spans القسم
    bad = []
    for g in d['segments']:
        if not html:
            break
        m = re.search(r'<section class="seg[^"]*" id="%s".*?</section>' % g['id'], html, re.S)
        if not m:
            continue
        words = [x for x in re.findall(r'<span class="w"[^>]*>(.*?)</span>', m.group(0), re.S)
                 if re.sub('<[^>]+>', '', x).strip()]
        if len(words) != len(g.get('words') or []):
            bad.append((g['id'], len(words), len(g.get('words') or [])))
    io.open(sp, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=0))
    print(sp, 'أقسام', len(d['segments']), 'مُضاف start/end', ch, 'اختلاف كلمات', bad[:4], len(bad))

# ---- إعادة توقيت الأقسام التي اختلف فيها عدد الكلمات (من spans الصفحة) ----
PAUSE = set('،.:؛؟!…')
for num in ('06', '07'):
    sp = 'issues/issue-%s-sync.json' % num
    page = 'read-%s.html' % num
    d = json.load(io.open(sp, encoding='utf-8'))
    html = io.open(page, encoding='utf-8').read()
    fixed = 0
    for g in d['segments']:
        m = re.search(r'<section class="seg[^"]*" id="%s".*?</section>' % g['id'], html, re.S)
        if not m:
            continue
        words = [re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', x)).strip()
                 for x in re.findall(r'<span class="w"[^>]*>(.*?)</span>', m.group(0), re.S)]
        words = [w for w in words if w]
        if len(words) == len(g.get('words') or []):
            continue
        t0, t1 = g['start'], g['end']
        wts = [max(len(w), 2) + (1.6 if w[-1] in PAUSE else 0) for w in words]
        tot = sum(wts) or 1
        span = t1 - t0
        cur = t0
        out = []
        for w, wt in zip(words, wts):
            dd = span * wt / tot
            out.append({'w': w, 's': round(cur, 2), 'e': round(cur + dd, 2)})
            cur += dd
        g['words'] = out
        fixed += 1
    io.open(sp, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=0))
    print('إعادة توقيت', num, 'أقسام', fixed)
