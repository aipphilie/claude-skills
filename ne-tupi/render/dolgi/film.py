"""Вертикальный монтаж «Как вылезти из долгов»."""
from bisect import bisect_right
from functools import lru_cache
import argparse
import json
import math
import os
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw, ImageFont
import numpy as np

import props

HERE = Path(__file__).resolve().parent
WORK = Path(os.environ["NETUPI_WORK"])
ROOT = HERE.parents[1]
FONT = ROOT / "render/avtokredit/kod/fonts/Oswald-Bold.ttf"
POSES = Path(os.environ["NETUPI_POSES"])
W, H, FPS = 1080, 1920, 30
CX = W // 2
PAPER, WHITE, INK = "#f8f5ed", "#fffdf8", "#19191c"
GOLD, GREEN, RED, BLUE = "#ffd60a", "#a9c49b", "#d35543", "#b3d8e1"
data = json.loads((WORK / "align2.json").read_text())
raw = "".join(data["characters"])
start, end = data["character_start_times_seconds"], data["character_end_times_seconds"]
spoken = re.sub(r"\[[^]]*\]", lambda m: " " * len(m.group()), raw)
points = [(k, c.lower().replace("ё", "е")) for k, c in enumerate(spoken) if c.isalnum()]
normalized = "".join(c for _, c in points)
audio_duration = float(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_entries", "format=duration",
    "-of", "csv=p=0", str(WORK / "voice.mp3")], text=True))
FRAMES = math.ceil((audio_duration + .45) * FPS)
shots = []
cursor = 0
for row in (HERE / "plany.txt").read_text().splitlines():
    phrase, scene, heading = row.split("|", 2)
    query = "".join(c for c in phrase.lower().replace("ё", "е") if c.isalnum())
    at = normalized.index(query, cursor)
    shots.append((start[points[at][0]] if shots else 0, scene, heading))
    cursor = at + len(query)
cuts = [s[0] for s in shots]
words = [(m.group().upper().strip("«»"), start[m.start()], end[m.end()-1])
         for m in re.finditer(r"\S+", spoken) if any(c.isalnum() for c in m.group())]
groups = []
group = []
for word in words:
    group.append(word)
    line = " ".join(item[0] for item in group)
    if (word[0][-1] in ".!?…:»" or (word[0].endswith(",") and len(line)>7)
            or len(group)==3 or len(line)>13):
        groups.append(group)
        group=[]
if group:
    groups.append(group)
caption_times = [group[0][1]-.04 for group in groups]


@lru_cache(maxsize=150)
def font(size):
    return ImageFont.truetype(str(FONT), size)


def text(d, value, x, y, size=62, color=INK, max_width=780):
    while font(size).getlength(value) > max_width:
        size -= 2
    d.text((x, y), value, fill=color, font=font(size), anchor="mm")


def rect(d, coords, fill, r=19, outline=INK, width=5):
    d.rounded_rectangle(coords, r, fill=fill, outline=outline, width=width)


@lru_cache(maxsize=100)
def banner(value, width, size, bg, fg):
    while font(size).getlength(value) > width-46:
        size -= 2
    im = Image.new("RGBA", (width+9, size+59))
    d = ImageDraw.Draw(im)
    rect(d, (8, 8, width+7, size+57), INK)
    rect(d, (0, 0, width-1, size+49), bg)
    text(d, value, width//2, (size+48)//2, size, fg, width-44)
    return im


def tile(im, value, x, y, width=805, size=83, bg=GOLD, fg=INK):
    b = banner(value, width, size, bg, fg)
    im.paste(b, (round(x-b.width/2), round(y-b.height/2)), b)


def ease(u):
    return 1-(1-min(1, max(0, u)))**3


@lru_cache(maxsize=100)
def pose_image(pose, i, h):
    with Image.open(POSES / pose / f"{i:03}.png") as sprite:
        pic = sprite.crop((29, 337, 1030, 1621))
        return pic.resize((round(1001*h/1284), h), Image.Resampling.LANCZOS)


def hero(im, pose, x, foot, h, u):
    ImageDraw.Draw(im).ellipse((x-h*.22,foot-15,x+h*.23,foot+18), fill="#ded6c8")
    n = {"walkR":16,"stop":18}.get(pose,24)
    p = pose_image(pose, int(u*14) % n, h)
    im.paste(p, (round(x-p.width/2), round(foot-h)), p)


@lru_cache(maxsize=90)
def supermarket(number, close=False):
    with Image.open(WORK / f"kassa-{number:03}.jpg") as frame:
        if close:
            return frame.crop((650,160,1190,600)).resize((880,717),Image.Resampling.LANCZOS)
        shift=round(130*ease((number-57)/43))
        return frame.crop((205+shift,0,1085+shift,720))


@lru_cache(maxsize=4)
def background(theme):
    shades={
        "paper": (PAPER,"#eeeadf"),
        "warm": ("#f8f2e4","#ede2cb"),
        "cool": ("#f3f5ef","#e7ede2"),
        "red": ("#fbefe5","#f0dfd2"),
    }
    base,grid=shades[theme]
    im=Image.new("RGB",(W,H),base)
    d=ImageDraw.Draw(im)
    for y in range(520,1275,48):
        for x in range(156,925,48):
            d.ellipse((x,y,x+2,y+2),fill=grid)
    return im


def composition(idx, t):
    at,mode,_=shots[idx]
    u=t-at
    theme="red" if mode=="deficit" else "cool" if mode in ("surplus","paid","transfer") else (
        "warm" if mode in ("hook","card_lock","kassa","scanner","tap","loop") else "paper")
    im=background(theme).copy()
    d=ImageDraw.Draw(im)
    if mode in ("kassa","scanner","tap"):
        if mode=="kassa":
            n=min(83,1+round(u*26))
        elif mode=="scanner":
            n=min(93,56+round(u*31))
        else:
            n=min(108,89+round(u*27))
        pic=supermarket(n,mode=="tap")
        x=CX-pic.width//2
        y=895-pic.height//2
        props.box(d,(x,y,x+pic.width,y+pic.height),"#dfd2bd",21,width=7)
        im.paste(pic,(x,y))
        d.rectangle((x,y,x+pic.width-1,y+pic.height-1),outline=INK,width=5)
        if mode=="tap" and .13<u<.57:
            for k in range(3):
                r=22+(u-.13)*98+21*k
                d.arc((784-r,837-r,784+r,837+r),200,328,fill=GOLD,width=5)
    elif mode in ("hero","stop","end"):
        hero(im,"stop" if mode=="stop" else "walkR" if mode=="end" else "point",
             CX+(u*142 if mode=="end" else 0),1292,659,u)
        if mode=="stop" and u<.56:
            for side in (-1,1):
                for k in range(3):
                    x=CX+side*(237+64*ease(u/.48))
                    yy=763+k*83
                    props.lines(d,[(x,yy),(x+side*35,yy-13)],GOLD,12)
    elif not props.render(im,mode,u,text):
        raise ValueError(f"Неизвестный план: {mode}")
    if mode in ("hook","tap","bank","rate","deficit","transfer","rank","number") and u<.31:
        z=.098*(1-ease(u/.31))
        im=im.resize((W,H),Image.Resampling.BILINEAR,(CX*z,910*z,W-CX*z,H-(H-910)*z))
    return im


def action_cut(im, idx, t):
    at,mode,_=shots[idx]
    u=t-at
    if mode not in ("stop","transfer","weeks") or not 0 <= u < .16:
        return im
    previous=composition(idx-1,at-1/FPS)
    edge=round((W+170)*ease(u/.16))-90
    mask=Image.new("L",(W,H))
    d=ImageDraw.Draw(mask)
    d.polygon([(0,0),(edge+90,0),(edge-90,H),(0,H)],fill=255)
    previous.paste(im,(0,0),mask)
    ImageDraw.Draw(previous).line((edge+90,0,edge-90,H),fill=GOLD,width=15)
    return previous


SUB_Y = 1432
SUB_GAP = 40
SUB_MAX_WIDTH = 800


@lru_cache(maxsize=470)
def subtitle_word(word, active):
    face=font(88)
    width=int(face.getlength(word))+20
    im=Image.new("RGBA",(width,150))
    ImageDraw.Draw(im).text((10,8),word,font=face,fill=INK,stroke_width=8,
                            stroke_fill=GOLD if active else "#ffffff")
    return im


def subtitles(im,t):
    i=bisect_right(caption_times,t)-1
    if i<0 or t>=groups[-1][-1][2]+.6:
        return
    group=groups[i]
    active=bisect_right([word[1]-.03 for word in group],t)-1
    layers=[subtitle_word(word,j==active) for j,(word,*_) in enumerate(group)]
    width=sum(layer.width for layer in layers)+SUB_GAP*(len(layers)-1)
    scale=min(1,SUB_MAX_WIDTH/width)
    x=CX-width*scale/2
    k=min(1,max(0,(t-caption_times[i])/.14))-1
    overshoot=1+2.70158*k**3+1.70158*k**2
    y=SUB_Y+(1-overshoot)*30
    placements=[]
    for j,layer in enumerate(layers):
        cx=x+layer.width*scale/2
        pop=1+.14*(1-ease((t-group[j][1])/.12)) if j==active else 1
        size=scale*pop
        if j==active:
            rx=layer.width*size/2+12
            ry=66*size
            rect(ImageDraw.Draw(im),(cx-rx,y-ry,cx+rx,y+ry),GOLD,16,width=5)
        placements.append((layer,cx,size))
        x+=(layer.width+SUB_GAP)*scale
    for layer,cx,size in placements:
        if size!=1:
            layer=layer.resize((max(1,int(layer.width*size)),max(1,int(layer.height*size))),
                               Image.Resampling.BILINEAR)
        im.paste(layer,(int(cx-layer.width/2),int(y-layer.height/2)),layer)


def frame(t):
    idx=bisect_right(cuts,t)-1
    at,_,heading=shots[idx]
    u=t-at
    im=action_cut(composition(idx,t),idx,t)
    tile(im,heading,CX,370-37*(1-ease(u/.22)),824,89)
    subtitles(im,t)
    return im


def render(a,b,path):
    cmd=["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920",
         "-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-tune","animation",
         "-threads","2","-crf","18","-pix_fmt","yuv420p",str(path)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for i in range(a,b):
            encoder.stdin.write(frame(i/FPS).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg не смог собрать видео")


def audio(path):
    def decode(file):
        return np.frombuffer(subprocess.check_output([
            "ffmpeg","-v","error","-i",str(file),"-f","f32le","-ar","44100","-ac","1","-"]),dtype="<f4")
    arr=np.zeros(round(FRAMES/FPS*44100),dtype=np.float32)
    vo=decode(WORK/"voice.mp3")
    arr[:min(len(vo),len(arr))]=vo[:len(arr)]*.91
    fx={"hook":("01-vzhuh-korotkiy.mp3",.062),"kassa":("11-uvedomlenie.mp3",.089),
        "bank":("10-monetki.mp3",.10),"tap":("09-kassa.mp3",.094),
        "stop":("05-klik.mp3",.14),"rate":("28-tsik-bystro-a.mp3",.07),
        "deficit":("26-bum.mp3",.09),"shift":("03-perehod-swipe.mp3",.076),
        "surplus":("04-pop.mp3",.1),"transfer":("07-pravilno.mp3",.086),
        "rank":("03-perehod-swipe.mp3",.09),"mark":("20-pechat.mp3",.087),
        "weeks":("04-pop.mp3",.079),"envelopes":("13-klaviatura.mp3",.058),
        "pen":("05-klik.mp3",.09),"end":("19-udar-final.mp3",.095)}
    for at,mode,_ in shots:
        if mode not in fx:
            continue
        name,gain=fx[mode]
        sound=decode(ROOT/"zvuki"/name)
        i=round((at+.10)*44100)
        n=min(len(sound),len(arr)-i)
        arr[i:i+n]+=sound[:n]*gain
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","44100","-ac","1","-i","-",
                    "-c:a","aac","-b:a","160k",str(path)],input=np.clip(arr,-.93,.93).tobytes(),check=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--start",type=int,default=0)
    parser.add_argument("--end",type=int,default=FRAMES)
    parser.add_argument("--video",type=Path)
    parser.add_argument("--audio",type=Path)
    parser.add_argument("--preview",type=Path)
    parser.add_argument("--count",action="store_true")
    parser.add_argument("--covers",type=Path)
    args=parser.parse_args()
    if args.count:
        print(FRAMES)
    if args.preview:
        sheet=Image.new("RGB",(854,240*math.ceil(len(cuts)/7)),INK)
        for i,at in enumerate(cuts):
            end_of_shot=cuts[i+1] if i+1<len(cuts) else FRAMES/FPS
            shot=frame(min(at+.36,(at+end_of_shot)/2))
            shot.thumbnail((122,240))
            sheet.paste(shot,(i%7*122,i//7*240))
        sheet.save(args.preview)
    if args.covers:
        args.covers.mkdir(parents=True,exist_ok=True)
        for tag,title,sub,shot in (("a","ОПЯТЬ В ДОЛГ?","КАК ВЫЙТИ ИЗ КРУГА",102),
                                  ("b","ЗАРПЛАТА УШЛА","КАК ВЫЛЕЗТИ ИЗ ДОЛГОВ",70)):
            im=Image.new("RGB",(W,H),PAPER)
            im.paste(supermarket(shot),(CX-440,570))
            d=ImageDraw.Draw(im)
            d.rectangle((CX-440,570,CX+439,1289),outline=INK,width=7)
            tile(im,title,CX,365,820,122)
            tile(im,sub,CX,1393,785,58,WHITE)
            im.save(args.covers/f"ne-tupi-dolgi-oblozhka-{tag}.jpg",quality=95,subsampling=0)
    if args.audio:
        audio(args.audio)
    if args.video:
        render(args.start,args.end,args.video)
