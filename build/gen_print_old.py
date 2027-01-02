# -*- coding: utf-8 -*-
"""يبني قوالب طباعة للأعداد القديمة (٠١–٠٥) بنفس مولّد ٠٦–٠٩، ويكتبها في /tmp بس."""
import io, re, sys

P7 = io.open('print-07.html', encoding='utf-8').read()

def build(n):
    R = io.open('read-%02d.html' % n, encoding='utf-8').read()
    hero = re.search(r'<div class="hero">(.*?)</div>\s*<div class="isstype"', R, re.S)
    hero = hero.group(1) if hero else ''
    def pick(pat, src):
        m = re.search(pat, src, re.S)
        return re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', m.group(1))).strip() if m else ''
    NUMS={1:'العَدَدُ الأَوَّلُ',2:'العَدَدُ الثَّانِي',3:'العَدَدُ الثَّالِثُ',4:'العَدَدُ الرَّابِعُ',5:'العَدَدُ الخَامِسُ'}
    num = NUMS.get(n,'')
    title = pick(r'<h1>(.*?)</h1>', hero) or pick(r'<h1>(.*?)</h1>', R)
    deck = pick(r'<p class="deck">(.*?)</p>', hero) or pick(r'<p class="deck">(.*?)</p>', R)
    date = pick(r'<div class="seriesdate">(.*?)</div>', R).split('·')[0].strip()
    blocks = re.findall(r'<section class="seg[^"]*" id="s(\d+)" data-i="\d+">(.*?)</section>', R, re.S)
    titles, flow = [], []
    for i, (sid, inner) in enumerate(blocks):
        h = re.match(r'\s*<h2>(.*?)</h2>', inner, re.S)
        if not h:
            continue
        head = h.group(1)
        rest = inner[h.end():]
        rest = re.sub(r'<span class="w" data-w="\d+">(.*?)</span>', r'\1', rest, flags=re.S)
        rest = re.sub(r'<div class="segdl">.*?</div>', '', rest, flags=re.S)
        rest = re.sub(r'<div class="dlmenu">.*?</div>', '', rest, flags=re.S)
        titles.append(head)
        flow.append('<div class="secmark" data-sec="%d"></div><h2 class="">%s</h2>%s' % (i, head, rest))
    flow = ''.join(flow)
    prefix = P7[:P7.find('<div class="pg cover">')]
    if '.thchip{display:flex' not in prefix:
        prefix = prefix.replace('</style>', '.thchip{display:flex;flex-wrap:wrap;gap:5pt;margin:2pt 0 8pt}.thchip span{font-size:8.5pt;padding:1pt 8pt;border-radius:9pt;border:.3mm solid #7A1F3B;color:#7A1F3B;background:#FBF4E4;white-space:nowrap}\n</style>', 1)
    cover = ('<div class="pg cover"><div class="frame"></div><div class="mid"><img class="logo" src="assets/logo-t.png" alt="لوجوس">'
             '<div class="nm">لُوجُوس<small>LOGOS</small></div><div class="num">%s</div><h1>%s</h1><div class="deck">%s</div>'
             '<div class="rule"></div><div class="date">%s</div></div><div class="foot">نَشْرَةٌ لَاهُوتِيَّةٌ عَقَائِدِيَّةٌ لِلشَّبَابِ · مِينَا فَرَج · ٢٠٢٦</div></div>\n') % (num, title, deck, date)
    toc_pg = re.search(r'<div class="pg"><img class="wm".*?</div></div>\n', P7, re.S).group(0)
    items = ''.join('<li><span class="t">%s</span><span class="n" data-tocn="%d">—</span></li>' % (t, i) for i, t in enumerate(titles))
    toc_pg = re.sub(r'<ol>.*?</ol>', '<ol>' + items + '</ol>', toc_pg, flags=re.S)
    toc_pg = re.sub(r'العَدَدُ [^<]{2,30}', num, toc_pg).replace('٣٠ دِيسَمْبِر ٢٠٢٦', date)
    tail = P7[P7.find('<pre id="map"'):]
    tail = re.sub(r'var ISSUE="[^"]*",DATE="[^"]*";', 'var ISSUE="%s",DATE="%s";' % (num, date), tail)
    out = prefix + cover + toc_pg + '<div id="pages"></div>\n<div id="flow" style="position:absolute;left:-9999px;top:0;width:178mm;font-size:12.6pt;line-height:1.95">\n' + flow + '</div>\n' + tail
    path = '/tmp/print-%02d.html' % n
    io.open(path, 'w', encoding='utf-8').write(out)
    return path, len(titles), num, title[:40]

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]] or [1,2,3,4,5]:
        print(n, build(n))
