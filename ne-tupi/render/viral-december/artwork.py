"""White studio sets and episode-specific props."""
from functools import lru_cache
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

INK="#19191c"
GOLD="#ffd60a"
WHITE="#ffffff"
RED="#e87868"
GRAY="#eae7e2"
ROOT=Path(__file__).resolve().parents[2]

@lru_cache(maxsize=180)
def face(size, symbols=False):
    path="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if symbols else ROOT/"render/avtokredit/kod/fonts/Oswald-Bold.ttf"
    return ImageFont.truetype(str(path),size)

def label(d,xy,text,size=67,fill=INK,width=790):
    symbols=any(c in text for c in "₽≈→")
    while face(size,symbols).getlength(text)>width:
        size-=1
    d.text(xy,text,font=face(size,symbols),anchor="mm",fill=fill)

def box(d,b,fill,edge=INK,r=24,w=6):
    d.rounded_rectangle(tuple(round(n) for n in b),r,fill=fill,outline=edge,width=w)

def title(d,text,y,fill=GOLD):
    size=69
    symbols=any(c in text for c in "₽≈→")
    while face(size,symbols).getlength(text)>760:
        size-=1
    width=face(size,symbols).getlength(text)+66
    box(d,(540-width/2+7,y-56+9,540+width/2+7,y+56+9),INK,None)
    box(d,(540-width/2,y-56,540+width/2,y+56),fill)
    label(d,(540,y),text,size,width=760)

def shadow(d,x,y,w):
    d.ellipse((x-w/2,y-11,x+w/2,y+11),fill="#ede8df")

def chocolate(d,x,y,w,accent,opened=False):
    shadow(d,x,y+115,w)
    box(d,(x-w/2,y-107,x+w/2,y+106),accent,r=18)
    if opened:
        box(d,(x-w/2+12,y-94,x+w/2-12,y+91),"#714435",r=12)
        for k in range(1,4):
            px=x-w/2+k*w/4
            d.line((px,y-89,px,y+89),fill="#a37961",width=5)
        d.line((x-w/2+18,y,x+w/2-18,y),fill="#a37961",width=5)
    else:
        d.polygon([(x-w/2+7,y+70),(x+w/2-8,y-76),(x+w/2-8,y+30),(x-w/2+7,y+96)],fill="#eab16e")
        label(d,(x,y),"ШОКОЛАД",49,width=w-30)

def draw_chocolate(d,k,u,fg):
    if k in (0,1,2):
        for i in range(2):
            x=320+440*i
            shrink=1-.20*min(1,max(0,(k-1)+u*.8)) if i else 1
            chocolate(d,x,873,346*shrink,fg,k==2)
            tag="100 ₽" if k<2 else ("100 Г","80 Г")[i]
            box(d,(x-132,1040,x+132,1132),GOLD)
            label(d,(x,1086),tag,51)
    else:
        x=540
        mass=100 if k==3 and u<1.6 else 80
        chocolate(d,x,853,430*mass/100,fg,True)
        box(d,(309,971,771,1008),INK,r=8)
        box(d,(349,1006,731,1192),fg,r=30)
        box(d,(398,1046,682,1149),WHITE,r=9)
        label(d,(540,1099),(f"{mass} Г" if k==3 else "125 ₽  /  100 Г"),55,width=255)

def cart(d,x,y,fx,extra):
    d.line([(x-235,y-196),(x-191,y-196),(x-145,y-38),(x+179,y-38)],fill=INK,width=10,joint="curve")
    d.polygon([(x-192,y-154),(x+203,y-154),(x+174,y-44),(x-157,y-44)],fill=fx,outline=INK,width=7)
    for dx in [-125,-54,23,96,164]:
        d.line((x+dx,y-147,x+dx-9,y-53),fill=INK,width=4)
    for dx in [-118,127]:
        d.ellipse((x+dx-23,y-21,x+dx+23,y+25),fill=INK)
        d.ellipse((x+dx-9,y-7,x+dx+9,y+11),fill=WHITE)
    if extra:
        offset=round(120*(1-min(1,extra)))
        box(d,(x-64,y-252-offset,x+50,y-148-offset),GOLD,r=9)

def draw_delivery(d,k,u,fg):
    if k in (0,1,3):
        cart(d,540,1059,fg,(.25 if k==0 else .60 if k==1 else min(1,u*2+.1)))
        box(d,(390,756,690,850),GOLD)
        label(d,(540,804),"0 ₽" if k<3 else "1 100 ₽",63)
    else:
        for i,(tag,value) in enumerate((("С ДОСТАВКОЙ","900 ₽"),("ДОБРАТЬ","1 100 ₽"))):
            x=325+430*i
            box(d,(x-184,770,x+184,1163),WHITE,r=19)
            for dx in range(-154,175,25):
                d.line((x+dx,1084,x+dx,1129),fill=INK,width=2+(dx%3))
            label(d,(x,841),tag,46,width=325)
            label(d,(x,971),value,65 if k!=2 else 59,INK,321)
        if k==2:
            box(d,(562,940,948,1000),fg,INK,8)
            label(d,(755,972),"780 + 120 ₽",42,width=326)

def present(d,x,y,s,fg):
    w=320*s;h=241*s
    box(d,(x-w/2,y-h/2,x+w/2,y+h/2),fg,r=18)
    box(d,(x-w/2-10,y-h/2-8,x+w/2+10,y-h/2+41),fg,r=11)
    d.rectangle((x-25*s,y-h/2-6,x+25*s,y+h/2-4),fill=GOLD)
    for sign in (-1,1):
        a,b=sorted((x,x+sign*116*s))
        d.ellipse((a,y-h/2-72*s,b,y-h/2+1),outline=INK,width=8)
    d.ellipse((x-18,y-h/2-21,x+18,y-h/2+16),fill=GOLD,outline=INK,width=5)

def draw_december(d,k,u,fg):
    shift=round(math.sin(u*2)*16)
    if k<3 or k==6:
        present(d,344+shift,929,1.04,fg)
        d.line([(465+shift,1024),(554,1093),(671,1039)],fill=INK,width=8)
        x=751
        box(d,(x-139,872,x+139,1109),WHITE)
        box(d,(x-139,871,x+139,957),GOLD)
        label(d,(x,916),"ЯНВАРЬ",53,width=244)
        label(d,(x,1021),"ПЛАТЁЖ",43,width=244)
    else:
        entries=(("ЕСТЬ","15 000 ₽"),("ОБЯЗАТЕЛЬНОЕ","9 000 ₽"),("ОСТАЛОСЬ","6 000 ₽"))
        for j,(tag,amount) in enumerate(entries):
            y=771+145*j
            box(d,(164,y,916,y+117),fg if j==2 else WHITE)
            label(d,(358,y+58),tag,48,width=353)
            label(d,(749,y+58),amount,59,width=248)

def draw_voice(d,k,u,fg):
    x=540
    y=950
    for ring in range(3):
        r=125+ring*61+round((u*34)%44)
        d.arc((x-r-107,y-r,x+r+107,y+r),193,280,fill=fg,width=9)
        d.arc((x-r-107,y-r,x+r+107,y+r),13,100,fill=fg,width=9)
    box(d,(321,683,759,1248),INK,r=55)
    box(d,(343,705,737,1219),WHITE,r=45)
    box(d,(469,711,611,732),INK,r=8)
    label(d,(x,800),"ВХОДЯЩИЙ" if k<3 else "ТВОИ КОНТАКТЫ",48,width=344)
    for j in range(13):
        h=10+round(43*abs(math.sin(u*7+j*.61)))
        px=411+22*j
        d.rounded_rectangle((px,947-h,px+9,947+h),4,fill=INK if k<3 else fg)
    col=RED if k<4 else fg
    box(d,(391,1043,689,1137),col)
    label(d,(x,1090),("СРОЧНО" if k<3 else "ЗАВЕРШИТЬ" if k==3 else "ПЕРЕЗВОНИТЬ"),42,width=269)

def draw_argument(d,k,u,fg):
    d.line((102,1128,978,1128),fill=INK,width=8)
    for j in (0,1):
        x=290+500*j
        d.polygon([(x-92,826),(x+92,826),(x+148,1114),(x-148,1114)],fill=fg if j==0 else "#f5f0ff")
        d.ellipse((x-110,1090,x+110,1120),fill=GRAY)
    if k<=2:
        for j,text in enumerate(("ТЫ ВСЕГДА…","Я ТАК И ЗНАЛ")):
            x=305+j*465;y=643+round(12*math.sin(3*u+j))
            box(d,(x-184,y-59,x+184,y+59),WHITE)
            label(d,(x,y),text,43,width=333)
    else:
        box(d,(185,584,895,708),WHITE)
        label(d,(540,647),"МЫ ВИДИМСЯ В ПЯТНИЦУ?",55,width=650)

PROPS={"chocolate":draw_chocolate,"delivery":draw_delivery,"december":draw_december,"voice":draw_voice,"argument":draw_argument}
