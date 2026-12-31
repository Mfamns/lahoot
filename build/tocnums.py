# -*- coding: utf-8 -*-
"""أرقام «فِيهِ العَدَد» من صفحة الفهرس داخل الـPDF نفسه."""
import re,subprocess,json,sys
AR='٠١٢٣٤٥٦٧٨٩'
def parse(n):
    pdf='assets/issues/logos-%02d.pdf'%n
    raw=subprocess.run(['pdftotext','-f','2','-l','2',pdf,'-'],capture_output=True,text=True).stdout
    lines=[re.sub(r'[\u202a-\u202e\u200e\u200f\ufeff]','',l).strip() for l in raw.splitlines()]
    lines=[l for l in lines if l]
    nums=[]; titles=[]
    for l in lines:
        if re.fullmatch('[%s]+'%AR,l): nums.append(int(''.join(str(AR.index(c)) for c in l)))
        else: titles.append(l)
    return nums,titles
if __name__=='__main__':
    for n in (int(x) for x in sys.argv[1:]):
        nums,titles=parse(n)
        print('issue',n,'nums',len(nums),nums)
