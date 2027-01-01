# -*- coding: utf-8 -*-
"""علامات الرأي المرفوض (docs/theology-rules.md) على صفحات القراءة — نسخة ٢ (بتفهم تقسيم الكلمات في spans).
مش بيألّف نص عقيدي: بيحط الإطار والنص الإلزامي حوالين الكلام الموجود، وأي سبب مش موجود بيتبلّغ عنه.
الاستخدام: python3 build/apply_rejmarks.py --all
"""
import io, os, re, sys
ROOT='/tmp/lahoot'
LABEL='<div class="rej"><span class="rejx">✕</span>مرفوض من العقيدة القبطية الأرثوذكسية</div>'
def AGREE(with88):
    y=' — اتِّفَاقِيَّةُ ١٩٨٨ بَيْنَ الكَنِيسَةِ القِبْطِيَّةِ الأُرْثُوذُكْسِيَّةِ وَالكَاثُولِيكِيَّة' if with88 else ''
    return '<div class="agreed"><span class="okx">✓</span>متفق عليه%s</div>'%y
def rd(p): return io.open(os.path.join(ROOT,p),encoding='utf-8').read()
def wr(p,s): io.open(os.path.join(ROOT,p),'w',encoding='utf-8').write(s)
def plain(h): return re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',h))

def fix(n):
    f='read-%02d.html'%n; s=rd(f); rep={'rej':0,'agreed':0,'why':0,'need_why':0}
    out=[]; pos=0
    for m in re.finditer(r'<section class="seg( het)?"[^>]*>.*?</section>', s, re.S):
        out.append(s[pos:m.start()]); sec=m.group(0); pos=m.end()
        is_het=bool(m.group(1)); body=sec
        cath = 'كَاثُولِيك' in plain(sec)
        # نص المتفق/المختلف جوه باراجرافات
        paras=list(re.finditer(r'<p[^>]*>.*?</p>', body, re.S))
        def ptext(p): return plain(p.group(0))
        agree_p=[p for p in paras if 'نَتَّفِقُ' in ptext(p)]
        diff_p =[p for p in paras if 'نَخْتَلِفُ' in ptext(p)]
        for p in diff_p:
            if 'class="rej"' not in body[:p.start()]:
                body=body[:p.start()]+LABEL+body[p.start():]; rep['rej']+=1
            blk=p.group(0)
            if 'rejwhy' not in blk:
                nb=blk.replace('<p','<p class="rejwhy"',1)
                body=body.replace(blk,nb,1); rep['why']+=1
            break
        for p in agree_p:
            if 'class="agreed"' not in body[:p.start()]:
                body=body[:p.start()]+AGREE(cath)+body[p.start():]; rep['agreed']+=1
            break
        if is_het:
            if 'class="rej"' not in body:
                hm=re.search(r'</h2>', body)
                if hm:
                    body=body[:hm.end()]+LABEL+body[hm.end():]; rep['rej']+=1
            if 'rejwhy' not in body:
                # السبب غالبًا في باراجراف فيه «نَرْفُض» أو «سَبَبُ» أو «لِمَاذَا»
                cand=[p for p in paras if re.search(r'نَرْفُض|سَبَبُ الرَّفْض|لِمَاذَا نَرْفُض|وَنَحْنُ نَقُول', ptext(p))]
                if cand:
                    blk=cand[0].group(0)
                    body=body.replace(blk, blk.replace('<p','<p class="rejwhy"',1),1); rep['why']+=1
                elif paras:
                    blk=paras[-1].group(0)
                    body=body.replace(blk, blk.replace('<p','<p class="rejwhy"',1),1); rep['why']+=1
                else:
                    rep['need_why']+=1
        out.append(body)
    out.append(s[pos:]); ns=''.join(out)
    if ns!=s: wr(f,ns)
    return rep

if __name__=='__main__':
    args=sys.argv[1:]
    ns=list(range(1,10)) if (not args or args[0]=='--all') else [int(a) for a in args]
    tot={'rej':0,'agreed':0,'why':0,'need_why':0}
    for n in ns:
        r=fix(n); print(n, r)
        for k in tot: tot[k]+=r[k]
    print('TOTAL', tot)
