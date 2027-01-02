# -*- coding: utf-8 -*-
"""يحقن خلفية المكعب 3D + الأشعة الذهبية في كل صفحات الموقع (مرة واحدة)، ويضيف عمق/تجسيم في styles.css."""
import io, glob, os, re

SNIP = ('<div id="bgfx" aria-hidden="true"><div class="rays"></div>'
        '<video id="bgvid" muted loop playsinline autoplay preload="metadata" '
        'poster="assets/video/logos-cube-poster.jpg">'
        '<source src="assets/video/logos-cube-bg.mp4" type="video/mp4"></video></div>')

CSS = '''
/* ===== خلفية المكعب 3D + أشعة ذهبية + عمق وتجسيم — ٢ يناير ٢٠٢٧ ===== */
#bgfx{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden}
#bgfx .rays{position:absolute;inset:-45%;background:repeating-conic-gradient(from 0deg,rgba(216,166,58,.22) 0deg 2.4deg,rgba(216,166,58,0) 2.4deg 22deg);animation:bgspin 140s linear infinite;mix-blend-mode:multiply;opacity:.55}
@keyframes bgspin{to{transform:rotate(360deg)}}
#bgfx video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.13;filter:saturate(1.1) contrast(1.03)}
@media (max-width:640px){#bgfx video{opacity:.10}#bgfx .rays{opacity:.38}}
@media (prefers-reduced-motion:reduce){#bgfx video{display:none}#bgfx .rays{animation:none}}
h1,h2,.hero h1,.card h2,.issue .t{text-shadow:0 1px 0 rgba(255,255,255,.62),0 2px 1px rgba(18,14,43,.10),0 10px 22px rgba(43,27,122,.13)}
.card,.issue{transition:transform .25s ease,box-shadow .25s ease}
@media (hover:hover) and (min-width:761px){.card:hover,.issue:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(18,14,43,.18)}}
.card img,.issue img,figure img{border-radius:12px;box-shadow:0 12px 30px rgba(18,14,43,.20),0 0 0 1px rgba(216,166,58,.35),0 0 22px rgba(216,166,58,.16)}
.cta{background-image:linear-gradient(180deg,#F2C75E,#D8A63A 55%,#B8862A);box-shadow:0 8px 20px rgba(184,134,42,.32),inset 0 1px 0 rgba(255,255,255,.55)}
'''

SKIP = re.compile(r'^(print-|shot-|pdf-|\.tkframe)')

css = io.open('styles.css', encoding='utf-8').read()
if 'خلفية المكعب 3D' not in css:
    io.open('styles.css', 'a', encoding='utf-8').write(CSS)
    print('styles.css: أضفت طبقة الخلفية والعمق')

n = 0
for p in sorted(glob.glob('*.html')):
    if SKIP.match(p):
        continue
    s = io.open(p, encoding='utf-8').read()
    o = s
    if 'id="bgfx"' not in s:
        s = re.sub(r'(<body[^>]*>)', r'\1' + SNIP, s, count=1)
    s = re.sub(r'styles\.css\?v=\d+', 'styles.css?v=124', s)
    if s != o:
        io.open(p, 'w', encoding='utf-8').write(s)
        n += 1
print('صفحات محدَّثة:', n)
