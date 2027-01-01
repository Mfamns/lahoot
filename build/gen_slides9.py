# -*- coding: utf-8 -*-
import io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_base9 import *  # noqa

s07 = read('slides-07.html')
head = s07[:s07.find('<body')]
head = re.sub(r'<title>.*?</title>', '<title>%s — شرائح — لوجوس</title>' % ISSUE['title'], head, flags=re.S)

# ---------- تقسيم المقاطع على شرائح ----------
slides = []   # (seg_index, heading, [blocks])
for i, s in enumerate(SEGS):
    blocks = s['blocks']
    chunk, size = [], 0
    for b in blocks:
        n = len(b[-1] if b[0] in ('say',) else b[1])
        if chunk and size + n > 1200:
            slides.append((i, s, chunk)); chunk, size = [], 0
        chunk.append(b); size += n
    if chunk:
        slides.append((i, s, chunk))

def blk(b):
    if b[0] == 'p':
        return '<p>%s</p>' % b[1]
    if b[0] == 'say':
        return '<blockquote class="say"><div class="spk">%s</div><p class="sp">%s</p></blockquote>' % (b[1], b[2])
    if b[0] == 'verse':
        return '<blockquote class="verse">%s <span class="src">— %s</span></blockquote>' % (b[1], b[2])
    if b[0] == 'fb':
        return '<div class="fb"><p>%s</p><div class="src">— %s</div></div>' % (b[1], b[2])
    return ''

out = []
opts = []
for n, (si, s, chunk) in enumerate(slides):
    cls = 'slide het' if s.get('het') else 'slide'
    body = []
    if s.get('het') and not [x for x in slides[:n] if x[0] == si]:
        body.append('<div class="rej"><span class="x">✕</span> مرفوض من العقيدة القبطية الأرثوذكسية</div>')
    body.extend(blk(b) for b in chunk)
    tt = [x for x in THCLASS[8][si].split(',') if x]
    chip = ('<div style="display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px">' +
            ''.join('<span style="font-family:\'KufiAr\',sans-serif;font-size:11.5px;padding:3px 10px;border-radius:999px;'
                    'background:rgba(216,166,58,.14);border:1px solid rgba(216,166,58,.45);color:#E9C877">%s</span>' % THLABEL[t]
                    for t in tt) + '</div>')
    out.append('<section class="%s" id="sl%d" data-i="%d" data-seg="%d"><div class="sin"><div class="shd">'
               '<span class="sn">%s</span><h2>%s</h2></div><div class="sbody">%s%s</div></div></section>'
               % (cls, n, n, si, ar(n + 1), s['heading'], chip, ''.join(body)))
    opts.append('<option value="%d">%s — %s</option>' % (n, ar(n + 1), s['heading']))

bar = ('<div class="bar" id="bar"><button id="pv" title="السابق">‹</button><button id="nx" title="التالي">›</button>'
       '<select id="hsel" aria-label="العناوين"><option>— العناوين —</option>%s</select>'
       '<span id="cnt" class="cnt">١ / %s</span></div>' % (''.join(opts), ar(len(slides))))

fit = s07[s07.rfind('<script>'):]

nav = '''<script>(function(){
var sl=[].slice.call(document.querySelectorAll('.slide')),cur=0,cnt=document.getElementById('cnt');
function ar(n){return String(n).replace(/[0-9]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'[d]})}
function show(i,push){i=Math.max(0,Math.min(sl.length-1,i));cur=i;
 sl.forEach(function(s,k){s.classList.toggle('on',k===i)});cnt.textContent=ar(i+1)+' / '+ar(sl.length);
 if(push!==false){try{history.replaceState(null,'','#sl'+i)}catch(e){}}
 var h=document.getElementById('hsel');if(h)h.selectedIndex=0;}
document.getElementById('nx').onclick=function(){show(cur+1)};
document.getElementById('pv').onclick=function(){show(cur-1)};
document.addEventListener('keydown',function(e){
 if(e.key==='ArrowLeft'){show(cur+1)} else if(e.key==='ArrowRight'){show(cur-1)}
 else if(e.key===' '){e.preventDefault();show(cur+1)}});
document.getElementById('hsel').onchange=function(){if(this.value!=='')show(+this.value)};
var m=location.hash.match(/sl(\\d+)/);show(m?+m[1]:0,false);
})();</script>'''

write('slides-09.html', head + '<body class="deck">' + bar + ''.join(out) + nav + fit)
print('slides:', len(slides))
