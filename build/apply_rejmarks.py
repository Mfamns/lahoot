# -*- coding: utf-8 -*-
"""يضيف علامات الرأي المرفوض (docs/theology-rules.md) على صفحات القراءة.
مش بيكتب نص عقيدي جديد: بيحط الإطار والنص الإلزامي حوالين الكلام الموجود.
الاستخدام: python3 build/apply_rejmarks.py 1 2 3 ...  |  --all
"""
import io, os, re, sys
ROOT='/tmp/lahoot'
LABEL='<div class="rej"><span class="rejx">✕</span>مرفوض من العقيدة القبطية الأرثوذكسية</div>'
AGREE='<div class="agreed"><span class="okx">✓</span>متفق عليه — الكنيسة القبطية الأرثوذكسية تقرّ بهذا التعليم نفسه</div>'
AGREE88='<div class="agreed"><span class="okx">✓</span>متفق عليه — اتِّفَاقِيَّةُ ١٩٨٨ بَيْنَ الكَنِيسَةِ القِبْطِيَّةِ الأُرْثُوذُكْسِيَّةِ وَالكَنِيسَةِ الكَاثُولِيكِيَّة</div>'
def rd(p): return io.open(os.path.join(ROOT,p),encoding='utf-8').read()
def wr(p,s): io.open(os.path.join(ROOT,p),'w',encoding='utf-8').write(s)

def fix(n):
    f='read-%02d.html'%n; s=rd(f); before=s
    added=0
    # ١) أقسام het من غير صندوق .rej
    def add_box(m):
        nonlocal added
        sec=m.group(0)
        if 'class="rej"' in sec: return sec
        hm=re.search(r'(</h2>)', sec)
        if not hm: return sec
        added+=1
        return sec[:hm.end()]+LABEL+sec[hm.end():]
    s=re.sub(r'<section class="seg het".*?</section>', add_box, s, flags=re.S)
    # ٢) رأي مرفوض ومتفق عليه جوه نفس القسم (صيغة ٠٩)
    def split_box(m):
        nonlocal added
        sec=m.group(0); out=sec
        if 'وَمَا نَخْتَلِفُ فِيهِ' in out and 'class="rej"' not in out:
            i=out.find('وَمَا نَخْتَلِفُ فِيهِ')
            j=out.rfind('<p', 0, i)
            if j>0:
                out=out[:j]+LABEL+out[j:]
                k=out.find('<p', out.find('وَمَا نَخْتَلِفُ فِيهِ')-400)
                if k>0:
                    out=out[:k]+out[k:].replace('<p','<p class="rejwhy"',1)
                added+=1
        if 'وَمَا نَتَّفِقُ فِيهِ' in out and 'class="agreed"' not in out:
            i=out.find('وَمَا نَتَّفِقُ فِيهِ')
            j=out.rfind('<p', 0, i)
            if j>0:
                box=AGREE88 if ('كَاثُولِيك' in out and '١٩٨٨' not in out) else AGREE
                out=out[:j]+box+out[j:]; added+=1
        return out
    s=re.sub(r'<section class="seg(?: het)?".*?</section>', split_box, s, flags=re.S)
    if s!=before: wr(f,s)
    return added

if __name__=='__main__':
    args=sys.argv[1:]
    ns=list(range(1,10)) if (not args or args[0]=='--all') else [int(a) for a in args]
    for n in ns:
        print(n, 'أقسام اتظبطت:', fix(n))
