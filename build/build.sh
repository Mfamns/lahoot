#!/bin/bash
# بناء العدد الثامن كامل من المصدر
set -e
cd /tmp/lahoot
python3 build/gen_pages.py >/dev/null
python3 build/gen_slides.py >/dev/null
# الفهرس الثابت في صفحة العدد بأرقام الصفحات الحقيقية + مفتاح toc '8'
python3 - <<'PY'
import json, re, sys
sys.path.insert(0,'build')
from gen_base import read, write, ar, SEGS
MAP=json.load(open('build/pagemap.json'))
t=json.load(open('issues/toc.json')) if __import__('os').path.exists('issues/toc.json') else {}
s=read('issue-08.html')
lis=[]
for i,x in enumerate(SEGS):
    pre='<span class="rx">✕</span> ' if x.get('het') else ''
    lis.append('<li><span>%s%s</span><b>ص %s</b></li>'%(pre,x['heading'],ar(MAP[str(i)])))
lis.append('<li><span>المَصَادِرُ</span><b>ص %s</b></li>'%ar(MAP['S']))
s=re.sub(r'<ul data-toc>.*?</ul>','<ul data-toc>%s</ul>'%''.join(lis),s,flags=re.S)
write('issue-08.html',s)
PY
# صفحات عارض PDF
python3 - <<'PY'
import io, re
n=int(open('/tmp/lahoot/build/pages.json').read().strip())
def ar(x): return str(x).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
divs=''.join('<div class="pvpage" id="pg%d"><img loading="lazy" src="assets/pdfimg/issue-08/p-%02d.jpg" alt="صفحة %s"><span class="pno">%s</span></div>'%(i,i,ar(i),ar(i)) for i in range(1,n+1))
s=io.open('/tmp/lahoot/pdf-08.html',encoding='utf-8').read()
s=re.sub(r'<div class="pvwrap" id="wrap">.*?<div c', '<div class="pvwrap" id="wrap">'+divs+'<div c', s, flags=re.S)
io.open('/tmp/lahoot/pdf-08.html','w',encoding='utf-8').write(s)
print('pdf pages', n)
PY
# الفهارس
git checkout -- issues.html index.html mojaz.html version.json sw.js issues/index.json issues/toc.json tags.json search-index.json
python3 build/update_site.py >/dev/null
# مفتاح toc المزدوج
python3 - <<'PY'
import json
p='/tmp/lahoot/issues/toc.json'
t=json.load(open(p)); t['8']=t['08']
json.dump(t,open(p,'w'),ensure_ascii=False,indent=1)
print('toc ok')
PY
echo BUILD_OK
