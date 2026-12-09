"""Render the Wi-Fi reel. Paths to transient media are supplied by the caller."""
from inserts import cutaway
import bisect
import json
import math
import os
import subprocess as sp
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = Path(os.environ["WIFI_OUT"])
WORK = Path(os.environ["WIFI_WORK"])
POSES = Path(os.environ["NETUPI_POSES"])
OUT.mkdir(parents=True,exist_ok=True)
shots = json.loads((WORK/"timeline.json").read_text())
starts = [s["at"] for s in shots]
duration = max(40,shots[-1]["end"]+1.18,shots[-1]["at"]+2.55)
W,H = 1080,1920
ink, cream, gold, alert = "#19242a","#fff8e9","#ffd60a","#ff785e"
@lru_cache(maxsize=180)
def font(size,mono=False):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if mono else ROOT/"render/avtokredit/kod/fonts/Oswald-Bold.ttf"
    return ImageFont.truetype(str(path),size)
def label(d,xy,s,size,fill=ink,limit=850,mono=False):
    while font(size,mono).getlength(s)>limit:
        size-=1
    d.text(xy,s,font=font(size,mono),anchor="mm",fill=fill)
def box(d,b,c,r=24,line=ink,w=5):
    d.rounded_rectangle(tuple(round(n) for n in b),r,fill=c,outline=line,width=w)
def line(d,pts,fill,width):
    d.line(pts,fill=fill,width=width,joint="curve")
def cup(d,x,y,z):
    def p(a,b): return (x+a*z,y+b*z)
    def ellipse(a,b,c,e,color,edge=None,w=1):
        d.ellipse([p(a,b),p(c,e)],fill=color,outline=edge,width=w)
    ellipse(-169,66,169,121,"#a39c86",ink,4)
    ellipse(-161,60,159,108,cream,ink,4)
    ellipse(60,-55,157,49,cream,ink,6)
    ellipse(83,-34,139,27,"#b2916c",ink,4)
    box(d,(*p(-110,-80),*p(98,83)),cream,round(z*48))
    ellipse(-110,-99,98,-49,"#ece4d3",ink,5)
    ellipse(-96,-91,85,-57,"#784b36")
    d.arc([p(-62,-87),p(45,-63)],0,255,fill="#e0b981",width=4)
@lru_cache(maxsize=2)
def cafe(warm):
    wall,glass = ("#ffbf79","#ffda86") if warm else ("#68b9b1","#a9eee0")
    im=Image.new("RGB",(W,H),wall);d=ImageDraw.Draw(im)
    # Large street-facing window, skyline and cast shadows.
    box(d,(65,405,625,1095),glass,3,w=13)
    for x,top in [(75,797),(160,710),(240,830),(354,680),(467,730),(539,655)]:
        d.rectangle((x,top,x+75,1077),fill="#578a99")
        for wy in range(top+20,1030,52):
            for wx in range(x+12,x+72,24):d.rectangle((wx,wy,wx+11,wy+22),fill=glass)
    for x in (93,305,519):line(d,[(x,411),(x,1086)],ink,10)
    line(d,[(70,639),(620,639)],ink,10)
    for x in (726,949):
        line(d,[(x,360),(x,520)],ink,5)
        d.polygon([(x-72,580),(x-34,518),(x+34,518),(x+72,580)],fill=ink)
        d.ellipse((x-64,571,x+64,588),fill="#ffe4a8")
    box(d,(700,675,1040,902),ink,r=10)
    label(d,(870,720),"ESPRESSO",42,cream,300)
    for y,k in [(782,160),(816,110),(850,195)]:
        line(d,[(750,y),(750+k,y)],"#aebbb1",4)
    d.polygon([(0,1100),(1080,963),(1080,1920),(0,1920)],fill="#b68e69")
    for x in range(-1300,1800,232):
        line(d,[(750+x*.24,1006),(x,1920)],"#987555",4)
    return im

@lru_cache(maxsize=90)
def sprite(p,n,h):
    files=sorted((POSES/p).glob("*.png"))
    with Image.open(files[n%len(files)]) as pic:
        return pic.crop((29,337,1030,1621)).resize((round(1001*h/1284),h),Image.Resampling.LANCZOS)
def hero(im,p,x,b,h,u):
    img=sprite(p,int(u*13)%18,h);im.paste(img,(round(x-img.width/2),round(b-h)),img)
def wifi(d,x,y,color):
    for radius in (15,28,41):
        d.arc((x-radius,y-radius,x+radius,y+radius),218,322,fill=color,width=5)
    d.ellipse((x-4,y-4,x+4,y+4),fill=color)
def phone(d,x,y,mode,u):
    # Portrait prop with separate layers for chassis, glass, controls and touch.
    x=int(x); y=int(y)
    def b(x1,y1,x2,y2,c,r=18,edge=ink,w=4):
        box(d,(x+x1,y+y1,x+x2,y+y2),c,r,edge,w)
    def txt(a,b,s,size,color=ink,limit=397):
        label(d,(x+a,y+b),s,size,color,limit)
    b(-248,-300,250,333,"#36464b",50)
    b(-250,-320,239,320,ink,49)
    b(-232,-303,221,297,"#f8f5e9",36)
    b(-51,-285,45,-268,ink,12)
    if mode in ("net","pick","cover"):
        txt(-12,-187,"Wi-Fi",68)
        for i in range(2):
            h=-93+135*i
            b(-209,h-35,198,h+65,"#ffe777" if i==int((u*.8)%2) else "#ece9de")
            wifi(d,x-155,y+h+24,ink);txt(26,h+13,"COFFEE_GUEST",42,limit=285)
        txt(0,222,"ДОСТУПНЫЕ СЕТИ",23,limit=335)
        px=x+113+int(9*math.sin(3*u));py=y+90+int(11*math.cos(3*u))
        d.polygon([(px,py),(px+68,py+44),(px+38,py+50),(px+23,py+77)],fill=gold,outline=ink,width=5)
    elif mode=="chat":
        txt(0,-195,"Сообщения",52)
        b(-170,-97,140,1,"#e2e5df");txt(-11,-51,"Ты где?",48)
        b(-92,24,189,121,"#c1dca4");txt(44,72,"Уже в кафе",46)
        txt(45,170,"Доставлено",30)
    elif mode=="toggle":
        txt(0,-185,"Настройки Wi-Fi",52)
        txt(0,-73,"Автоподключение",44)
        on=u<.72
        b(-79,1,79,80,gold if on else "#adb6b1",43)
        left=26 if on else -67
        d.ellipse((x+left,y+13,x+left+53,y+67),fill=cream,outline=ink,width=4)
        txt(0,170,"Включено" if on else "Выключено",43)
    else:
        txt(0,-178,"Войти ещё раз?",55)
        b(-182,-63,176,22,"#fffdfa");txt(0,-22,"• • • • • •",42)
        b(-180,65,175,155,alert);txt(0,107,"ВОЙТИ",48)
        txt(0,232,"МАКЕТ СТРАНИЦЫ",24)
def badge(d,y,text,bg=gold):
    size=75
    while font(size).getlength(text)>817:size-=1
    width=int(font(size).getlength(text)+90)
    box(d,(544-width/2,y-46,552+width/2,y+65),ink)
    box(d,(532-width/2,y-57,540+width/2,y+54),bg)
    label(d,(536,y-2),text,size,limit=820)
@lru_cache(maxsize=1)
def avatar():
    return Image.open(ROOT/"branding/ne-vpn/avatar-A-shchit.png").convert("RGB").resize((410,410),Image.Resampling.LANCZOS)
def panel(d,xy,text,bg):
    x,y=xy
    box(d,(x-232,y-66,x+232,y+66),bg)
    wifi(d,x-156,y+20,ink);label(d,(x+35,y),text,43,limit=292)
def artwork(i,u,cover=False):
    s=shots[i];m=s["mode"]
    im=cafe(i>=9).copy();d=ImageDraw.Draw(im)
    if m in ("net","pick","cover","chat","login","toggle"):
        cup(d,191,1080,.82)
        hero(im,"reach",805,1235,380,u)
        phone(d,526+int(7*math.sin(2*u)),950+int(7*math.sin(2.4*u)),m,u)
    elif m in ("cafe","cup","bar"):
        hero(im,"point" if m=="bar" else "hold",580,1225,530,u)
        d.polygon([(0,1210),(1080,1117),(1080,1338),(0,1390)],fill="#d5ad80",outline=ink,width=6)
        cup(d,486 if m=="cup" else 330,1175,1.3 if m=="cup" else .91)
        if m=="bar":panel(d,(738,785),"СЕТЬ КАФЕ",cream)
        for j in range(3):
            sy=int(12*math.sin(u*3+j))
            d.arc((305+j*19,1002+sy,341+j*19,1043+sy),70,252,fill=cream,width=4)
    elif m=="twin":
        hero(im,"shrug",540,1311,390,u)
        panel(d,(436,759),"COFFEE_GUEST",cream)
        panel(d,(623,923),"COFFEE_GUEST",gold if i==4 else cream)
        if i==4:label(d,(542,621),"КОПИЯ",65,ink)
    elif m in ("pass","packet"):
        box(d,(144,660,936,1250),ink,37)
        label(d,(540,742),"ПРОВЕРКА СОЕДИНЕНИЯ",31,cream,680,True)
        if m=="pass":
            for j in range(6):
                x=318+86*j
                d.ellipse((x-14,911,x+14,939),fill=alert if u*6>j else "#899393")
            line(d,[(230,994),(850,994)],cream,3)
            label(d,(540,1100),"КОМУ УЙДЁТ ПАРОЛЬ?",60,gold,710)
        else:
            for j in range(3):
                x=220+int((u*125+j*183)%561)
                box(d,(x,894,x+125,985),cream,7)
                line(d,[(x,897),(x+61,946),(x+121,897)],ink,5)
            label(d,(540,1110),"БЕЗ ШИФРОВАНИЯ",57,alert)
    elif m=="tunnel":
        box(d,(110,713,970,1198),ink,36)
        for y in (899,997):line(d,[(220,y),(860,y)],gold,10)
        for j in range(4):
            x=234+int((j*150+u*177)%602)
            box(d,(x,925,x+45,971),cream,8)
        label(d,(300,1086),"ТЕЛЕФОН",44,cream)
        label(d,(755,1086),"VPN-СЕРВЕР",44,cream)
    else:
        box(d,(228,628,852,1265),cream,38)
        im.paste(avatar(),(335,651))
        label(d,(540,1108),"NE VPN",91,ink)
        label(d,(540,1202),"МАКЕТ • БЕЗ ЗАПИСИ ЭКРАНА" if m=="brand" else "ССЫЛКА В ШАПКЕ ПРОФИЛЯ",35,ink,565)
    span=max(.1,s["end"]-s["at"])
    fraction=min(1,u/span)
    insert = False if cover else cutaway(im,i,u,fraction,label)
    # Push into the working area while titles and captions stay locked.
    if not cover:
        z = (0.045 if i%2 else 0.09) * min(1,u*2.7)
        if i in (0,5,6,8,11): z+=.115
        cx=540+int(min(35,400*z)*math.sin(1.7*u+i))
        cy=965
        if i in (0,2,5,6,8,10,14) and .32 < fraction < .69 and not insert:
            z+=.36
            cy=961
        region=(int(cx-(540/(1+z))),int(cy-(550/(1+z))),
                int(cx+(540/(1+z))),int(cy+(550/(1+z))))
        im.paste(im.crop(region).resize((1080,1100),Image.Resampling.BILINEAR),(0,415))
    # Editorial masthead and a scene progress strip live outside caption space.
    d.rectangle((0,0,W,405),fill=ink)
    label(d,(540,271),"НЕ ТУПИ   /   ЦИФРОВАЯ ЖИЗНЬ",31,cream,815,True)
    label(d,(540,342),"ЦЕНА БЕСПЛАТНОГО WI-FI",63,cream)
    badge(d,493, "КАКАЯ ИЗ НИХ ПОДДЕЛЬНАЯ?" if cover else s["title"])
    # Each act carries its own accent through the poster and progress bar.
    accent=("#45dec7" if i<6 else "#ff786b" if i<9 else "#ffca45")
    d.polygon([(0,0),(630,0),(202,181),(0,181)],fill=accent)
    for k in range(7):
        x=745+65*k
        d.line((x,0,x-163,184),fill="#354753",width=15)
    d.rectangle((0,1510,1080,H),fill=ink)
    for k in range(9):
        x=115*k-60
        d.arc((x,1652,x+225,1960),181,340,fill="#334551",width=4)
    for j in range(len(shots)):
        x=154+j*48
        d.rounded_rectangle((x,1513,x+36,1521),4,fill=gold if j<=i else "#7c695a")
    if not cover and i and u<.12:
        pos=int((u/.12)*1250)
        d.polygon([(pos-145,565),(pos-87,565),(pos-190,1310),(pos-249,1310)],fill=accent)
    if cover:
        badge(d,1398,"НЕ ПОДКЛЮЧАЙСЯ ВСЛЕПУЮ")
    return im
def pretty(w):
    return {"вайфае":"Wi-Fi","вайфай.":"Wi-Fi.","ви-пи-эн":"VPN","ви-пи-эн.":"VPN.","эн-и":"NE"}.get(w.lower(),w)
def captions(d,s,t):
    words=s["words"]
    n=max(0,bisect.bisect_right([w[1] for w in words],t)-1)
    if t>s["end"]+.17:return
    g=n//3*3
    vals=[pretty(v[0]).upper() for v in words[g:g+3]]
    f=82
    while sum(font(f).getlength(w) for w in vals)+26*(len(vals)-1)>825:f-=2
    widths=[font(f).getlength(w) for w in vals]
    x=(W-sum(widths)-26*(len(vals)-1))/2
    for j,(w,width) in enumerate(zip(vals,widths)):
        active=j==n-g
        y=1420-int(5*max(0,1-(t-words[n][1])*10)) if active else 1420
        if active:box(d,(x-10,y-f*.63,x+width+10,y+f*.65),gold,14,None,0)
        d.text((x+width/2,y),w,font=font(f),anchor="mm",fill=ink,stroke_width=0 if active else 5,stroke_fill=cream)
        x+=width+26
def timecode(t):
    ms=round(t*1000)
    return f"00:{ms//60000:02d}:{ms//1000%60:02d},{ms%1000:03d}"
if __name__=="__main__":
    artwork(0,0,True).save(OUT/"ne_vpn_cover.png")
    cues=[]
    for s in shots:
        words=s["words"]
        for n in range(0,len(words),6):
            g=words[n:n+6]
            cues.append(f"{len(cues)+1}\n{timecode(g[0][1])} --> {timecode(g[-1][2])}\n"+' '.join(pretty(w[0]) for w in g))
    (OUT/"ne_vpn_reel_A.srt").write_text('\n\n'.join(cues)+'\n')
    proc=sp.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i",str(WORK/"mix.wav"),"-c:v","libx264","-threads","4","-force_key_frames",str(math.ceil(starts[1]*30)/30),"-preset","veryfast","-crf","17","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",str(OUT/"ne_vpn_reel_A.mp4")],stdin=sp.PIPE)
    for frame in range(math.ceil(duration*30)):
        t=frame/30;i=max(0,bisect.bisect_right(starts,t)-1)
        im=artwork(i,max(0,t-starts[i]))
        captions(ImageDraw.Draw(im),shots[i],t)
        proc.stdin.write(im.tobytes())
    proc.stdin.close()
    if proc.wait():raise SystemExit("FFmpeg failed")
