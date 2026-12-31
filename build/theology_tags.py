# -*- coding: utf-8 -*-
"""وسم كل موضوع في أعداد لُوجُوس ١–٨ بنوع اللاهوت (تصنيف السلسلة الثابت)."""
import io, json, os, re, sys

ROOT = '/tmp/lahoot'
from theology import TYPES, LABEL, HASH, CLASS

def rd(p):
    return io.open(os.path.join(ROOT, p), encoding='utf-8').read()

def wr(p, t):
    io.open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)
    print('wrote', p, len(t))

def types_for(issue, i):
    v = CLASS[issue][i]
    out = [x for x in v.split(',') if x]
    for t in out:
        assert t in TYPES, (issue, i, t)
    return out

# ---------- ١) ملف التصنيف الثابت ----------
tax = {'site': 'لوجوس',
       'note': 'أنواع اللاهوت المعتمدة في السلسلة — نفس تصنيف issues/index.json (categories/tag_labels)',
       'types': [{'id': t, 'label': LABEL[t], 'hashtag': HASH[t]} for t in TYPES]}
wr('issues/theology-types.json', json.dumps(tax, ensure_ascii=False, indent=1))

# ---------- ٢) index.json ----------
d = json.loads(rd('issues/index.json'))
d['theology_types'] = [t['label'] for t in tax['types']]
for it in d['issues']:
    segs = it.get('segments') or []
    n = it['issue']
    assert len(CLASS[n]) == len(segs), (n, len(CLASS[n]), len(segs))
    union = []
    for i, s in enumerate(segs):
        tt = types_for(n, i)
        s['tags'] = tt
        s['theology'] = tt
        for x in tt:
            if x not in union:
                union.append(x)
    it['tags'] = union
    it['categories'] = union
wr('issues/index.json', json.dumps(d, ensure_ascii=False, indent=1))

# ---------- ٣) tags.json + search-index.json ----------
tags = json.loads(rd('tags.json'))
by = {}
for e in tags:
    by[(e['issue'], e['seg'])] = e
for it in d['issues']:
    for i, s in enumerate(it['segments']):
        k = (it['issue'], i)
        if k in by:
            by[k]['theology'] = s['theology']
        else:
            tags.append({'issue': it['issue'], 'seg': i, 'heading': s['heading'], 'tags': [], 'theology': s['theology']})
wr('tags.json', json.dumps(tags, ensure_ascii=False, indent=0))

si = json.loads(rd('search-index.json'))
sby = {}
for e in si:
    sby[(e['issue'], e['seg'])] = e
for it in d['issues']:
    for i, s in enumerate(it['segments']):
        e = sby.get((it['issue'], i))
        if e is not None:
            e['theology'] = s['theology']
wr('search-index.json', json.dumps(si, ensure_ascii=False, indent=0))

# ---------- ٤) شارة النوع في صفحات القراءة ١–٨ ----------
def chip(tt):
    return ('<div class="thchip">' + ''.join('<span>%s</span>' % LABEL[t] for t in tt) + '</div>')

for it in d['issues']:
    n = it['issue']
    p = 'read-%02d.html' % n
    s = rd(p)
    if 'class="thchip"' in s:
        s = re.sub(r'<div class="thchip">.*?</div>', '', s, flags=re.S)
    for i, seg in enumerate(it['segments']):
        sid = 'id="s%d"' % i
        k = s.find(sid)
        assert k > 0, (p, sid)
        # موضع نهاية h2 داخل هذا القسم
        h2end = s.find('</h2>', k)
        assert h2end > 0, (p, sid)
        ins = h2end + len('</h2>')
        s = s[:ins] + chip(seg['theology']) + s[ins:]
    wr(p, s)

# ---------- ٥) CSS ----------
css = rd('styles.css')
rule = ('.thchip{display:flex;flex-wrap:wrap;gap:6px;margin:2px 0 12px}'
        '.thchip span{font-family:\'KufiAr\',sans-serif;font-size:11px;line-height:1.6;padding:3px 10px;border-radius:999px;'
        'background:rgba(75,63,207,.10);border:1px solid rgba(75,63,207,.30);color:#3B2FA8;white-space:nowrap}'
        'body.lg-dark .thchip span,body.lg-church .thchip span{background:rgba(216,166,58,.12);border-color:rgba(216,166,58,.38);color:#E9C877}'
        '@media print{.thchip span{border:.3mm solid #7A1F3B;color:#7A1F3B;background:#FBF4E4}}\n')
if '.thchip{' not in css:
    css = css + '\n' + rule
    wr('styles.css', css)
print('DONE')
