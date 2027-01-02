# -*- coding: utf-8 -*-
"""فحص نبرة المتكلمين: يفك الصوت 16kHz مونو، يحسب F0 كل 20ms بالـautocorrelation،
ويطلع وسيط F0 لكل جملة (الفواصل > 0.45 ثانية)، ويقارنه بهوية المتكلم.

الاستخدام:
  python3 tools/pitch-check.py --issue 09 [--audio path] [--lines path]
  --lines: JSON فيه سطور الحوار: [{"speaker":"مريم","start":..,"end":..}, ...]
لو مفيش --lines، السكربت يقرأ issues/issue-NN-sync.json ويدوّر على حقل speaker
في أي مستوى. لو مش موجود، يطبع إن السينك مش سطر بسطر ومش بيرسب العدد.
"""
import argparse, json, os, subprocess, sys

MALE_MAX = 160.0
FEMALE_MIN = 165.0
MIN_FRAMES = 12
FRAME = 0.020
GAP = 0.45
F0_MIN, F0_MAX = 60.0, 400.0


def decode(path, sr=16000):
    try:
        import numpy as np
    except Exception:
        print('numpy مش متاح — الفحص محتاج numpy'); sys.exit(2)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr),
                          '-f', 'f32le', '-'], capture_output=True).stdout
    if not raw:
        print('ffmpeg ما رجّعش صوت من', path); sys.exit(2)
    return np.frombuffer(raw, dtype='<f4').astype('float32'), sr


def f0_track(x, sr):
    import numpy as np
    hop = int(FRAME * sr)
    n = len(x) // hop
    lags = np.arange(int(sr / F0_MAX), int(sr / F0_MIN))
    out = np.zeros(n, dtype='float32')
    for i in range(n):
        fr = x[i * hop:(i + 1) * hop]
        if len(fr) < hop or float(np.abs(fr).max()) < 0.01:
            out[i] = 0.0; continue
        fr = fr - fr.mean()
        ac = np.correlate(fr, fr, 'full')[len(fr) - 1:]
        seg = ac[lags]
        if seg.size == 0 or ac[0] <= 0:
            continue
        k = int(np.argmax(seg))
        peak = float(seg[k])
        if peak / float(ac[0]) < 0.3:
            continue
        out[i] = sr / float(lags[k])
    return out, hop, sr


def segments(track, hop, sr, gap=GAP):
    import numpy as np
    voiced = track > 0
    segs = []
    start = None
    silent = 0
    gap_frames = int(gap / FRAME)
    for i, v in enumerate(voiced):
        if v:
            if start is None:
                start = i
            silent = 0
        elif start is not None:
            silent += 1
            if silent >= gap_frames:
                segs.append((start, i - silent + 1)); start = None; silent = 0
    if start is not None:
        segs.append((start, len(voiced)))
    out = []
    for a, b in segs:
        vals = track[a:b]
        vals = vals[vals > 0]
        if len(vals) < MIN_FRAMES:
            continue
        out.append({'start': round(a * hop / sr, 2), 'end': round(b * hop / sr, 2),
                    'median': round(float(np.median(vals)), 1), 'frames': int(len(vals))})
    return out


def load_lines(issue):
    sp = 'issues/issue-%s-sync.json' % issue
    if not os.path.exists(sp):
        return None, 'مفيش سينك للعدد'
    d = json.load(open(sp, encoding='utf-8'))
    lines = []
    for g in d.get('segments', []):
        if isinstance(g.get('lines'), list):
            for ln in g['lines']:
                if ln.get('speaker'):
                    lines.append(ln)
        elif g.get('speaker'):
            lines.append(g)
    return (lines or None), ('السينك مش سطر بسطر' if not lines else '')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--issue', required=True)
    ap.add_argument('--audio')
    ap.add_argument('--lines')
    a = ap.parse_args()
    n = a.issue.zfill(2)
    audio = a.audio
    if not audio:
        page = 'read-%s.html' % n
        if os.path.exists(page):
            import re
            s = open(page, encoding='utf-8').read()
            m = re.search(r'<audio[^>]*src="([^"?]+)', s)
            audio = m.group(1) if m else None
    if not audio or not os.path.exists(audio):
        print('العدد %s: مفيش ملف صوت — راسب' % n); return 1
    lines = None
    if a.lines:
        lines = json.load(open(a.lines, encoding='utf-8'))
        note = ''
    else:
        lines, note = load_lines(n)
    x, sr = decode(audio)
    track, hop, sr = f0_track(x, sr)
    segs = segments(track, hop, sr)
    if not lines:
        print('العدد %s: %s — الفحص جاهز ومستني سينك سطر بسطر. (قِست %d جملة صوتية في الملف)'
              % (n, note or 'مفيش بيانات متكلمين', len(segs)))
        return 0
    bad = []
    for ln in lines:
        sp = ln.get('speaker', '')
        st, en = float(ln.get('start', 0)), float(ln.get('end', 0))
        inside = [s['median'] for s in segs if s['end'] > st and s['start'] < en]
        if not inside:
            continue
        med = sorted(inside)[len(inside) // 2]
        is_mary = 'مريم' in sp or 'mary' in sp.lower()
        if is_mary and med < FEMALE_MIN:
            bad.append((sp, round(st, 1), med, 'مريم لازم > ١٦٥'))
        elif (not is_mary) and med > MALE_MAX:
            bad.append((sp, round(st, 1), med, 'الراوي لازم < ١٦٠'))
    if bad:
        print('العدد %s: راسب — %d سطر بصوت غلط' % (n, len(bad)))
        for b in bad[:12]:
            print('   %s عند %.1fs — وسيط %.1f هرتز (%s)' % b)
        return 1
    print('العدد %s: ناجح — كل سطر بصوت متكلمه' % n)
    return 0


if __name__ == '__main__':
    sys.exit(main())
