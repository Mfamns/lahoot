# -*- coding: utf-8 -*-
"""إدخال أقسام جديدة (ماذا يتغير + النقاط + المصطلحات) في أعداد موجودة: 7 و6."""
import io, json, os, re, sys
ROOT = '/tmp/lahoot'
M, R = 'مَرْيَم', 'الرَّاوِي'

def rd(p): return io.open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, t):
    io.open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)
    print('wrote', p, len(t))

def parse_draft(path):
    """يرجّع [(heading, [blocks])] من ملف نصّي بصيغة === عنوان / [مريم] / فقرة"""
    secs = []
    cur = None
    for line in rd(path).splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith('==='):
            hd = line[3:].strip()
            hd = re.split(r'\s+—\s+', hd)[0].strip()
            cur = (hd, [])
            secs.append(cur)
        elif line.startswith('[مَرْيَم]'):
            cur[1].append(('say', M, line[len('[مَرْيَم]'):].strip()))
        elif line.startswith('[الرَّاوِي]'):
            cur[1].append(('say', R, line[len('[الرَّاوِي]'):].strip()))
        else:
            cur[1].append(('p', line))
    return secs

def W(txt):
    return ' '.join('<span class="w" data-w="%d">%s</span>' % (i, w) for i, w in enumerate(txt.split()) if w)

def read_section_html(sec, sid, i, het=False):
    h = ['<section class="seg" id="%s" data-i="%d"><h2>%s</h2>' % (sid, i, sec[0])]
    for b in sec[1]:
        if b[0] == 'p':
            h.append('<p>%s</p>' % W(b[1]))
        else:
            h.append('<div class="say"><div class="spk">%s</div><p>%s</p></div>' % (b[1], W(b[2])))
    h.append('</section>')
    return ''.join(h)

def print_block(b):
    if b[0] == 'p':
        return '<p>%s</p>' % b[1]
    return '<div class="say"><div class="spk">%s</div><p>%s</p></div>' % (b[1], b[2])

def insert(issue, draft_files, tags_map):
    secs = []
    for f in draft_files:
        secs += parse_draft(f)
    p_read = 'read-%02d.html' % issue
    s = rd(p_read)
    assert 'class="thchip"' not in s or True
    # موضع سؤال الشباب
    k = s.find('<h2>سُؤَالٌ مِنَ الشَّبَاب')
    assert k > 0, 'heading not found'
    sec_start = s.rfind('<section', 0, k)
    # عدد المقاطع الحالية
    ids = re.findall(r'id="s(\d+)"', s)
    n_old = len(ids)
    add = len(secs)
    # أعد ترقيم كل ما بعد نقطة الإدخال
    insert_idx = len(re.findall(r'id="s\d+"', s[:sec_start]))
    tail = s[sec_start:]
    def bump(m):
        v = int(m.group(1))
        return 'id="s%d"' % (v + add if v >= insert_idx else v)
    tail = re.sub(r'id="s(\d+)"', bump, tail)
    tail = re.sub(r'data-i="(\d+)"', lambda m: 'data-i="%d"' % (int(m.group(1)) + add if int(m.group(1)) >= insert_idx else int(m.group(1))), tail)
    tail = re.sub(r'href="#s(\d+)"', lambda m: 'href="#s%d"' % (int(m.group(1)) + add if int(m.group(1)) >= insert_idx else int(m.group(1))), tail)
    new_html = ''.join(read_section_html(sec, 's%d' % (insert_idx + j), insert_idx + j) for j, sec in enumerate(secs))
    s = s[:sec_start] + new_html + tail
    # أعد بناء الفهرس بالكامل من الأقسام
    heads = re.findall(r'<section class="seg[^"]*" id="s(\d+)" data-i="\d+"><h2>(.*?)</h2>', s)
    items = []
    for sid, hd in heads:
        pre = '<span class="rejx">✕</span> ' if ('class="seg het"' in s[s.find('id="s%s"' % sid):s.find('id="s%s"' % sid) + 400]) else ''
        items.append('<li><a href="#s%s">%s%s</a></li>' % (sid, pre, hd))
    s = re.sub(r'<ul>(<li><a href="#s0">.*?)</ul>', '<ul>' + ''.join(items) + '</ul>', s, count=1, flags=re.S)
    wr(p_read, s)
    return secs, insert_idx, add

def insert_print(issue, secs, insert_idx):
    p = 'print-%02d.html' % issue
    if not os.path.exists(os.path.join(ROOT, p)):
        print('no print file for', issue)
        return None
    s = rd(p)
    k = s.find('<h2 class="">سُؤَالٌ مِنَ الشَّبَاب')
    if k < 0:
        k = s.find('>سُؤَالٌ مِنَ الشَّبَاب<')
    assert k > 0, 'print heading not found'
    sec_pos = s.rfind('<div class="secmark"', 0, k)
    add = len(secs)
    def bump(m):
        v = int(m.group(1))
        return 'data-sec="%d"' % (v + add if v >= insert_idx else v)
    tail = re.sub(r'data-sec="(\d+)"', bump, s[sec_pos:])
    new = ''.join('<div class="secmark" data-sec="%d"></div><h2 class="">%s</h2>%s'
                  % (insert_idx + j, sec[0], ''.join(print_block(b) for b in sec[1]))
                  for j, sec in enumerate(secs))
    s = s[:sec_pos] + new + tail
    # أعد بناء الفهرس في صفحة المحتويات
    rows = re.findall(r'<li><span class="t">(.*?)</span><span class="n" data-tocn="(.*?)">—</span></li>', s)
    if rows:
        items = [r for r in rows]
        pos = None
        for idx, (t, k2) in enumerate(items):
            if 'سُؤَالٌ مِنَ الشَّبَاب' in t:
                pos = idx
                break
        if pos is not None:
            new_items = [{'t': sec[0], 'k': str(insert_idx + j)} for j, sec in enumerate(secs)]
            # أعد ترقيم المفاتيح بعد نقطة الإدخال
            fixed = []
            for t, k2 in items:
                if k2.isdigit() and int(k2) >= insert_idx:
                    k2 = str(int(k2) + add)
                fixed.append({'t': t, 'k': k2})
            fixed = fixed[:pos] + new_items + fixed[pos:]
            ol = ''.join('<li><span class="t">%s</span><span class="n" data-tocn="%s">—</span></li>' % (x['t'], x['k']) for x in fixed)
            s = re.sub(r'<ol>.*?</ol>', '<ol>' + ol + '</ol>', s, count=1, flags=re.S)
    wr(p, s)
    return p
