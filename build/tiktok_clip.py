# -*- coding: utf-8 -*-
"""كليب تيك توك عمودي (٩:١٦، ٤٥ ثانية) من صوت العدد نفسه + نصه المشكول.
الاستخدام: python3 build/tiktok_clip.py 7 --start 238.7 --dur 45
المخرجات: assets/tiktok/logos-XX-tiktok.mp4  (والبيانات: clip_url + video_ready في issues/index.json)
"""
import io, json, os, re, subprocess, sys, textwrap

ROOT='/tmp/lahoot'
def rd(p): return io.open(os.path.join(ROOT,p),encoding='utf-8').read()

def main():
    n=int(sys.argv[1])
    start=float(sys.argv[sys.argv.index('--start')+1]) if '--start' in sys.argv else None
    dur=float(sys.argv[sys.argv.index('--dur')+1]) if '--dur' in sys.argv else 45.0
    sync=json.loads(rd('issues/issue-%02d-sync.json'%n))
    if start is None:
        # نقطة البداية الافتراضية: أول قسم حقيقي بعد المقدمة/كلمة العدد/الآية
        skip=('مُقَدِّمَة','كَلِمَةُ العَدَد','آيَةُ العَدَد')
        pick=[s for s in sync['segments'] if not any(k in s['heading'] for k in skip)]
        start=float((pick[0] if pick else sync['segments'][0])['words'][0]['s'])
    words=[w for s in sync['segments'] for w in s['words'] if start <= w['s'] < start+dur]
    if not words: raise SystemExit('مفيش كلمات في النافذة')
    idx=json.loads(rd('issues/index.json')); it=next(x for x in idx['issues'] if x['issue']==n)
    title=it['title']; num=it['number_ar']; date=it.get('date','')
    # تقسيم الكلمات لثلاث بطاقات
    k=max(1,len(words)//3)
    chunks=[words[i:i+k] for i in range(0,len(words),k)][:3]
    while len(chunks)<3: chunks.append(chunks[-1])
    os.makedirs(os.path.join(ROOT,'assets/tiktok'),exist_ok=True)
    frames=[]
    def frame(i,text,big=False,sub=''):
        html=['<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">',
              '<link rel="stylesheet" href="assets/fonts/fonts.css"><style>',
              '*{box-sizing:border-box}html,body{margin:0;width:720px;height:1280px;overflow:hidden;background:linear-gradient(160deg,#120E2B,#2B1B7A 60%,#0E9E88)}',
              'body{font-family:\'KufiAr\',sans-serif;color:#fff;display:flex;align-items:center;justify-content:center;padding:150px 60px 130px}',
              '.card{width:100%;text-align:center}',
              '.k{font-size:24px;color:#D8A63A;margin-bottom:26px}',
              '.t{font-size:%dpx;line-height:1.7;font-weight:700}'%(40 if big else 34),
              '.s{font-size:22px;color:#CFC9EA;margin-top:30px}',
              '.brand{position:fixed;top:24px;right:24px;display:flex;align-items:center;gap:10px;font-size:20px;color:#D8A63A}',
              '.brand .bug{background:#F7F2E6;border-radius:50%;padding:5px;display:flex;box-shadow:0 4px 14px rgba(0,0,0,.45)}',
              '.brand img{height:80px;width:80px;border-radius:50%;display:block}',
              '.link{position:fixed;bottom:34px;left:0;right:0;text-align:center;font-size:22px;color:#EDE9FA;opacity:.9}',
              '</style></head><body>',
              '<div class="brand"><span class="bug"><img src="assets/logo-t.png" alt=""></span></div>',
              '<div class="card"><div class="k">%s · %s</div><div class="t">%s</div>%s</div>'%(num,date,text,('<div class="s">%s</div>'%sub if sub else '')),
              '<div class="link">mfamns.github.io/lahoot</div></body></html>']
        tk=os.path.join(ROOT,'.tk'); os.makedirs(tk,exist_ok=True); p=os.path.join(ROOT,'.tkframe-%d.html'%i)
        io.open(p,'w',encoding='utf-8').write(''.join(html))
        out=os.path.join(tk,'frame-%d.png'%i)
        subprocess.run(['google-chrome','--headless','--disable-gpu','--no-sandbox','--hide-scrollbars',
                        '--window-size=720,1280','--force-device-scale-factor=1','--virtual-time-budget=6000','--screenshot='+out,'file://'+p],
                       check=True,capture_output=True)
        return out
    frames.append(frame(0,title,big=True,sub='٤٥ ثانية من العدد'))
    for j,ch in enumerate(chunks,1):
        frames.append(frame(j,' '.join(w['w'] for w in ch)))
    # ffmpeg: 3 صور + صوت مقتطع
    mp3=it.get('audio_url') or 'assets/issues/logos-%02d.mp3'%n
    out_mp4='assets/tiktok/logos-%02d-tiktok.mp4'%n
    per=dur/len(frames)
    inputs=[]
    for f in frames: inputs += ['-loop','1','-t','%.2f'%per,'-i',f]
    filt=''.join('[%d:v]scale=720:1280,setsar=1,fade=t=in:st=0:d=0.4,fade=t=out:st=%.2f:d=0.4[v%d];'%(i,per-0.4,i) for i in range(len(frames)))
    concat=''.join('[v%d]'%i for i in range(len(frames)))+'concat=n=%d:v=1:a=0[v]'%len(frames)
    cmd=['ffmpeg','-y']+inputs+['-ss',str(start),'-t',str(dur),'-i',mp3,
         '-filter_complex',filt+concat,'-map','[v]','-map',str(len(frames))+':a',
         '-c:v','libx264','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','128k','-shortest',out_mp4]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode!=0:
        print('ffmpeg error:',r.stderr[-800:]); return 1
    pr=subprocess.run(['ffprobe','-v','quiet','-show_entries','format=duration','-of','csv=p=0',out_mp4],capture_output=True,text=True)
    dur_out=float((pr.stdout or '0').strip() or 0)
    tags=' '.join('#'+x.replace(' ','_') for x in (it.get('theology') or it.get('types') or []))
    cap='%s\n%s #لُوجُوس #الكنيسة_القبطية\nhttps://mfamns.github.io/lahoot/%s'%(
        title, ('%s '%tags) if tags else '', it.get('text_url') or 'read-%02d.html'%n)
    it['clip_url']=out_mp4; it['video_ready']=True; it['clip_seconds']=round(dur_out,1)
    it['clip_url_full']='https://mfamns.github.io/lahoot/'+out_mp4
    it['clip_caption']=cap
    json.dump(idx,io.open(os.path.join(ROOT,'issues/index.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('✅',out_mp4,'%.1fs'%dur_out)
    return 0

if __name__=='__main__':
    sys.exit(main())
