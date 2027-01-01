# -*- coding: utf-8 -*-
"""إصلاح واجهة القراءة: حماية سكربت الإعدادات، مطابقة فهرس الكلمات، وعدّاد الزمن.
يعمل على كل صفحات read-*.html وقابل للتكرار بأمان."""
import re, io, glob, sys

def fix(p):
    s = io.open(p, encoding='utf-8').read()
    o = s

    # ١) سكربت الإعدادات: خروج مبكر لو الشريط مش موجود في القالب الجديد
    s = s.replace(
        "const SB=document.getElementById('setbtn'),SH=document.getElementById('setsheet');",
        "const SB=document.getElementById('setbtn'),SH=document.getElementById('setsheet');\n if(!SB||!SH)return;")
    s = s.replace(
        " var SB=document.getElementById('setbtn'),SH=document.getElementById('setsheet');",
        " var SB=document.getElementById('setbtn'),SH=document.getElementById('setsheet');\n if(!SB||!SH)return;")

    # ٢) عدّاد الزمن داخل المشغّل (كان ناقصًا في بعض الأعداد)
    if 'id="nt"' not in s:
        s = re.sub(r'(<b id="nh">[^<]*</b>)0:00', r'\1<span id="nt">0:00</span>', s, count=1)

    # ٣) تظليل الكلمة: الفهرس على ترتيب الـspans لا على data-w (المكرر داخل القسم)
    if "const WW=" not in s:
        s = s.replace(
            """const sp=sec.querySelector('.w[data-w="'+w+'"]'); if(sp)sp.classList.add('cur');""",
            """const WW=[].filter.call(sec.querySelectorAll('.w'),function(x){return x.textContent.trim()}); const sp=WW[w]; if(sp)sp.classList.add('cur');""")

    if s != o:
        io.open(p, 'w', encoding='utf-8').write(s)
        return True
    return False

n = 0
for p in sorted(glob.glob('read-*.html')):
    if fix(p):
        print('مُصلَح:', p); n += 1
print('عدد الصفحات المصلَحة:', n)
