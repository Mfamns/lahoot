# -*- coding: utf-8 -*-
"""إدراج شارات نوع اللاهوت في ملفات الطباعة (print-XX) لتظهر في الـPDF."""
import io, re, json, sys
sys.path.insert(0,'build')
from theology import LABEL
CSS=('.thchip{display:flex;flex-wrap:wrap;gap:5pt;margin:2pt 0 8pt}'
     '.thchip span{font-size:8.5pt;padding:1pt 8pt;border-radius:9pt;border:.3mm solid #7A1F3B;'
     'color:#7A1F3B;background:#FBF4E4;white-space:nowrap}'
     '.thchip span.th-ed{border-style:dashed;color:#8A8070;background:transparent}')
def chip(tags):
    inner=''.join('<span class="%s">%s</span>'%('th-ed' if t=='تحريري' else '',LABEL[t]) for t in tags)
    return '<div class="thchip">%s</div>'%inner
def run(n):
    d=json.load(open('issues/index.json'))
    it=[x for x in d['issues'] if x['issue']==n][0]
    tags=[s.get('tags') or [] for s in it['segments']]
    p='print-%02d.html'%n; s=io.open(p,encoding='utf-8').read()
    if '.thchip{' not in s:
        s=s.replace('</style>',CSS+'\n</style>',1)
    cnt=0
    def rep(m):
        nonlocal cnt
        i=int(m.group(1)); hd=m.group(2)
        if i<len(tags) and tags[i]:
            cnt+=1
            return m.group(0)+chip(tags[i])
        return m.group(0)
    s=re.sub(r'<div class="secmark" data-sec="(\d+)"></div><h2 class="[^"]*">(.*?)</h2>',rep,s)
    io.open(p,'w',encoding='utf-8').write(s)
    print('print-%02d: chips=%d sections=%d'%(n,cnt,len(tags)))
for n in (int(x) for x in sys.argv[1:]): run(n)
