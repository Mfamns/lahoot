# -*- coding: utf-8 -*-
"""بناء print-06.html من read-06.html على قالب print-07 (غلاف + فهرس + متن)."""
import io, re, json, sys
NUM='العَدَدُ السَّادِسُ'; DATE='٢٩ دِيسَمْبِر ٢٠٢٦'
TITLE='كَيْفَ أَصِيرُ قِدِّيسًا وَأَنَا فِي العَالَم؟'
DECK='التَّقْدِيسُ وَالتَّأَلُّه: دَرْسٌ كَامِلٌ فِي عَمَلِ النِّعْمَةِ فِي الإِنْسَان'
P7=io.open('print-07.html',encoding='utf-8').read()
R6=io.open('read-06.html',encoding='utf-8').read()
blocks=re.findall(r'<section class="seg[^"]*" id="s(\d+)" data-i="\d+">(.*?)</section>',R6,re.S)
titles=[];flow=[]
for i,(sid,inner) in enumerate(blocks):
    h=re.match(r'\s*<h2>(.*?)</h2>',inner,re.S); head=h.group(1); rest=inner[h.end():]
    rest=re.sub(r'<span class="w" data-w="\d+">(.*?)</span>',r'\1',rest,flags=re.S)
    titles.append(head)
    flow.append('<div class="secmark" data-sec="%d"></div><h2 class="">%s</h2>%s'%(i,head,rest))
flow=''.join(flow)
prefix=P7[:P7.find('<div class="pg cover">')]
prefix=prefix.replace('</style>','.thchip{display:flex;flex-wrap:wrap;gap:5pt;margin:2pt 0 8pt}.thchip span{font-size:8.5pt;padding:1pt 8pt;border-radius:9pt;border:.3mm solid #7A1F3B;color:#7A1F3B;background:#FBF4E4;white-space:nowrap}\n</style>',1)
cover=('<div class="pg cover"><div class="frame"></div><div class="mid"><img class="logo" src="assets/logo-t.png" alt="لوجوس">'
 '<div class="nm">لُوجُوس<small>LOGOS</small></div><div class="num">%s</div><h1>%s</h1><div class="deck">%s</div>'
 '<div class="rule"></div><div class="date">%s</div></div><div class="foot">نَشْرَةٌ لَاهُوتِيَّةٌ عَقَائِدِيَّةٌ لِلشَّبَابِ · مِينَا فَرَج · ٢٠٢٦</div></div>\n')%(NUM,TITLE,DECK,DATE)
toc_pg=re.search(r'<div class="pg"><img class="wm".*?</div></div>\n',P7,re.S).group(0)
items=''.join('<li><span class="t">%s</span><span class="n" data-tocn="%d">—</span></li>'%(t,i) for i,t in enumerate(titles))
toc_pg=re.sub(r'<ol>.*?</ol>','<ol>'+items+'</ol>',toc_pg,flags=re.S)
toc_pg=toc_pg.replace('العَدَدُ السَّابِعُ',NUM).replace('٣٠ دِيسَمْبِر ٢٠٢٦',DATE)
tail=P7[P7.find('<pre id="map"'):].replace('العَدَدُ السَّابِعُ',NUM).replace('٣٠ دِيسَمْبِر ٢٠٢٦',DATE)
out=prefix+cover+toc_pg+'<div id="pages"></div>\n<div id="flow" style="position:absolute;left:-9999px;top:0;width:178mm;font-size:12.6pt;line-height:1.95">\n'+flow+'</div>\n'+tail
io.open('print-06.html','w',encoding='utf-8').write(out)
print('print-06.html', len(out), 'sections', len(titles))
