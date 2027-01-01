#!/bin/bash
set -e
cd /tmp/lahoot
CH="google-chrome --headless --disable-gpu --no-sandbox --virtual-time-budget=20000"
for n in "$@"; do
  N=$(printf "%02d" $n)
  timeout 120 $CH --no-pdf-header-footer --print-to-pdf=/tmp/lahoot/assets/issues/logos-$N.pdf "file:///tmp/lahoot/print-$N.html" 2>/dev/null >/dev/null
  timeout 120 $CH --dump-dom "file:///tmp/lahoot/print-$N.html" 2>/dev/null > /tmp/dom-$N.html
  python3 - "$n" "$N" <<'PY'
import sys,re,json,subprocess,io,glob,os
n=int(sys.argv[1]); N=sys.argv[2]
s=open('/tmp/dom-%s.html'%N,encoding='utf-8').read()
m=re.search(r'id="map"[^>]*>(\{.*?\})</(?:pre|div)>',s,re.S)
mp=json.loads(m.group(1))
pdf='assets/issues/logos-%s.pdf'%N
pg=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout).group(1))
for f in glob.glob('assets/pdfimg/issue-%s/*.jpg'%N): os.remove(f)
subprocess.run(['pdftoppm','-jpeg','-r','120','-jpegopt','quality=80',pdf,'assets/pdfimg/issue-%s/p'%N],check=True)
subprocess.run(['pdftoppm','-jpeg','-r','140','-f','1','-l','1','-jpegopt','quality=85',pdf,'/tmp/cv%s'%N],check=True)
subprocess.run('cp /tmp/cv%s-01.jpg assets/covers/cover-%s.jpg'%(N,N),shell=True,check=True)
d=json.load(open('issues/index.json'))
it=next(x for x in d['issues'] if x['issue']==n)
for i,seg in enumerate(it['segments']): seg['page']=mp.get(str(i))
it['pages']=pg
json.dump(d,open('issues/index.json','w'),ensure_ascii=False,indent=1)
t=json.load(open('issues/toc.json'))
items=[{'title':x['heading'],'page':mp.get(str(i))} for i,x in enumerate(it['segments'])]
if mp.get('S') is not None: items.append({'title':'المَصَادِرُ','page':mp['S']})
t['%02d'%n]={'items':items}; t['%d'%n]=t['%02d'%n]
json.dump(t,open('issues/toc.json','w'),ensure_ascii=False,indent=1)
def ar(x): return str(x).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
s2=io.open('issue-%s.html'%N,encoding='utf-8').read()
rows=''.join('<li><span>%s%s</span><b>ص %s</b></li>'%('<span class="rx">✕</span> ' if x.get('het') else '',x['heading'],ar(mp.get(str(i)))) for i,x in enumerate(it['segments']))
if mp.get('S') is not None: rows+='<li><span>المَصَادِرُ</span><b>ص %s</b></li>'%ar(mp['S'])
io.open('issue-%s.html'%N,'w',encoding='utf-8').write(re.sub(r'<ul data-toc>.*?</ul>','<ul data-toc>%s</ul>'%rows,s2,flags=re.S))
print('issue %d -> %d pages, S=%s'%(n,pg,mp.get('S')))
PY
done
