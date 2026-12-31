# -*- coding: utf-8 -*-
"""سطر تصنيف العدد اللاهوتي جنب اسم العدد + على الكروت + في index.json والموجز."""
import io, json, os, re, sys, collections
sys.path.insert(0, '/tmp/lahoot/build')
from theology import CLASS, LABEL, CORE, EXTRA, HASH

ROOT = '/tmp/lahoot'
ORDER = CORE + EXTRA
SHORT = {t: (t + ' (أدبي)' if t == 'أخلاقي' else t) for t in ORDER}
SHORT['دفاعي'] = 'دفاعي (اعتذاري)'

def rd(p):
    return io.open(os.path.join(ROOT, p), encoding='utf-8').read()

def wr(p, t):
    io.open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)
    print('wrote', p, len(t))

def summary(n):
    c = collections.Counter()
    for v in CLASS[n]:
        for t in v.split(','):
            if t and t != 'تحريري':
                c[t] += 1
    order = sorted(c, key=lambda t: (-c[t], ORDER.index(t)))
    return [SHORT[t] for t in order], {t: c[t] for t in order}, [HASH[t] for t in order if HASH.get(t)]

SUMS = {n: summary(n) for n in CLASS}

# ---------- index.json ----------
d = json.loads(rd('issues/index.json'))
for it in d['issues']:
    labels, counts, hashes = SUMS[it['issue']]
    it['theology_summary'] = labels
    it['theology_summary_counts'] = counts
    it['theology_summary_hashtags'] = hashes
tl = d.get('tag_labels', {})
for t in ORDER:
    if HASH.get(t):
        tl.setdefault(t, HASH[t])
d['tag_labels'] = tl
wr('issues/index.json', json.dumps(d, ensure_ascii=False, indent=1))

LINE = ' · '.join

# ---------- صفحات العدد والقراءة ----------
for n in CLASS:
    for pat in ('issue-%02d.html', 'read-%02d.html'):
        p = pat % n
        if not os.path.exists(os.path.join(ROOT, p)):
            continue
        s = rd(p)
        s = re.sub(r'<div class="isstype">.*?</div>\s*', '', s, flags=re.S)
        txt = ' '.join(SUMS[n][2])
        k = s.find('</h1>')
        assert k > 0, p
        ins = k + len('</h1>')
        s = s[:ins] + '<div class="isstype">%s</div>' % txt + s[ins:]
        wr(p, s)

# ---------- كروت القوائم ----------
def cards(p, anchors):
    s = rd(p)
    s = re.sub(r'<div class="tt">.*?</div>', '', s, flags=re.S)
    for href, n in anchors:
        # الكارت: <a class="issue" href="X"> ... <div class="t">العنوان</div>
        i = s.find('href="%s"' % href)
        if i < 0:
            continue
        j = s.find('<div class="t">', i)
        assert j > 0, (p, href)
        j2 = s.find('</div>', j) + len('</div>')
        s = s[:j2] + '<div class="tt">%s</div>' % ' '.join(SUMS[n][2]) + s[j2:]
    wr(p, s)

cards('issues.html', [('issue-%02d.html' % n, n) for n in range(1, 9)])
cards('index.html', [('issue-%02d.html' % n, n) for n in (1, 2, 3, 4, 5, 6, 7, 8)])
cards('mojaz.html', [('mojaz-01.html', 1), ('mojaz-02.html', 2), ('mojaz-03.html', 3), ('mojaz-08.html', 8)])

# ---------- الموجز ٨ ----------
s = rd('mojaz-08.html')
s = re.sub(r'<div class="isstype">.*?</div>\s*', '', s, flags=re.S)
k = s.find('</h1>') + len('</h1>')
s = s[:k] + '<div class="isstype">%s</div>' % ' '.join(SUMS[8][2]) + s[k:]
wr('mojaz-08.html', s)

# ---------- CSS ----------
css = rd('styles.css')
rule = ('.isstype{font-family:\'KufiAr\',sans-serif;font-size:12px;color:#6C5B48;margin:-2px 0 8px;line-height:1.9}'
        'body.lg-dark .isstype,body.lg-church .isstype{color:#C9BCFF}'
        '.issue .tt,.card .tt{font-family:\'KufiAr\',sans-serif;font-size:11.5px;color:#0E9E88;margin:2px 0 0;line-height:1.8}\n')
css = re.sub(r'\.isstype\{.*?\n', '', css) if '.isstype{' in css else css
css = re.sub(r'\.issue \.tt,\.card \.tt\{.*?\n', '', css) if '.issue .tt,.card .tt{' in css else css
css = css + '\n' + rule
wr('styles.css', css)

print('SUMS:', json.dumps({k: v[0] for k, v in SUMS.items()}, ensure_ascii=False, indent=1))
