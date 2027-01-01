# -*- coding: utf-8 -*-
"""توصيل صوت عدد: audio_url + مشغّل صفحة القراءة + مسار السينك (مستخرج من read-07 كقالب).

الاستخدام:
  python3 build/wire_audio.py 9 [--file assets/issues/logos-09.mp3]
لو الملف أو السينك ناقص: بيطبع الناقص ومايعدّلش حاجة، والبوّابة هترفض النشر.
"""
import io, json, os, re, sys

ROOT = '/tmp/lahoot'
TPL_ISSUE = 7

def rd(p): return io.open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, t): io.open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)

def player_html(n, mp3):
    tpl = rd('read-%02d.html' % TPL_ISSUE)
    m = re.search(r'<div class="player" id="pl">.*?<input id="seek"[^>]*></div>', tpl, re.S)
    blk = m.group(0)
    blk = re.sub(r'src="assets/issues/logos-\d\d[^"]*"', 'src="%s?v=1"' % mp3, blk)
    return blk

def sync_script(n):
    tpl = rd('read-%02d.html' % TPL_ISSUE)
    i = tpl.find('const AU=document.getElementById')
    a = tpl.rfind('<script>', 0, i)
    b = tpl.find('</script>', i) + len('</script>')
    js = tpl[a:b].replace('issue-%02d-sync.json' % TPL_ISSUE, 'issue-%02d-sync.json' % n)
    return js

def main():
    n = int(sys.argv[1])
    mp3 = sys.argv[sys.argv.index('--file') + 1] if '--file' in sys.argv else None
    if not mp3:
        c = sorted(p for p in os.listdir(os.path.join(ROOT, 'assets/issues'))
                   if re.match(r'logos-%02d(-v\d+)?\.mp3$' % n, p))
        mp3 = 'assets/issues/' + c[-1] if c else None
    sync = 'issues/issue-%02d-sync.json' % n
    missing = []
    if not mp3 or not os.path.exists(os.path.join(ROOT, mp3)): missing.append('ملف mp3')
    if not os.path.exists(os.path.join(ROOT, sync)): missing.append(sync)
    if missing:
        print('⛔ ناقص للعدد %d: %s — مش هيعدّي البوّابة، ومحدش اتغيّر' % (n, ' + '.join(missing)))
        return 1
    d = json.loads(rd('issues/index.json'))
    it = next(x for x in d['issues'] if x['issue'] == n)
    it['audio_url'] = mp3
    wr('issues/index.json', json.dumps(d, ensure_ascii=False, indent=1))
    p = 'read-%02d.html' % n
    s = rd(p)
    if 'id="pl"' not in s:
        blk = player_html(n, mp3)
        k = s.find('<a class="appxlink"')
        if k < 0:
            k = s.find('<section class="tocbox"')
        s = s[:k] + blk + s[k:]
    else:
        s = re.sub(r'(<audio[^>]*\bsrc=")[^"]*(")', lambda m: m.group(1) + mp3 + '?v=1' + m.group(2), s, count=1)
    if 'const AU=document.getElementById' not in s:
        js = sync_script(n)
        s = s.replace('</body>', js + '\n</body>', 1)
    else:
        s = re.sub(r'issue-\d\d-sync\.json', 'issue-%02d-sync.json' % n, s)
    wr(p, s)
    print('✅ العدد %d: %s + %s + مشغّل وسينك في %s' % (n, mp3, sync, p))
    return 0

if __name__ == '__main__':
    sys.exit(main())
