"""Render the EP001 comparison cut with local prototype dependencies."""
import argparse
from functools import lru_cache
from math import sin, pi
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont
from imageio_ffmpeg import get_ffmpeg_exe

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"
BENCH = Path(__file__).resolve().parent / "bench"
SIZE = (1080, 1920)
INK = "#172d32"
CREAM = "#fff4df"

@lru_cache()
def image(name, size):
    with Image.open(ASSETS / name) as src:
        return src.convert("RGBA").resize(size, Image.Resampling.BICUBIC)

@lru_cache()
def font(size):
    return ImageFont.truetype("arialbd.ttf", size)

def bubble(canvas, x, y, text, size, dark=False, centered=False):
    draw = ImageDraw.Draw(canvas)
    width = round(draw.textlength(text, font=font(size))) + 48
    if centered:
        x -= width // 2
    draw.rounded_rectangle((x, y, x+width, y+size+29), 24, fill=INK if dark else "#cee2df")
    draw.text((x+24, y+(size+29)//2), text, font=font(size), anchor="lm", fill=CREAM if dark else INK)

@lru_cache()
def layout(period, reaction, reply):
    canvas = image("backgrounds/apartment_day.png", SIZE).copy()
    canvas.alpha_composite(image("props/phone.png", (880,889)), (100,160))
    bubble(canvas,235,560,"Fine." if period else "Fine",46,True)
    if reply:
        bubble(canvas,182,705,"That period hurt.",46)
    pose = "shock" if reaction else "reach"
    canvas.alpha_composite(image(f"characters/Kit_{pose}.png",(430,532)),(182,1030))
    canvas.alpha_composite(image("characters/Hem_squint.png",(270,334)),(675,1180))
    return canvas.convert("RGB")

def ease(frame, end):
    t = min(1, frame / end)
    return 2*t*t if t < .5 else 1-(-2*t+2)**2/2

def scene(frame):
    canvas = layout(frame>=132,frame>=144,frame>=192).copy()
    travel = ease(frame,132)
    if travel < 1:
        x = 745-401*travel
        y = 1150-538*travel-300*sin(pi*travel)
        ImageDraw.Draw(canvas).ellipse((x,y,x+16,y+16),fill="#ff956e",outline=INK,width=3)
    zoom = 1+.045*ease(frame,150)
    dx,dy = [n*(1-1/zoom)/2 for n in SIZE]
    canvas = canvas.resize(SIZE,Image.Resampling.BICUBIC,box=(dx,dy,1080-dx,1920-dy))
    caption = "Don’t touch that sentence." if frame<120 else "I meant friendly fine." if frame>=216 else ""
    if caption:
        bubble(canvas,540,1570,caption,56,True,True)
    return canvas

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--still", type=int, choices=range(288), metavar="FRAME")
    args = parser.parse_args()
    BENCH.mkdir(exist_ok=True)
    if args.still is not None:
        scene(args.still).save(BENCH/"python-preview.png")
        return
    command = [get_ffmpeg_exe(),"-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24",
               "-s","1080x1920","-r","24","-i","pipe:0","-ss","8","-i",str(ASSETS/"audio/EP001_mix.wav"),
               "-t","12","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p",
               "-c:a","aac","-b:a","128k","-movflags","+faststart",str(BENCH/"python.mp4")]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as encoder:
        for frame in range(288):
            encoder.stdin.write(scene(frame).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg failed")

if __name__ == "__main__":
    main()
