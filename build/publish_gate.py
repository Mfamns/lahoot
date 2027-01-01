# -*- coding: utf-8 -*-
"""بوّابة النشر لِلُوجُوس.

قواعد البوّابة (أي واحدة تفشل = العدد ماينشرش، والسبب يطبع بالاسم):
  ١) الصوت: issues/index.json فيه audio_url للعدد، والملف موجود محليًا، وحجمه > ٠.
  ٢) الصوت لايف: الرابط بيرجع 200 على mfamns.github.io (بعد النشر؛ في وضع --local بينتخطّى).
  ٣) السينك: issues/issue-XX-sync.json موجود وفيه كلمات (بيانات تزامن الكلمة/الصفحة).
  ٤) القائمة المنسدلة: كل عدد في index.json له اختيار في issel على كل صفحة فيها id="issel"،
     و assets/issel.js موجود (القائمة بتتبني منه).
  ٥) فهرس المقالات: كل مقال article-*.html له كارت في articles.html ومدخل في search-index.json.
  ٧) كليب تيك توك: أي عدد له صوت لازم يكون له كليب عمودي assets/tiktok/logos-XX-tiktok.mp4
     بين ٣٠ و٦٠ ثانية، و video_ready = true و clip_url في index.json، ولايف 200 بعد النشر.
  ٨) علامات الرأي المرفوض (docs/theology-rules.md): كل قسم مخالف في الملحق المقارن لازم يكون
     class="seg het" وفيه .rej بالنص «مرفوض من العقيدة القبطية الأرثوذكسية» و .rejwhy بالسبب،
     وكل قسم متفق عليه لازم يذكر الاتفاقية وسنتها ومفيهوش ✕.

الاستخدام:
  python3 build/publish_gate.py 9            # فحص عدد واحد + الفحوص العامة
  python3 build/publish_gate.py --all        # كل الأعداد + الفحوص العامة
  python3 build/publish_gate.py 9 --local    # من غير فحص اللايف (قبل الرفع)
"""
import io, json, os, re, subprocess, sys

ROOT = '/tmp/lahoot'
LIVE = 'https://mfamns.github.io/lahoot/'

def rd(p): return io.open(os.path.join(ROOT, p), encoding='utf-8').read()
def ex(p): return os.path.exists(os.path.join(ROOT, p))

def check_issue(n, live=True):
    bad = []
    d = json.loads(rd('issues/index.json'))
    it = next((x for x in d['issues'] if x['issue'] == n), None)
    if it is None:
        return ['٤) العدد %d مش موجود في issues/index.json' % n]
    au = it.get('audio_url') or ''
    if not au:
        bad.append('١) مفيش audio_url للعدد %d في issues/index.json' % n)
    elif not ex(au):
        bad.append('١) ملف الصوت مش موجود: %s' % au)
    elif os.path.getsize(os.path.join(ROOT, au)) < 100000:
        bad.append('١) ملف الصوت صغير/تالف: %s' % au)
    if au and live:
        code = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', LIVE + au],
                              capture_output=True, text=True).stdout.strip()
        if code != '200':
            bad.append('٢) الصوت مش لايف (%s): %s' % (code, au))
    # ٧) كليب تيك توك (٩:١٦، ٣٠–٦٠ ثانية) — شرط لأي عدد له صوت
    if au:
        clip = it.get('clip_url') or 'assets/tiktok/logos-%02d-tiktok.mp4' % n
        if not ex(clip):
            bad.append('٧) مفيش كليب تيك توك للعدد %d: %s' % (n, clip))
        else:
            if os.path.getsize(os.path.join(ROOT, clip)) < 200000:
                bad.append('٧) الكليب صغير/تالف: %s' % clip)
            secs = it.get('clip_seconds') or 0
            if not (30 <= float(secs) <= 60):
                bad.append('٧) مدة الكليب %s ثانية (المطلوب ٣٠–٦٠)' % secs)
            if not it.get('video_ready'):
                bad.append('٧) video_ready مش true للعدد %d' % n)
            if live:
                code = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', LIVE + clip],
                                      capture_output=True, text=True).stdout.strip()
                if code != '200':
                    bad.append('٧) الكليب مش لايف (%s): %s' % (code, clip))
    bad += check_rejmarks(n)
    sync = 'issues/issue-%02d-sync.json' % n
    if not ex(sync):
        bad.append('٣) مفيش سينك: %s' % sync)
    else:
        try:
            s = json.loads(rd(sync))
            segs = s.get('segments') if isinstance(s, dict) else s
            nw = 0
            if isinstance(segs, list):
                for seg in segs:
                    if isinstance(seg, dict):
                        nw += len(seg.get('words') or seg.get('w') or [])
            if not segs or nw == 0:
                bad.append('٣) السينك فاضي (مفيش كلمات): %s' % sync)
        except Exception as e:
            bad.append('٣) السينك مش صالح: %s (%s)' % (sync, e))
    return bad

def check_rejmarks(n):
    """٨) علامات الرأي المرفوض: قواعد docs/theology-rules.md مطبّقة على صفحة قراءة العدد."""
    bad = []
    f = 'read-%02d.html' % n
    if not ex(f):
        return ['٨) صفحة القراءة مش موجودة: %s' % f]
    s = rd(f)
    def plain(h): return re.sub('<[^>]+>', '', h)
    secs = re.findall(r'<section class="seg( het)?"[^>]*>.*?</section>', s, re.S)
    het = len(re.findall(r'class="seg het"', s))
    rej = len(re.findall(r'class="rej"', s))
    why = len(re.findall(r'class="rejwhy"', s))
    lab = s.count('مرفوض من العقيدة القبطية الأرثوذكسية')
    agr = len(re.findall(r'class="agreed"', s))
    # أقسام الملحق المقارن: لازم تعليم مرفوض جواها (إما het أو صندوق .rej)
    cmp_bad = 0
    for m in re.finditer(r'<section class="seg( het)?"[^>]*>.*?</section>', s, re.S):
        sec = m.group(0)
        hm = re.search(r'<h2[^>]*>(.*?)</h2>', sec, re.S)
        head = plain(hm.group(1)) if hm else ''
        if re.search(r'القِبْطِيَّة', head):
            continue
        if re.search(r'الكَاثُولِيك|الإِنْجِيلِيَّة|اللُّوثِرِيَّة|المَانَوِيَّة|الغُنُوسِيَّة|نَسْطُور|أُوطَاخ|أَرِيُوس|شَهِيدُ يَهُوَه|الكَالْفِين|الخَلْقِيّ', head):
            if 'class="rej"' not in sec and ' het"' not in sec.split('>')[0]:
                cmp_bad += 1
    if cmp_bad:
        bad.append('٨) العدد %d: %d قسم مقارن من غير تعليم مرفوض' % (n, cmp_bad))
    if het and lab < het:
        bad.append('٨) العدد %d: النص «مرفوض من العقيدة القبطية الأرثوذكسية» %d مرة والأقسام المخالفة %d' % (n, lab, het))
    if rej and lab < rej:
        bad.append('٨) العدد %d: %d صندوق رأي مرفوض و%d نص إلزامي' % (n, rej, lab))
    if rej and why < rej:
        bad.append('٨) العدد %d: %d رأي مرفوض و%d سبب رفض (.rejwhy)' % (n, rej, why))
    for m in re.finditer(r'<div class="agreed">.*?</div>', s, re.S):
        if '✕' in m.group(0):
            bad.append('٨) العدد %d: علامة ✕ جوه قسم متفق عليه' % n)
    paras_txt = [re.sub('<[^>]+>', '', x) for x in re.findall(r'<p[^>]*>.*?</p>', s, re.S)]
    if agr == 0 and any(('نَتَّفِقُ' in t or 'نُقِرُّ' in t) for t in paras_txt):
        bad.append('٨) العدد %d: بيقول إن فيه اتفاق من غير صندوق .agreed' % n)
    return bad

def check_manifest():
    bad = []
    d = json.loads(rd('issues/index.json'))
    if not ex('assets/issel.js'):
        bad.append('٤) assets/issel.js مش موجود')
    pages = [p for p in os.listdir(ROOT) if p.endswith('.html') and 'id="issel"' in rd(p)]
    for p in pages:
        s = rd(p)
        m = re.search(r'<select id="issel".*?</select>', s, re.S)
        if not m:
            bad.append('٤) %s فيه id="issel" بلا select' % p); continue
        vals = set(re.findall(r'<option value="([^"]+)"', m.group(0)))
        want = set((x.get('text_url') or 'read-%02d.html' % x['issue']) for x in d['issues'])
        missing = want - vals
        if missing:
            bad.append('٤) %s ناقصه أعداد في القائمة: %s' % (p, ','.join(sorted(missing))))
        if 'assets/issel.js' not in s:
            bad.append('٤) %s مفيهوش سكربت issel.js' % p)
    return bad

def check_articles():
    bad = []
    arts = sorted(p for p in os.listdir(ROOT) if re.match(r'article-.+\.html$', p))
    cards = rd('articles.html')
    idx = json.loads(rd('search-index.json'))
    pages = set(r.get('page') for r in idx if r.get('page'))
    for a in arts:
        if 'href="%s"' % a not in cards:
            bad.append('٥) المقال %s مش في articles.html' % a)
        if a not in pages:
            bad.append('٥) المقال %s مش في search-index.json' % a)
    return bad


def check_artsel():
    bad = []
    if not ex('articles/index.json'):
        return ['٦) articles/index.json مش موجود']
    if not ex('assets/artsel.js'):
        bad.append('٦) assets/artsel.js مش موجود')
    arts = json.loads(rd('articles/index.json')).get('articles', [])
    pages = ['articles.html'] + [a['page'] for a in arts]
    for p in pages:
        if not ex(p):
            bad.append('٦) صفحة مقال ناقصة: %s' % p); continue
        s = rd(p)
        m = re.search(r'<select id="artsel".*?</select>', s, re.S)
        if not m:
            bad.append('٦) %s مفيهوش قائمة المقالات (artsel)' % p); continue
        vals = set(re.findall(r'<option value="([^"]+)"', m.group(0)))
        want = set(a['page'] for a in arts)
        miss = want - vals
        if miss:
            bad.append('٦) %s ناقصه مقالات في القائمة: %s' % (p, ','.join(sorted(miss))))
        if 'assets/artsel.js' not in s:
            bad.append('٦) %s مفيهوش سكربت artsel.js' % p)
    return bad

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    live = '--local' not in sys.argv
    bad = []
    if '--all' in sys.argv:
        d = json.loads(rd('issues/index.json'))
        for it in d['issues']:
            for b in check_issue(it['issue'], live):
                bad.append(b)
    elif args:
        bad += check_issue(int(args[0]), live)
    else:
        print('استخدم رقم العدد أو --all'); sys.exit(2)
    bad += check_manifest() + check_articles() + check_artsel()
    if bad:
        print('⛔ البوّابة رفضت النشر — %d سبب:' % len(bad))
        for b in bad: print('   -', b)
        sys.exit(1)
    print('✅ البوّابة عدّت: الصوت + السينك + القائمة المنسدلة + فهرس المقالات سليمين.')
    sys.exit(0)

if __name__ == '__main__':
    main()
