#!/bin/bash
set -e
cd /tmp/lahoot
python3 build/gen_pages9.py >/dev/null
python3 build/gen_slides9.py >/dev/null
CH="google-chrome --headless --disable-gpu --no-sandbox --virtual-time-budget=20000"
timeout 120 $CH --no-pdf-header-footer --print-to-pdf=/tmp/lahoot/assets/issues/logos-09.pdf "file:///tmp/lahoot/print-09.html" 2>/dev/null >/dev/null
timeout 120 $CH --dump-dom "file:///tmp/lahoot/print-09.html" 2>/dev/null > /tmp/dom9.html
python3 - <<'PY'
import sys,re,json,subprocess
s=open('/tmp/dom9.html',encoding='utf-8').read(); m=re.search(r'id="map"[^>]*>(\{.*?\})</(?:pre|div)>',s,re.S)
json.dump(json.loads(m.group(1)),open('build/pagemap.json','w'))
pg=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo','assets/issues/logos-09.pdf'],capture_output=True,text=True).stdout).group(1))
open('build/pages.json','w').write(str(pg))
print('pass1 pages',pg)
PY
python3 build/gen_pages9.py >/dev/null
timeout 120 $CH --no-pdf-header-footer --print-to-pdf=/tmp/lahoot/assets/issues/logos-09.pdf "file:///tmp/lahoot/print-09.html" 2>/dev/null >/dev/null
timeout 120 $CH --dump-dom "file:///tmp/lahoot/print-09.html" 2>/dev/null > /tmp/dom9.html
python3 - <<'PY'
import sys,re,json,subprocess
s=open('/tmp/dom9.html',encoding='utf-8').read(); m=re.search(r'id="map"[^>]*>(\{.*?\})</(?:pre|div)>',s,re.S)
json.dump(json.loads(m.group(1)),open('build/pagemap.json','w'))
pg=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo','assets/issues/logos-09.pdf'],capture_output=True,text=True).stdout).group(1))
open('build/pages.json','w').write(str(pg))
print('pass2 pages',pg)
PY
rm -rf assets/pdfimg/issue-09 && mkdir -p assets/pdfimg/issue-09
pdftoppm -jpeg -r 120 -jpegopt quality=80 assets/issues/logos-09.pdf assets/pdfimg/issue-09/p
pdftoppm -jpeg -r 140 -f 1 -l 1 -jpegopt quality=85 assets/issues/logos-09.pdf /tmp/c9f
cp /tmp/c9f-01.jpg assets/covers/cover-09.jpg
python3 - <<'PY'
import io,json,re
MAP=json.load(open('build/pagemap.json')); PG=open('build/pages.json').read().strip()
def ar(x): return str(x).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
import sys; sys.path.insert(0,'build'); from gen_base9 import SEGS
s=io.open('issue-09.html',encoding='utf-8').read()
rows=''.join('<li><span>%s%s</span><b>ص %s</b></li>'%('<span class="rx">✕</span> ' if x.get('het') else '',x['heading'],ar(MAP[str(i)])) for i,x in enumerate(SEGS))
rows+='<li><span>المَصَادِرُ</span><b>ص %s</b></li>'%ar(MAP['S'])
io.open('issue-09.html','w',encoding='utf-8').write(re.sub(r'<ul data-toc>.*?</ul>','<ul data-toc>%s</ul>'%rows,s,flags=re.S))
# عارض PDF
n=int(PG)
divs=''.join('<div class="pvpage" id="pg%d"><img loading="lazy" src="assets/pdfimg/issue-09/p-%02d.jpg" alt="صفحة %s"><span class="pno">%s</span></div>'%(i,i,ar(i),ar(i)) for i in range(1,n+1))
v=io.open('pdf-09.html',encoding='utf-8').read()
v=re.sub(r'<div class="pvwrap" id="wrap">.*?<div c','<div class="pvwrap" id="wrap">'+divs+'<div c',v,flags=re.S)
io.open('pdf-09.html','w',encoding='utf-8').write(v)
print('toc + viewer ok, pages',n)
PY
python3 build/update_site9.py >/dev/null
python3 build/theology_tags.py >/dev/null
python3 build/issue_types.py >/dev/null
python3 build/fix_issel.py
# بوّابة النشر: صوت + سينك + القائمة المنسدلة + فهرس المقالات (بلا --local بعد الرفع)
python3 build/publish_gate.py 9 --local
echo BUILD9_OK
