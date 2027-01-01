# -*- coding: utf-8 -*-
import io, json, re, sys
sys.path.insert(0, 'build')
import articles_data as D

TPL = io.open('article-what-is-theology.html', encoding='utf-8').read()
HEAD = TPL[:TPL.find('<main class="wrap">')]
TAIL = TPL[TPL.find('<a class="back"'):]
OLD_TITLE = 'إِيهْ هُوَ اللَّاهُوتُ العَقَائِدِيُّ… وَلِيهْ يِهِمَّكَ أَصْلًا؟ — لوجوس'
LABELS = {'#لاهوت_عقيدي': 'لاهوت عقيدي', '#لاهوت_كتابي': 'لاهوت كتابي', '#لاهوت_آبائي': 'لاهوت آبائي',
          '#لاهوت_مقارن': 'لاهوت مقارن', '#لاهوت_تاريخي': 'لاهوت تاريخي', '#لاهوت_رعوي': 'لاهوت رعوي'}

def plain(blocks):
    t = ' '.join(re.sub(r'<[^>]+>', ' ', b) for b in blocks)
    return re.sub(r'\s+', ' ', t).strip()

cards, entries = [], []
for A in (D.ART3, D.ART2, D.ART1):   # الأحدث أولًا
    txt = plain(A['body']); words = len(txt.split())
    mins = max(4, round(words / 130))
    head = HEAD.replace('<title>%s</title>' % OLD_TITLE, '<title>%s — لوجوس</title>' % A['title'])
    art = ['<main class="wrap"><article class="post">',
           '<span class="kind">%s</span>' % A['kind'],
           '<h1>%s</h1>' % A['title'],
           '<p class="deck">%s</p>' % A['deck'],
           '<div class="byline"><span>مينا فرج</span><span>%s</span><span>%s دقائق قراءة</span><span>%s كلمة</span></div>'
           % (A['date'], '٥' if mins == 5 else str(mins).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')), str(words).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))),
           '<div class="thchip">%s</div>' % ''.join('<span class="">%s</span>' % t for t in A['tags'])]
    art += A['body']
    art.append('<div class="srcs"><h2>المصادر</h2>')
    for t, host, url in A['srcs']:
        art.append('<div class="it">%s<br><span class="host">%s</span><br><a href="%s">%s</a></div>' % (t, host, url, url))
    art.append('</div>')
    io.open('article-%s.html' % A['slug'], 'w', encoding='utf-8').write(head + ''.join(art) + TAIL)
    ar = lambda n: str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))
    cards.append('<a class="card" href="article-%s.html"><div class="meta"><b>%s</b><span>%s · %s دقائق قراءة</span></div>'
                 '<h2>%s</h2><p>%s</p><div class="more">اقرأ المقال ←</div></a>'
                 % (A['slug'], A['kind'], A['date'], ar(mins), A['title'], A['deck']))
    entries.append({'article': A['slug'], 'heading': A['title'], 'text': txt,
                    'page': 'article-%s.html' % A['slug'],
                    'theology': [t.lstrip('#').replace('لاهوت_', '') for t in A['tags']],
                    'theology_labels': [LABELS.get(t, t) for t in A['tags']]})
    print('article-%s.html words=%d mins=%d' % (A['slug'], words, mins))

# كروت المقالات: الأحدث أولًا قبل الكارت القديم
a = io.open('articles.html', encoding='utf-8').read()
new_cards = ''.join(cards)
if 'article-holy-tradition.html' not in a:
    i = a.find('<a class="card" href="article-what-is-theology.html">')
    a = a[:i] + new_cards + a[i:]
io.open('articles.html', 'w', encoding='utf-8').write(a)
print('cards added:', a.count('<a class="card" href="article-'))

# فهرس البحث
idx = json.loads(io.open('search-index.json', encoding='utf-8').read())
idx = [r for r in idx if not r.get('article')] + entries
io.open('search-index.json', 'w', encoding='utf-8').write(json.dumps(idx, ensure_ascii=False))
print('search entries:', len(idx))
