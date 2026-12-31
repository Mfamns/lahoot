# -*- coding: utf-8 -*-
"""أرقام صفحات كل موضوع من الـPDF نفسه (مصدر الحقيقة للفهرس)."""
import json,re,subprocess,sys
def norm(t):
    t=re.sub(r'[\u064B-\u0652\u0670\u06D6-\u06ED\u0640]','',t)
    t=re.sub(r'[\s\u200f\u200e\u202a-\u202e]','',t)
    return t.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه')
def build(n):
    pdf='assets/issues/logos-%02d.pdf'%n
    pages=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout).group(1))
    ptxt=[norm(subprocess.run(['pdftotext','-f',str(p),'-l',str(p),pdf,'-'],capture_output=True,text=True).stdout) for p in range(1,pages+1)]
    d=json.load(open('issues/index.json')); it=[x for x in d['issues'] if x['issue']==n][0]
    mp={}; miss=[]
    for i,s in enumerate(it['segments']):
        cands=[norm(s['heading']), norm(re.sub(r'^[٠-٩0-9]+\.\s*','',s['heading'])),
               norm(' '.join(re.sub(r'^[٠-٩0-9]+\.\s*','',s['heading']).split()[:4]))]
        found=None
        for c in cands:
            if not c: continue
            for p in range(2,pages):
                if c in ptxt[p]: found=p+1; break
            if found: break
        if found is None: miss.append((i,s['heading'][:34]))
        mp[str(i)]=found
    S=None
    for p in range(pages-1,1,-1):
        if norm('المصادر') in ptxt[p]: S=p+1; break
    mp['S']=S
    json.dump(mp,open('/tmp/pdfmap%d.json'%n,'w'))
    print('issue',n,'pages',pages,'missing',miss,'S',S)
    return mp
if __name__=='__main__':
    for n in (int(x) for x in sys.argv[1:]): build(n)
