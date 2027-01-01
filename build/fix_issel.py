# -*- coding: utf-8 -*-
"""يوحّد القائمة المنسدلة «issel» في كل صفحات الموقع: اختيارات كل الأعداد + سكربت يبنيها من issues/index.json."""
import io, json, os, re, glob

ROOT = '/tmp/lahoot'
d = json.load(io.open(os.path.join(ROOT, 'issues/index.json'), encoding='utf-8'))
iss = sorted(d['issues'], key=lambda x: x['issue'])
SCRIPT = '<script src="assets/issel.js" defer></script>'

def opts(selected):
    out = []
    for it in iss:
        v = it.get('text_url') or 'read-%02d.html' % it['issue']
        sel = ' selected' if v == selected else ''
        out.append('<option value="%s"%s>%s</option>' % (v, sel, it.get('number_ar') or 'العَدَدُ %d' % it['issue']))
    return ''.join(out)

def cur_for(fn):
    m = re.match(r'(?:read|issue|mojaz|pdf)-(\d+)\.html$', fn)
    if m:
        return 'read-%s.html' % m.group(1)
    return None

changed = 0
for path in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
    fn = os.path.basename(path)
    s = io.open(path, encoding='utf-8').read()
    if 'id="issel"' not in s:
        continue
    m = re.search(r'<select id="issel"[^>]*>.*?</select>', s, re.S)
    if not m:
        continue
    block = m.group(0)
    sel_now = re.search(r'<option value="([^"]+)" selected', block)
    cur = cur_for(fn) or (sel_now.group(1) if sel_now else '')
    head = re.match(r'<select id="issel"[^>]*>', block).group(0)
    if 'data-cur=' in head:
        head = re.sub(r'data-cur="[^"]*"', 'data-cur="%s"' % cur, head)
    else:
        head = head[:-1] + ' data-cur="%s">' % cur
    new_block = head + opts(cur) + '</select>'
    s = s[:m.start()] + new_block + s[m.end():]
    if SCRIPT not in s:
        s = s.replace('</body>', SCRIPT + '\n</body>', 1)
    io.open(path, 'w', encoding='utf-8').write(s)
    changed += 1
print('pages updated:', changed, 'issues:', len(iss))
