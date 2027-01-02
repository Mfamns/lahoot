# -*- coding: utf-8 -*-
"""يعيد توزيع توقيت كلمات سينك العدد ٩ على سبانات الصفحة بعد تصحيح الملحق."""
import io, json, re

sp = 'issues/issue-09-sync.json'
html = io.open('read-09.html', encoding='utf-8').read()
d = json.load(io.open(sp, encoding='utf-8'))
changed = []
for g in d['segments']:
    m = re.search(r'<section class="seg[^"]*" id="%s".*?</section>' % g['id'], html, re.S)
    if not m:
        continue
    words = [re.sub('<[^>]+>', '', x).strip() for x in
             re.findall(r'<span class="w"[^>]*>(.*?)</span>', m.group(0), re.S)]
    words = [w for w in words if w]
    old = g.get('words') or []
    if len(words) == len(old) and old:
        continue
    s0, s1 = g.get('start'), g.get('end')
    if not s0 or not s1:
        continue
    total = sum(max(len(w), 1) for w in words)
    t = s0
    new = []
    for w in words:
        dur = (s1 - s0) * max(len(w), 1) / total
        new.append({'w': w, 's': round(t, 2), 'e': round(t + dur, 2)})
        t += dur
    changed.append((g['id'], len(old), len(words)))
    g['words'] = new
json.dump(d, io.open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('أقسام اتغيّر عدد كلماتها:', changed)
