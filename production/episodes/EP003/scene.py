"""Local EP003 POC. Run with the project's Pillow, NumPy and imageio-ffmpeg."""
from functools import lru_cache
from pathlib import Path
import math
import subprocess
import tempfile
import wave

import numpy as np
from PIL import Image, ImageDraw
from imageio_ffmpeg import get_ffmpeg_exe

FPS = 24
SECONDS = 20
ROOT = Path(__file__).resolve().parents[3]
INK = "#172938"
CREAM = "#fff0c9"
MINT = "#9de5b6"
GOLD = "#ffd581"
# Five-column pixel lettering for the on-screen English.
GLYPHS = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ:", [
    "0e11111f111111","1e11111e11111e","0f10101010100f","1e11111111111e",
    "1f10101e10101f","1f10101e101010","0f10101311110f","1111111f111111",
    "1f04040404041f","0702020212120c","11121418141211","1010101010101f",
    "111b1515111111","11191915131311","0e11111111110e","1e11111e101010",
    "0e11111115120d","1e11111e141211","0f10100e01011e","1f040404040404",
    "1111111111110e","11111111110a04","11111115151b11","11110a040a1111",
    "11110a04040404","1f01020408101f","00040400040400"]))
GLYPHS["!"] = "04040404040004"

def label(d, x, y, value, scale, color):
    for char in value:
        for row, bits in enumerate(bytes.fromhex(GLYPHS.get(char, "00"*7))):
            for col in range(5):
                if bits & (16 >> col):
                    px, py = x + col*scale, y + row*scale
                    d.rectangle((px,py,px+scale-1,py+scale-1), fill=color)
        x += scale*6

def smooth(t):
    t = min(1, max(0,t))
    return t*t*(3-2*t)

@lru_cache()
def skyline():
    im=Image.new("RGB",(360,640))
    d=ImageDraw.Draw(im)
    for y in range(640):
        u=min(1,y/510)
        d.line((0,y,359,y), fill=tuple(round(a+(b-a)*u) for a,b in zip((62,97,130),(251,192,144))))
    d.ellipse((184,167,259,242),fill="#ffdb99")
    for y,c,dx in [(310,"#b3a4a0",0),(342,"#829399",50),(392,"#647e85",20)]:
        pts=[(-80,y+80)]+[(i*41-70+dx,y+(-24 if i%2 else 20)+(i*23%29)) for i in range(14)]+[(440,640),(-80,640)]
        d.polygon(pts,fill=c)
    return im

def cliff(d,x,end,base):
    d.polygon([(x,base),(end,base),(end-8,base+24),(end-3,base+49),
               (end-17,base+79),(end-11,base+103),(end-29,base+139),
               (x+13,base+139),(x+7,base+86),(x+12,base+58),(x,base+34)],fill=INK)
    d.polygon([(x+3,base+8),(end-3,base+8),(end-13,base+36),(end-9,base+55),
               (end-25,base+93),(x+19,base+108),(x+13,base+55)],fill="#795850")
    for i in range(x+13,end-14,27):
        d.polygon([(i,base+15),(i+12,base+15),(i+2,base+63)],fill="#a77a62")
    d.rectangle((x,base-4,end,base+7),fill="#386661")
    d.rectangle((x,base-6,end,base-2),fill=MINT)

def castle(d,x,y,t):
    for offset,h in [(0,42),(35,61),(68,42)]:
        left=x+offset
        d.rectangle((left,y-h,left+22,y),fill="#596677",outline=INK,width=2)
        for a in (0,9,17):
            d.rectangle((left+a,y-h-6,left+a+5,y-h+2),fill=INK)
        d.rectangle((left+9,y-h+10,left+12,y-h+17),fill=GOLD)
    d.rectangle((x+13,y-30,x+77,y),fill="#92858a",outline=INK,width=2)
    d.rounded_rectangle((x+37,y-23,x+54,y+10),radius=8,fill=INK)
    d.line((x+46,y-65,x+46,y-88),fill=INK,width=2)
    d.polygon([(x+47,y-88),(x+66,y-85+int(math.sin(5*t)*2)),(x+47,y-78)],fill="#ff796c")

def dog(d,x,y,t,running):
    x,y=round(x),round(y)
    gait=int(3*math.sin(19*t)) if running else 0
    d.rectangle((x-14,y-15,x+5,y-5),fill="#f5ba66",outline=INK)
    for px,step in [(x-12,gait),(x+1,-gait)]:
        d.line((px,y-6,px+step,y),fill=INK,width=3)
    d.polygon([(x-14,y-9),(x-21,y-18),(x-19,y-22),(x-10,y-15)],fill="#f5ba66")
    d.rectangle((x+3,y-24,x+14,y-10),fill="#ffd99b",outline=INK)
    d.polygon([(x+3,y-21),(x+1,y-30),(x+9,y-24)],fill=INK)
    d.rectangle((x+13,y-17,x+19,y-13),fill=INK)
    d.point((x+11,y-20),fill=INK)
    d.rectangle((x+1,y-13,x+9,y-11),fill="#df6855")

def scene(frame):
    t=frame/FPS
    im=skyline().copy()
    d=ImageDraw.Draw(im)
    pull=smooth((t-10)/5)
    bank=round(238-129*pull)
    cliff(d,-75,109,389)
    cliff(d,bank,bank+196,389)
    castle(d,bank+11,382,t)
    # The stick and castle share world coordinates on the moving island.
    arc=smooth((t-3.2)/2.5)
    sx=round(72+(340-72)*arc-129*pull)
    sy=round(365+12*arc-92*math.sin(math.pi*arc))
    d.line((sx-7,sy+2,sx+8,sy-4),fill="#71382c",width=4)
    d.line((sx+1,sy,sx+2,sy-6),fill="#71382c",width=2)
    leap=smooth((t-5)/2.4)
    back=smooth((t-8.4)/1.3)
    dx=69+251*leap-100*back-129*pull
    dy=381-95*math.sin(math.pi*leap)
    if 9.7<t<15:
        dy+=16+2*math.sin(18*t)
    dog(d,dx,dy,t,5<t<15)
    if 7.5<t<8.3:
        label(d,round(dx+10),340,"!",2,GOLD)
    if t>17.75:
        d.line((sx,sy-18,sx,sy-10),fill=CREAM,width=2)
        d.line((sx-4,sy-14,sx+4,sy-14),fill=CREAM,width=2)
    d.rounded_rectangle((20,76,323,149),radius=8,fill=INK)
    small,large=("MAIN QUEST","REACH THE CASTLE") if t<3 else ("SIDE QUEST","FETCH!")
    if t>=15:small,large="MAIN QUEST","COMPLETE"
    if t>=18:small,large="SIDE QUEST","MISSING: STICK"
    label(d,34,90,small,2,MINT)
    label(d,34,118,large,3,CREAM)
    return im

def soundtrack(path):
    rate=44100
    pcm=np.zeros(rate*SECONDS)
    events=[(.2,330,.16),(3.1,500,.1),(3.25,665,.16),(5.1,750,.08),
            (7.4,180,.12),(9.8,130,.08),(15.15,550,.17),(15.36,825,.28),(18.15,260,.19)]
    events += [(10+i*.29,100+i*2,.15) for i in range(17)]
    for start,hz,dur in events:
        t=np.arange(int(dur*rate))/rate
        tone=.19*np.sin(2*np.pi*(hz*t+25*t*t))*np.sin(np.pi*t/dur)**2
        pos=round(start*rate)
        pcm[pos:pos+len(t)]+=tone
    with wave.open(str(path),"wb") as wav:
        wav.setparams((1,2,rate,0,"NONE",""))
        wav.writeframes((pcm*32767).astype("<i2").tobytes())

def main():
    output=ROOT/"exports"/"EP003_gaming_poc.mp4"
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        wav=Path(tmp)/"foley.wav"
        video=Path(tmp)/"cut.mp4"
        soundtrack(wav)
        cmd=[get_ffmpeg_exe(),"-loglevel","error","-f","rawvideo","-pix_fmt","rgb24",
             "-s","360x640","-r",str(FPS),"-i","pipe:0","-i",str(wav),"-vf",
             "scale=1080:1920:flags=neighbor","-c:v","libx264","-crf","18","-pix_fmt",
             "yuv420p","-c:a","aac","-movflags","+faststart",str(video)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as enc:
            for frame in range(FPS*SECONDS):
                enc.stdin.write(scene(frame).tobytes())
            enc.stdin.close()
            if enc.wait():raise RuntimeError("FFmpeg encode failed")
        video.replace(output)

if __name__=="__main__":
    main()
