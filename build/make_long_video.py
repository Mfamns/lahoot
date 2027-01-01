# -*- coding: utf-8 -*-
"""فيديو العدد الطويل: صوت العدد + صفحاته، بنفس ترتيب السينك (صفحة/ثانية).
الاستخدام: python3 build/make_long_video.py 7 [--vbitrate 260k] [--out assets/videos/logos-07.mp4]
"""
import io, json, os, subprocess, sys

ROOT='/tmp/lahoot'
def rd(p): return io.open(os.path.join(ROOT,p),encoding='utf-8').read()
def dur(p):
    return float(subprocess.run(['ffprobe','-v','quiet','-show_entries','format=duration','-of','csv=p=0',p],
                                capture_output=True,text=True).stdout.strip() or 0)

def main():
    n=int(sys.argv[1])
    vb=sys.argv[sys.argv.index('--vbitrate')+1] if '--vbitrate' in sys.argv else '260k'
    out=sys.argv[sys.argv.index('--out')+1] if '--out' in sys.argv else 'assets/videos/logos-%02d.mp4'%n
    idx=json.loads(rd('issues/index.json')); it=next(x for x in idx['issues'] if x['issue']==n)
    au=it.get('audio_url')
    if not au: raise SystemExit('⛔ مفيش صوت للعدد %d — مينفعش يتعمل فيديو'%n)
    sync=json.loads(rd('issues/issue-%02d-sync.json'%n))
    total=dur(os.path.join(ROOT,au))
    # نافذة كل صفحة من السينك
    wins=[]
    for seg in sync['segments']:
        w=seg['words']
        if not w: continue
        wins.append((float(w[0]['s']), float(w[-1]['e']), int(seg.get('page') or 1)))
    wins.sort()
    if all(p<=1 for _,_,p in wins):
        # السينك مفيهوش أرقام صفحات: نوزّع الصفحات بالتساوي على زمن العدد
        imgs_n=len([x for x in os.listdir(os.path.join(ROOT,'assets/pdfimg/issue-%02d'%n)) if x.endswith('.jpg')])
        t0=wins[0][0]; t1=wins[-1][1] or (t0+1)
        wins=[(s,e,1+int((s-t0)/max(1.0,(t1-t0))*(imgs_n-1))) for s,e,_ in wins]
    pdir='assets/pdfimg/issue-%02d'%n
    imgs=sorted(os.listdir(os.path.join(ROOT,pdir)))
    if not imgs: raise SystemExit('مفيش صور صفحات في '+pdir)
    def img(p):
        p=max(1,min(p,len(imgs)))
        return os.path.join(ROOT,pdir,imgs[p-1])
    # بناء جدول (صورة، مدة)
    plan=[]
    t=0.0
    for s,e,p in wins:
        if s>t+0.4: plan.append((img(wins[0][2]), s-t)); t=s
        d=max(0.8, e-s)
        if plan and plan[-1][0]==img(p): plan[-1]=(plan[-1][0], plan[-1][1]+d)
        else: plan.append((img(p), d))
        t=e
    if total>t+0.4: plan.append((img(wins[-1][2]), total-t))
    # قائمة concat
    lst=os.path.join(ROOT,'.tk','longlist-%02d.txt'%n); os.makedirs(os.path.dirname(lst),exist_ok=True)
    with io.open(lst,'w',encoding='utf-8') as f:
        for path,d in plan:
            f.write("file '%s'\nduration %.3f\n"%(path,d))
        f.write("file '%s'\n"%(plan[-1][0]))
    os.makedirs(os.path.join(ROOT,os.path.dirname(out)),exist_ok=True)
    cmd=['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-i',os.path.join(ROOT,au),
         '-filter_complex','[0:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:color=0x0B0A1F,fps=10,format=yuv420p[v]',
         '-map','[v]','-map','1:a','-c:v','libx264','-preset','veryfast','-tune','stillimage',
         '-b:v',vb,'-maxrate','400k','-bufsize','1200k','-c:a','aac','-b:a','64k','-ac','1',
         '-movflags','+faststart','-shortest',os.path.join(ROOT,out)]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode!=0: print('ffmpeg:',r.stderr[-600:]); return 1
    mb=os.path.getsize(os.path.join(ROOT,out))/1048576.0
    it['video_url']=out; it['video_seconds']=round(dur(os.path.join(ROOT,out)),1)
    it['video_mb']=round(mb,1); it['video_ready']=True
    json.dump(idx,io.open(os.path.join(ROOT,'issues/index.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('✅ %s  %.1fs  %.1fMB  (%d صفحة في الجدول)'%(out,it['video_seconds'],mb,len(plan)))
    return 0

if __name__=='__main__': sys.exit(main())
