# -*- coding: utf-8 -*-
"""تاريخ السلسلة من العدد ٠٤: تاريخ العرض = يوم السلسلة، ويُذكر تاريخ النشر الحقيقي بجانبه."""
import io, json, os, re, subprocess

ROOT='/tmp/lahoot'
def rd(p): return io.open(os.path.join(ROOT,p),encoding='utf-8').read()
def wr(p,t): io.open(os.path.join(ROOT,p),'w',encoding='utf-8').write(t)

SERIES = {4:'٢٩ دِيسَمْبِر ٢٠٢٦', 5:'٣٠ دِيسَمْبِر ٢٠٢٦', 6:'٣١ دِيسَمْبِر ٢٠٢٦',
          7:'١ يَنَايِر ٢٠٢٧', 8:'٢ يَنَايِر ٢٠٢٧', 9:'٣ يَنَايِر ٢٠٢٧'}
PUBLISHED = {4:'٢٧ دِيسَمْبِر ٢٠٢٦', 5:'٢٨ دِيسَمْبِر ٢٠٢٦', 6:'٢٩ دِيسَمْبِر ٢٠٢٦',
             7:'٣٠ دِيسَمْبِر ٢٠٢٦', 8:'٣١ دِيسَمْبِر ٢٠٢٦', 9:'١ يَنَايِر ٢٠٢٧'}

d=json.loads(rd('issues/index.json'))
for it in d['issues']:
    n=it['issue']
    if n in SERIES:
        old=it.get('date')
        it['date']=SERIES[n]
        it['published']=PUBLISHED[n]
        for f in ('issue-%02d.html'%n,'read-%02d.html'%n,'mojaz-%02d.html'%n,'print-%02d.html'%n):
            if not os.path.exists(os.path.join(ROOT,f)): continue
            s=rd(f)
            if old and old!=SERIES[n]:
                s=s.replace(old,SERIES[n])
            wr(f,s)
        print('issue',n,old,'->',SERIES[n],'| published',PUBLISHED[n])
wr('issues/index.json', json.dumps(d, ensure_ascii=False, indent=1))

# سطر يوضّح التاريخين على صفحة العدد وصفحة القراءة
for n in SERIES:
    for f in ('issue-%02d.html'%n,'read-%02d.html'%n):
        if not os.path.exists(os.path.join(ROOT,f)): continue
        s=rd(f)
        if 'data-series-date' in s: continue
        note='<div class="seriesdate" data-series-date>تاريخ السلسلة: %s · نُشر: %s</div>'%(SERIES[n],PUBLISHED[n])
        m=re.search(r'<p class="deck"[^>]*>.*?</p>',s,re.S)
        if m:
            s=s[:m.end()]+note+s[m.end():]
            wr(f,s)
print('notes added')
