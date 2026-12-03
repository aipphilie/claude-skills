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

HERE = Path(__file__).resolve().parent
WORK = Path(os.environ["NETUPI_WORK"])
ROOT = HERE.parents[1]
FONT = ROOT / "render/avtokredit/kod/fonts/Oswald-Bold.ttf"
POSES = Path(os.environ["NETUPI_POSES"])
W, H, FPS = 1080, 1920, 30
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
groups = [words[i:i+3] for i in range(0, len(words), 3)]
caption_times = [group[0][1] for group in groups]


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


def banknote(d, x, y, value="1 000", green=True):
    rect(d, (x-167,y-78,x+167,y+78), GREEN if green else GOLD, 15)
    rect(d, (x-152,y-63,x+152,y+63), None, 12, INK, 3)
    d.ellipse((x-48,y-48,x+48,y+48), outline=INK, width=4)
    text(d, value, x, y, 64, max_width=264)


def calendar(d, x, y, weeks=False):
    rect(d,(x-355,y-246,x+355,y+258),WHITE,24,width=8)
    rect(d,(x-333,y-225,x+333,y-130),GOLD,15,None)
    text(d,"ПРОДУКТЫ" if weeks else "ГРАФИК ПЛАТЕЖЕЙ",x,y-180,52)
    names=("1 НЕД.","2 НЕД.","3 НЕД.","4 НЕД.") if weeks else ("ПН","ВТ","СР","ЧТ","ПТ","СБ")
    for idx, label in enumerate(names):
        cols = 2 if weeks else 3
        dx=x-302+(idx%cols)*(614/cols)
        dy=y-96+(idx//cols)*137
        rect(d,(dx,dy,dx+614/cols-14,dy+116),GREEN if weeks else BLUE,13,None)
        text(d,label,dx+(614/cols-14)/2,dy+54,48)


def paper(d,x,y,rows,u,base=WHITE):
    rect(d,(x-323,y-310,x+323,y+301),base,22,width=7)
    for i,(label,color) in enumerate(rows):
        dy=y-209+i*141+103*(1-ease((u-i*.068)/.25))
        rect(d,(x-291,dy-46,x+291,dy+49),color,11,None)
        text(d,label,x,dy,53,max_width=550)


@lru_cache(maxsize=12)
def supermarket(number):
    with Image.open(WORK / f"kassa-{number:03}.jpg") as frame:
        shift=round(130*ease((number-57)/43))
        return frame.crop((205+shift,0,1085+shift,720))


def stage(im,idx,mode,u,t):
    d=ImageDraw.Draw(im)
    j=ease(u/.33)
    c=505
    if mode=="kassa":
        first=cuts[1]
        seconds=(t-first)*.96 if idx<4 else 3.9+u*.44
        img=supermarket(min(108,max(1,round(seconds*24)+1)))
        if idx<4:
            im.paste(img,(64,545))
            d.rectangle((64,545,943,1264),outline=INK,width=6)
        else:
            im.paste(img,(64,545))
            d.rectangle((64,545,943,1264),outline=INK,width=6)
            tile(im,"ЕДА ИЗ БУДУЩЕЙ ЗАРПЛАТЫ",c,1211,770,68)
    elif mode in ("hero","stop","end"):
        hero(im,"stop" if mode=="stop" else "walkR" if mode=="end" else "point",
             c+(u*145 if mode=="end" else 0),1300,600,u)
        if mode=="hero":
            banknote(d,265,1140,"−",False)
    elif mode in ("sheet","rate","paid","rank","mark","next"):
        rows=[("КРЕДИТКА   32%",GOLD),("КРЕДИТ   19%",BLUE),("РАССРОЧКА   0%",GREEN)]
        if mode=="sheet":
            rows=[("КРЕДИТКА",GOLD),("КРЕДИТ",BLUE),("РАССРОЧКА",GREEN)]
        if mode=="paid":
            rows=[("КРЕДИТКА  ·  ПЛАТЁЖ",GREEN),("КРЕДИТ  ·  ПЛАТЁЖ",GREEN),("РАССРОЧКА  ·  ПЛАТЁЖ",GREEN)]
        if mode in ("mark","next"):
            rows=[("КРЕДИТКА ЗАКРЫТА",GREEN),("КРЕДИТ   19%",GOLD if mode=="next" else BLUE),("РАССРОЧКА   0%",BLUE)]
        paper(d,c,933,rows,u)
    elif mode in ("salary","expenses","compare","deficit","surplus","result"):
        values={
            "salary": [("ЗАРПЛАТА   80 000",GREEN)],
            "expenses": [("ЖИЛЬЁ",BLUE),("ПРОДУКТЫ",GOLD),("ДОРОГА",GREEN)],
            "compare": [("ДОХОД   80 000",GREEN),("РАСХОДЫ   −51 000",BLUE),("ОСТАЛОСЬ   29 000",GOLD)],
            "deficit": [("ОСТАТОК   29 000",BLUE),("ПЛАТЕЖИ   −36 000",RED),("НЕ ХВАТАЕТ   7 000",GOLD)],
            "surplus": [("ОСТАТОК   29 000",BLUE),("ПЛАТЕЖИ   −21 000",GREEN),("ОСТАЛОСЬ   8 000",GOLD)],
            "result": [("ДОХОД",GREEN),("− БАЗОВЫЕ РАСХОДЫ",BLUE),("− ПЛАТЕЖИ ПО ДОЛГАМ",GOLD)]
        }
        paper(d,c,936,values[mode],u)
        if mode=="salary":
            for k in range(3):
                banknote(d,c+(k-1)*121,1010+k*58-j*13)
    elif mode in ("call","receipt","pen"):
        if mode=="call":
            hero(im,"call",c-79,1280,590,u)
            for k in range(3):
                r=35+k*36+(u*80)%34
                d.arc((c+80-r,787-r,c+80+r,787+r),-57,58,fill=RED,width=8)
        elif mode=="receipt":
            paper(d,c,945,[("ПЛАТЁЖ В МЕСЯЦ",BLUE),("СРОК",GREEN),("СУММА ВСЕХ ВЫПЛАТ",GOLD)],u)
        else:
            paper(d,c,939,[("ПОСЛЕ ВСЕХ ПЛАТЕЖЕЙ",BLUE),("ОСТАЁТСЯ:",GOLD),("_____________",WHITE)],u)
            p=220+ease(u/.6)*423
            d.line((p,1113,p+165,963),fill=INK,width=30)
            d.line((p+85,1036,p+166,963),fill=GOLD,width=36)
    elif mode in ("calendar","weeks"):
        calendar(d,c,945-45*(1-j),mode=="weeks")
    elif mode in ("split","arrow","cash"):
        if mode=="split":
            paper(d,c,937,[("ОСТАТОК   8 000",BLUE),("ЗАПАС   3 000",GREEN),("ДОСРОЧНО   5 000",GOLD)],u)
        elif mode=="arrow":
            banknote(d,210+420*j,984,"5 000")
            d.line((319,808,697,808),fill=RED,width=19)
            d.polygon(((699,771),(754,809),(699,846)),fill=RED)
        else:
            for k in range(4):
                banknote(d,322+(k%2)*360,816+(k//2)*207+43*(1-ease((u-k*.09)/.30)),str(k+1))
    else:
        raise ValueError(mode)


@lru_cache(maxsize=470)
def subtitle(i, active):
    items=groups[i]
    size=54
    while sum(font(size).getlength(w[0])+20 for w in items)>762:
        size-=2
    widths=[round(font(size).getlength(w[0])) for w in items]
    im=Image.new("RGB",(sum(widths)+20*len(widths)+24,90),INK)
    d=ImageDraw.Draw(im)
    left=22
    for j,(word,*_) in enumerate(items):
        if j==active:
            rect(d,(left-6,9,left+widths[j]+6,80),GOLD,9,None)
        text(d,word,left+widths[j]/2,43,size,INK if j==active else WHITE)
        left+=widths[j]+20
    return im


def frame(t):
    idx=bisect_right(cuts,t)-1
    at,mode,heading=shots[idx]
    u=t-at
    im=Image.new("RGB",(W,H),PAPER)
    stage(im,idx,mode,u,t)
    tile(im,heading,505,370-37*(1-ease(u/.22)),824,89)
    i=bisect_right(caption_times,t)-1
    if i>=0 and t <= groups[i][-1][2]+.16:
        near=bisect_right([w[1] for w in groups[i]],t)-1
        p=subtitle(i,near)
        im.paste(p,(505-p.width//2,1364))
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
    fx={"kassa":("09-kassa.mp3",.094),"stop":("05-klik.mp3",.14),"deficit":("26-bum.mp3",.09),
        "surplus":("04-pop.mp3",.1),"rank":("03-perehod-swipe.mp3",.09),
        "mark":("07-pravilno.mp3",.085),"weeks":("04-pop.mp3",.079),"pen":("05-klik.mp3",.09),
        "end":("19-udar-final.mp3",.095)}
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
        sheet=Image.new("RGB",(854,960),INK)
        for i,at in enumerate(cuts):
            shot=frame(at+.28)
            shot.thumbnail((122,240))
            sheet.paste(shot,(i%7*122,i//7*240))
        sheet.save(args.preview)
    if args.covers:
        args.covers.mkdir(parents=True,exist_ok=True)
        for tag,title,sub,shot in (("a","ОПЯТЬ В ДОЛГ?","КАК ВЫЙТИ ИЗ КРУГА",102),
                                  ("b","ЗАРПЛАТА УШЛА","КАК ВЫЛЕЗТИ ИЗ ДОЛГОВ",70)):
            im=Image.new("RGB",(W,H),PAPER)
            im.paste(supermarket(shot),(64,570))
            d=ImageDraw.Draw(im)
            d.rectangle((64,570,943,1289),outline=INK,width=7)
            tile(im,title,505,365,820,122)
            tile(im,sub,505,1393,785,58,WHITE)
            im.save(args.covers/f"ne-tupi-dolgi-oblozhka-{tag}.jpg",quality=95,subsampling=0)
    if args.audio:
        audio(args.audio)
    if args.video:
        render(args.start,args.end,args.video)
