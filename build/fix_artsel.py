# -*- coding: utf-8 -*-
"""يوحّد قائمة المقالات المنسدلة (artsel) في articles.html وكل صفحة مقال."""
import io, json, os, re, glob
ROOT='/tmp/lahoot'
d=json.load(io.open(os.path.join(ROOT,'articles/index.json'),encoding='utf-8'))['articles']
SCRIPT='<script src="assets/artsel.js" defer></script>'
def opts(cur):
    return ''.join('<option value="%s"%s>%s</option>'%(a['page'],' selected' if a['page']==cur else '',a['title']) for a in d)
changed=0
for p in ['articles.html']+[a['page'] for a in d]:
    path=os.path.join(ROOT,p)
    s=io.open(path,encoding='utf-8').read()
    cur = p if p.startswith('article-') else ''
    block='<div class="artselwrap"><select id="artsel" aria-label="تبديل المقال" data-cur="%s">%s</select></div>'%(cur,opts(cur))
    if 'id="artsel"' in s:
        s=re.sub(r'<div class="artselwrap">.*?</div>',block,s,count=1,flags=re.S)
    else:
        if p=='articles.html':
            i=s.find('</div>',s.find('<div class="hero">'))+len('</div>')
            s=s[:i]+'\n'+block+s[i:]
        else:
            i=s.find('<div class="byline">')
            j=s.find('</div>',i)+len('</div>')
            s=s[:j]+'\n'+block+s[j:]
    if SCRIPT not in s:
        s=s.replace('</body>',SCRIPT+'\n</body>',1)
    io.open(path,'w',encoding='utf-8').write(s); changed+=1
print('artsel pages:',changed,'articles:',len(d))
