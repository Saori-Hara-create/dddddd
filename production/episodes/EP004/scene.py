"""EP004 miniature paper opera. Coordinates are in a 720 x 1280 stage."""
from pathlib import Path
from functools import lru_cache
from math import sin, cos, pi, exp
import random
import subprocess
import wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from imageio_ffmpeg import get_ffmpeg_exe

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
OUT = HERE.parents[2] / "exports" / "EP004_final.mp4"
W,H,FPS,DURATION = 720,1280,24,18
INK = "#27213a"
GOLD = "#ecc989"
PINK = "#e49b99"
CREAM = "#fff0cc"
TAU = 2*pi
def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)
def ramp(t,a,b):
    return ease((t-a)/(b-a))
@lru_cache(None)
def font(size,style='georgiab'):
    return ImageFont.truetype('C:/Windows/Fonts/'+style+'.ttf',size)
def paste(im,s,x,y,scale=1,angle=0):
    if scale!=1:
        s=s.resize((max(1,round(s.width*scale)),max(1,round(s.height*scale))),Image.Resampling.LANCZOS)
    if angle:
        s=s.rotate(angle,Image.Resampling.BICUBIC,expand=True)
    im.paste(s,(int(x-s.width/2),int(y-s.height/2)),s)
def star(d,x,y,r,fill):
    d.polygon([(x,y-r),(x+r*.22,y-r*.22),(x+r,y),(x+r*.22,y+r*.22),(x,y+r),(x-r*.22,y+r*.22),(x-r,y),(x-r*.22,y-r*.22)],fill)
def stage():
    rng=random.Random(9)
    y,x=np.mgrid[:H,:W]
    halo=np.exp(-((x-351)/345)**2-((y-580)/470)**2)
    grain=np.random.default_rng(84).normal(0,2,(H,W))
    rgb=np.array([22,26,48])+halo[:,:,None]*np.array([35,45,49])+grain[:,:,None]
    im=Image.fromarray(np.uint8(np.clip(rgb,0,255)));d=ImageDraw.Draw(im)
    # Hand-cut moon, star cloth and overlapping painted ridgelines.
    d.ellipse((119,330,236,447),fill='#cfbaa2');d.ellipse((151,309,253,420),fill='#354254')
    for _ in range(102):
        sx=rng.randint(0,W);sy=rng.randint(225,825);star(d,sx,sy,rng.uniform(1,5),'#b2ae9d')
    for level,(yy,col,amp) in enumerate([(735,'#465765',35),(765,'#354c58',46),(801,'#273b4d',28)]):
        pts=[(i,yy+amp*sin(i/91+level*2)+12*cos(i/36)) for i in range(-20,751,10)]
        d.polygon(pts+[(750,870),(-20,870)],col)
    d.rectangle((0,849,W,1080),fill='#73504d')
    for n in range(-8,12):
        d.line((360+(n-.5)*55,850,360+n*140,1060),fill='#463744',width=2)
    for yy in [858,877,911,966,1033]:
        d.line((0,yy,720,yy),fill='#a57764',width=2)
    # Curtains, alternating velvet folds, embroidered hems and tiebacks.
    for side in (-1,1):
        def pos(u): return u if side==-1 else W-u
        end=lambda yy: 42+96*(1-ease((yy-155)/495))+24*ease((yy-660)/220)
        for i in range(25):
            frac=(25-i)/25
            pts=[(pos(end(yy)*frac),yy) for yy in range(140,910,8)]
            v=int(51+48*(.5+.5*cos(i*1.1)))
            d.polygon([(pos(0),140)]+pts+[(pos(0),906)],(v,28+v//10,48+v//9))
        d.line([(pos(end(yy)),yy) for yy in range(140,910,8)],fill=GOLD,width=3)
        for j in range(4):
            d.line((pos(0),650+j*4,pos(50),625+j*4),fill='#c69e63',width=3)
        d.line((pos(43),638,pos(62),694),fill=GOLD,width=3)
        d.ellipse((pos(62)-5,690,pos(62)+5,708),fill=GOLD)
    for j in range(3):
        pts=[(x,166+j*13+67*abs(sin(pi*x/240))) for x in range(0,721,4)]
        d.polygon([(0,0),(720,0)]+pts[::-1],['#98644f','#a7805e','#642d41'][j]);d.line(pts,fill=GOLD,width=3)
    d.rectangle((0,80,720,121),fill='#352839')
    for yy in (84,91,114,120):d.line((0,yy,720,yy),fill='#ad825a',width=2)
    for i in range(12):star(d,i*65,103,5,GOLD)
    for x in range(27,721,61):
        d.ellipse((x-8,914,x+8,926),fill='#ffdca1',outline='#644151',width=2)
    return im
def wing():
    im=Image.new('RGBA',(165,205));d=ImageDraw.Draw(im)
    contour=[(154,138),(142,97),(125,64),(89,32),(48,11),(20,8),(8,18),(9,44),(21,82),(40,111),(62,131),(39,131),(25,142),(29,160),(55,185),(85,195),(108,188),(133,163)]
    d.polygon(contour,'#cf795f');d.line(contour+[contour[0]],fill=INK,width=5)
    d.polygon([(14,20),(46,20),(96,52),(128,94),(113,89),(72,61),(31,56)],'#eecb92')
    d.polygon([(31,67),(68,78),(117,114),(140,137),(111,125),(69,104)],'#763f53')
    for x,y in [(18,21),(31,39),(43,20),(67,53),(51,145),(65,171),(91,168)]:
        d.line((147,138,x,y),fill='#6c4f55',width=2)
    for x,y,r in [(70,76,17),(65,151,11)]:
        for rr,c in [(r+5,'#e9b47d'),(r,INK),(r-5,'#79a6a1'),(r-9,'#f8dcad')]:
            d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=c)
    for i in range(7):
        x=20+6*i;y=49+8*i;d.ellipse((x,y,x+4,y+5),fill=CREAM)
    return im
WING=wing()
@lru_cache(maxsize=200)
def diva(phase,emotion):
    im=Image.new('RGBA',(410,440));d=ImageDraw.Draw(im)
    s=WING.resize((int(124+phase*3),186),Image.Resampling.LANCZOS)
    im.alpha_composite(s,(196-s.width,137));im.alpha_composite(s.transpose(Image.Transpose.FLIP_LEFT_RIGHT),(214,137))
    # Pleated evening gown, opera gloves, pearl collar.
    for x in [179,229]:
        d.line((x,344,x-5,395),fill=INK,width=6);d.ellipse((x-18,389,x+4,400),fill='#261d30')
    gown=[(177,191),(231,191),(225,245),(263,341),(279,365),(250,374),(232,368),(211,379),(194,372),(164,378),(138,366),(163,310),(184,247)]
    d.polygon(gown,'#185c65');d.line(gown+[gown[0]],fill=INK,width=4)
    for x in range(151,267,14):d.line((202+(x-207)*.23,250,x,365),fill='#77a8a0',width=2)
    d.ellipse((176,155,236,226),fill='#e5bd8a',outline=INK,width=4)
    for x in range(177,232,8):d.ellipse((x,210+5*sin((x-177)/55*pi),x+8,219+5*sin((x-177)/55*pi)),fill=CREAM,outline='#97746b')
    d.ellipse((155,100,249,180),fill='#e9cc9c',outline=INK,width=4)
    for sign in [-1,1]:
        bx=202+sign*18
        pts=[(bx,112),(bx+sign*6,89),(bx+sign*20,66),(bx+sign*32,52)]
        d.line(pts,fill=INK,width=4)
        for j in range(7):
            x=bx+sign*(5+3*j);y=92-j*4
            d.line((x,y,x+sign*10,y-15),fill='#e9cca0',width=3)
    for j in range(5):d.ellipse((182+8*j,95-3*sin(j),193+8*j,112),fill='#f6d8a6',outline='#967d68')
    for x in [182,222]:
        if emotion=='bow':d.arc((x-10,128,x+10,145),0,180,fill=INK,width=4)
        else:
            d.ellipse((x-11,119,x+10,144),fill=CREAM,outline=INK,width=3)
            off=5 if emotion=='side' else (-4 if emotion=='shock' else 0)
            d.ellipse((x+off-4,126,x+off+4,139),fill=INK)
            d.line((x-11,120+(5 if emotion=='side' else 0),x+7,117+(6 if emotion=='side' else 0)),fill=INK,width=3)
    if emotion=='shock':d.ellipse((196,151,207,164),fill=INK)
    elif emotion=='side':d.line((193,157,208,154),fill=INK,width=3)
    else:d.arc((192,142,213,158),5,150,fill=INK,width=3)
    for sign in [-1,1]:
        y=214 if emotion=='bow' else 244
        d.line([(201+sign*25,218),(200+sign*47,251),(201+sign*66,y)],fill=INK,width=8)
        d.ellipse((195+sign*66,y-6,207+sign*66,y+6),fill=CREAM)
    return im
@lru_cache(None)
def fan(n,flap):
    im=Image.new('RGBA',(100,90));d=ImageDraw.Draw(im)
    a=['#dfb879','#b794ba','#95b9af','#d99d8d'][n%4];b=['#8e6359','#6c536e','#517778','#935b61'][n%4]
    for sign in [-1,1]:
        L=17+flap*3
        pts=[(50,52),(50+sign*L,15),(50+sign*(L+7),22),(50+sign*(L+3),44),(50+sign*18,63),(50+sign*24,69),(50+sign*12,78)]
        d.polygon(pts,a);d.line(pts+[pts[0]],fill=INK,width=2)
        x=50+sign*(L-4);d.ellipse((x-5,30,x+5,41),fill=b,outline=CREAM,width=1)
        d.line((50,53,x,34),fill=b,width=2)
    d.ellipse((43,38,57,68),fill=b,outline=INK,width=2)
    d.ellipse((40,29,60,47),fill=a,outline=INK,width=2)
    for sign in [-1,1]:d.line((50+sign*4,31,50+sign*13,19),fill=CREAM,width=2)
    return im
def sign_art():
    im=Image.new('RGBA',(172,94));d=ImageDraw.Draw(im)
    d.rounded_rectangle((4,15,168,78),radius=7,fill='#174849',outline=INK,width=5)
    d.rounded_rectangle((11,22,161,71),radius=3,outline='#a6e3c4',width=2)
    d.text((86,46),'EXIT',font=font(40,'bahnschrift'),fill='#c1ffda',anchor='mm',stroke_width=1)
    return im
SIGN=sign_art()
BASE=stage()
def frame(t):
    im=BASE.copy();d=ImageDraw.Draw(im)
    # Side exit is part of the set long before it takes its bow.
    d.rectangle((528,687,646,850),fill='#192d37',outline='#b89a71',width=4)
    d.rectangle((544,708,632,849),outline='#4b5c5f',width=3);d.ellipse((611,778,620,787),fill=GOLD)
    bow=sin(pi*ramp(t,14.8,16.55))
    d.line((565,620,565,656),fill='#ad916a',width=2);d.line((609,620,609,656),fill='#ad916a',width=2)
    paste(im,SIGN,587,658+12*bow,.75,-22*bow)
    sweep=ramp(t,5.0,7.0)
    lx=324-162*sweep
    light=1-ramp(t,9.4,9.56)
    if light:
        layer=Image.new('RGBA',im.size);ld=ImageDraw.Draw(layer)
        ld.polygon([(513,224),(540,225),(lx+105,851),(lx-107,851)],fill=(255,221,159,round(48*light)))
        ld.ellipse((lx-108,824,lx+108,870),fill=(255,224,162,round(110*light)))
        im.paste(layer,(0,0),layer)
    d=ImageDraw.Draw(im)
    d.ellipse((489,207,558,253),fill='#2d2733',outline=GOLD,width=3)
    d.ellipse((501,225,543,250),fill='#ffdfa0' if light else '#59515e',outline='#493745',width=2)
    bodybow=sin(pi*ramp(t,1.6,3.4)); emotion='side' if t>12.8 else ('shock' if t>3.45 else ('bow' if bodybow>.3 else 'smile'))
    paste(im,diva(round(4+3*sin(t*4)),emotion),325,662+bodybow*18+2*sin(t*2),1.02,-13*bodybow)
    # Brass microphone, with striped grille.
    d.line((401,709,401,854),fill=INK,width=7);d.line((399,709,399,854),fill=GOLD,width=2)
    d.ellipse((378,849,424,858),fill=INK)
    d.rounded_rectangle((386,672,416,714),radius=13,fill='#c5a878',outline=INK,width=4)
    for yy in range(681,707,5):d.line((392,yy,410,yy),fill=INK,width=2)
    # Velvet seats stay behind when the crowd flies off.
    d.rectangle((0,950,720,1280),fill='#201f33')
    for row in range(3):
        for j in range(8):
            x=j*102+(row%2)*47-20;y=978+row*74
            d.rounded_rectangle((x-38,y-19,x+38,y+54),radius=21,fill=['#683d4b','#593547','#493143'][row],outline='#93675e',width=3)
    rng=random.Random(131)
    crowd=[]
    for row in range(3):
        for j in range(8):
            x=j*102+(row%2)*47-20;y=970+row*74
            q=rng.random();rise=ramp(t,.1+q*.8,1.4+q*.8)
            gather=ramp(t,5+q*.65,7.45+q*.55)
            flee=ramp(t,9.72+q*.65,12.0+q*.75)
            a=j*.79+row*2
            tx=lx+cos(a)*68;ty=805+sin(a)*44-row*22
            x=x*(1-gather)+tx*gather;y=(y-rise*34)*(1-gather)+ty*gather
            x=x*(1-flee)+(581+cos(a)*92)*flee
            y=y*(1-flee)+(661+sin(a)*90)*flee-100*sin(pi*flee)
            x+=6*sin(t*3+a)*rise;y+=7*cos(t*3+a)*rise
            if flee>.9 and t>16.6:y-=8*abs(sin(t*8+a))
            crowd.append((y,x,(row+j)%4,round(4+3*sin(t*(9+q*3)+a)),.73+.18*row-.21*gather))
    for y,x,n,f,k in sorted(crowd):paste(im,fan(n,f),x,y,k)
    # Three editorial shots: first the star, then the migration, then the bow.
    zoom=1.05+.07*ramp(t,0,3.4) if t<4.4 else (1.0 if t<13.0 else 1.14+.09*ramp(t,13,16))
    cx=360 if t<13 else 430;cy=630 if t<13 else 656
    cw=W/zoom;ch=H/zoom
    left=min(max(0,cx-cw/2),W-cw);top=min(max(0,cy-ch/2),H-ch)
    im=im.crop((round(left),round(top),round(left+cw),round(top+ch))).resize((W,H),Image.Resampling.LANCZOS)
    d=ImageDraw.Draw(im)
    if t<3.15: caption='My first standing ovation.'
    elif t<5.45:caption="I hadn't sung yet."
    elif 13.0<=t<14.8:caption='My understudy.'
    else:caption=''
    if caption:
        f=font(36);tw=d.textlength(caption,font=f)
        d.rounded_rectangle(((W-tw)/2-18,1017,(W+tw)/2+18,1082),radius=9,fill='#272133',outline='#b69a76',width=2)
        d.text((360,1048),caption,font=f,fill=CREAM,anchor='mm')
    return im

def audio():
    sr=48000; mix=np.zeros(sr*DURATION)
    def put(t,s):
        i=round(t*sr);n=min(len(s),len(mix)-i);mix[i:i+n]+=s[:n]
    def tone(t,seconds,hz,amp,fall=3):
        u=np.arange(round(sr*seconds))/sr
        put(t,amp*(np.sin(TAU*hz*u)+.24*np.sin(TAU*2*hz*u))*np.minimum(1,u/.012)*np.exp(-fall*u/seconds)*np.minimum(1,(seconds-u)/.06))
    rng=np.random.default_rng(62)
    for t,hz in [(0,196),(.32,247),(.64,294),(1,392),(2.5,330),(3.45,185),(4.08,174),(5.1,220),(5.6,247),(6.13,294),(6.7,330),(7.4,370),(8.1,392),(9.46,82),(12.7,196),(14.82,330),(15.13,392),(15.58,494),(16.24,659),(17.1,196)]:
        tone(t,.8,hz,.13)
    for start,end,step in [(.25,3.08,.053),(5.3,8.95,.09),(10,12.85,.07),(15.85,17.64,.044)]:
        for t in np.arange(start,end,step):
            u=np.arange(2160)/sr;n=rng.normal(0,1,len(u))
            put(t+rng.uniform(0,.028),(.046 if start<15 else .071)*(n-np.roll(n,2))*.6*np.exp(-u*105)*np.minimum(1,u/.002))
    tone(9.45,.16,58,.22);tone(14.94,.23,745,.08)
    mix*=np.minimum(1,np.arange(len(mix))[::-1]/(sr*.17))
    with wave.open(str(ASSETS/'score.wav'),'wb') as w:
        w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes((mix/max(abs(mix))*.74*32767).astype('<i2').tobytes())
if __name__=='__main__':
    ASSETS.mkdir(exist_ok=True);OUT.parent.mkdir(exist_ok=True)
    BASE.save(ASSETS/'theatre.png');diva(5,'side').save(ASSETS/'diva.png');SIGN.save(ASSETS/'understudy.png');fan(5,6).save(ASSETS/'audience.png');audio()
    cmd=[get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-i',str(ASSETS/'score.wav'),'-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',str(OUT)]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for i in range(FPS*DURATION):p.stdin.write(frame(i/FPS).tobytes())
    finally:
        p.stdin.close()
    if p.wait():raise RuntimeError('FFmpeg failed')
