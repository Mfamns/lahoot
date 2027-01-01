# -*- coding: utf-8 -*-
"""يرسم ختم لُوجُوس (الخلفية) بدقة عالية ٢٤٠٠px بنفس شكل اللوجو: دايرة + صليب + الاسم.
المخرجات: assets/images/wm-seal.png (ختم كبير بيغطي الشاشة) و wm-tile.png (٥١٢px للتكرار الخفيف)
"""
from PIL import Image, ImageDraw, ImageFont
import os
ROOT='/tmp/lahoot'; S=2400
NAVY=(20,18,31); GOLD=(138,106,31)
img=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(img)
c=S//2
# حلقة خارجية + حلقة داخلية رقيقة
for r,w,a in ((S*0.487,10,110),(S*0.462,4,70)):
    d.ellipse((c-r,c-r,c+r,c+r),outline=NAVY+(a,),width=int(w))
# الصليب بأطراف مدبّبة
def bar(x0,y0,x1,y1,a=150):
    d.polygon([(x0,y0),(x1,y1)],fill=None)
def cross(cx,cy,L,T,a=150):
    # عمودي
    d.polygon([(cx-T,cy-L),(cx+T,cy-L),(cx+T*0.42,cy+L*0.62),(cx-T*0.42,cy+L*0.62)],fill=NAVY+(a,))
    # رأسه المدبّب
    d.polygon([(cx-T,cy-L),(cx,cy-L-T*1.9),(cx+T,cy-L)],fill=NAVY+(a,))
    # أفقي
    d.polygon([(cx-L*0.92,cy-T),(cx+L*0.92,cy-T),(cx+L*0.62,cy+T*0.42),(cx-L*0.62,cy+T*0.42)],fill=NAVY+(a,))
    # طرفين مدبّبين
    d.polygon([(cx-L*0.92,cy-T),(cx-L*0.92-T*1.9,cy),(cx-L*0.92,cy+T)],fill=NAVY+(a,))
    d.polygon([(cx+L*0.92,cy-T),(cx+L*0.92+T*1.9,cy),(cx+L*0.92,cy+T)],fill=NAVY+(a,))
    # الجوهرة
    d.ellipse((cx-T*0.62,cy-T*0.62,cx+T*0.62,cy+T*0.62),outline=NAVY+(min(255,a+40),),width=int(T*0.34))
# صليب بأطراف مدبّبة، مرسوم من هندسة واحدة
cx, cy = c, int(S*0.395)
T   = S*0.043          # نصف سُمك
Lt  = S*0.150          # طول لأعلى
Lb  = S*0.195          # طول لتحت
Lh  = S*0.196          # نصف العرض الأفقي
E   = S*0.062          # طول الطرف المدبّب
A   = 150
d.rectangle((cx-T, cy-Lt, cx+T, cy+Lb), fill=NAVY+(A,))
d.rectangle((cx-Lh, cy-T, cx+Lh, cy+T), fill=NAVY+(A,))
d.polygon([(cx-T, cy-Lt), (cx+T, cy-Lt), (cx, cy-Lt-E)], fill=NAVY+(A,))
d.polygon([(cx-T, cy+Lb), (cx+T, cy+Lb), (cx, cy+Lb+E*0.85)], fill=NAVY+(A,))
d.polygon([(cx-Lh, cy-T), (cx-Lh, cy+T), (cx-Lh-E, cy)], fill=NAVY+(A,))
d.polygon([(cx+Lh, cy-T), (cx+Lh, cy+T), (cx+Lh+E, cy)], fill=NAVY+(A,))
# الجوهرة
g=S*0.030
d.ellipse((cx-g, cy-g, cx+g, cy+g), fill=(251,250,246,255), outline=NAVY+(A+45,), width=int(S*0.009))
# الاسم
f=ImageFont.truetype(os.path.join(ROOT,'assets/fonts/NotoKufiArabic-Bold.ttf'),int(S*0.108))
t='لُوجُوس'
bb=d.textbbox((0,0),t,font=f); tw=bb[2]-bb[0]
d.text((c-tw/2-bb[0], int(S*0.660)-bb[1]), t, font=f, fill=NAVY+(A,))
fp='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
if os.path.exists(fp):
    f2=ImageFont.truetype(fp,int(S*0.026))
    t2='L O G O S'; bb2=d.textbbox((0,0),t2,font=f2)
    d.text((c-(bb2[2]-bb2[0])/2-bb2[0], int(S*0.845)), t2, font=f2, fill=NAVY+(110,))
img.save(os.path.join(ROOT,'assets/images/wm-seal.png'))
img.resize((512,512),Image.LANCZOS).save(os.path.join(ROOT,'assets/images/wm-tile.png'))
print('ok', img.size)
