# -*- coding: utf-8 -*-
"""توصيل صوت عدد: audio_url في index.json + مشغّل في صفحة القراءة + مسار السينك.

الاستخدام: python3 build/wire_audio.py 10 [--file assets/issues/logos-10.mp3]
لو الملف مش موجود بيقول الناقص ومايعدّلش حاجة (والبوّابة هترفض النشر).
"""
import io, json, os, re, sys

ROOT = '/tmp/lahoot'
def rd(p): return io.open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, t): io.open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)

def main():
    n = int(sys.argv[1])
    mp3 = None
    if '--file' in sys.argv:
        mp3 = sys.argv[sys.argv.index('--file') + 1]
    else:
        cands = sorted(p for p in os.listdir(os.path.join(ROOT, 'assets/issues'))
                       if re.match(r'logos-%02d(-v\d+)?\.mp3$' % n, p))
        mp3 = 'assets/issues/' + cands[-1] if cands else None
    sync = 'issues/issue-%02d-sync.json' % n
    missing = []
    if not mp3 or not os.path.exists(os.path.join(ROOT, mp3)):
        missing.append('ملف mp3')
    if not os.path.exists(os.path.join(ROOT, sync)):
        missing.append(sync)
    if missing:
        print('⛔ ناقص للعدد %d: %s — مش هيعدّي البوّابة' % (n, ' + '.join(missing)))
        return 1
    d = json.loads(rd('issues/index.json'))
    it = next(x for x in d['issues'] if x['issue'] == n)
    it['audio_url'] = mp3
    wr('issues/index.json', json.dumps(d, ensure_ascii=False, indent=1))
    p = 'read-%02d.html' % n
    if os.path.exists(os.path.join(ROOT, p)):
        s = rd(p)
        s2 = re.sub(r'(<audio[^>]*\bsrc=")[^"]*(")', lambda m: m.group(1) + mp3 + '?v=1' + m.group(2), s, count=1)
        s2 = re.sub(r'issue-\d\d-sync\.json', 'issue-%02d-sync.json' % n, s2)
        if s2 != s: wr(p, s2)
    print('✅ اتوصّل العدد %d: %s + %s' % (n, mp3, sync))
    return 0

if __name__ == '__main__':
    sys.exit(main())
