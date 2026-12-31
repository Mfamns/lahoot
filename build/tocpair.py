# -*- coding: utf-8 -*-
import re,subprocess,json,sys
AR='٠١٢٣٤٥٦٧٨٩'
def norm(t):
    t=re.sub(r'[\u064B-\u0652\u0670\u06D6-\u06ED\u0640]','',t)
    t=re.sub(r'[\s\u200f\u200e\u202a-\u202e\ufeff«»؟:.,،ـ]','',t)
    return t.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه')
def pairs(n):
    pdf='assets/issues/logos-%02d.pdf'%n
    raw=subprocess.run(['pdftotext','-f','2','-l','2',pdf,'-'],capture_output=True,text=True).stdout
    lines=[re.sub(r'[\u202a-\u202e\u200e\u200f\ufeff]','',l).strip() for l in raw.splitlines()]
    lines=[l for l in lines if l and not re.fullmatch('[%s]+'%AR,l) or re.fullmatch('[%s]+'%AR,l)]
    out=[]; prev=None
    for l in lines:
        if re.fullmatch('[%s]+'%AR,l):
            if prev: out.append((prev,int(''.join(str(AR.index(c)) for c in l))))
            prev=None
        else:
            prev=l
    return out
def build(n):
    d=json.load(open('issues/index.json')); it=[x for x in d['issues'] if x['issue']==n][0]
    segs=it['segments']; P=pairs(n)
    mp={}; used=set()
    for i,s in enumerate(segs):
        key=norm(s['heading'])
        hit=None
        for j,(t,v) in enumerate(P):
            if j in used: continue
            nt=norm(t)
            if nt==key or (len(nt)>6 and (nt in key or key in nt)): hit=j; break
        if hit is None:
            # جرّب أول ٤ كلمات
            k4=norm(' '.join(s['heading'].split()[:4]))
            for j,(t,v) in enumerate(P):
                if j in used: continue
                if k4 and k4[:8] in norm(t): hit=j; break
        if hit is not None: used.add(hit); mp[str(i)]=P[hit][1]
    S=None
    for j,(t,v) in enumerate(P):
        if j in used: continue
        if norm('المصادر') in norm(t): S=v; break
    mp['S']=S
    json.dump(mp,open('/tmp/tocmap%d.json'%n,'w'))
    print('issue',n,'matched',len([k for k in mp if k!='S']),'/',len(segs),'unmatched',[ (i,s['heading'][:24]) for i,s in enumerate(segs) if str(i) not in mp],'S',S,'pairs',len(P))
for n in (int(x) for x in sys.argv[1:]): build(n)
