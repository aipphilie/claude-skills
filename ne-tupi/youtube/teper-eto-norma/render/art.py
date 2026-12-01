"""Рисованные декорации и реквизит для «Теперь это норма»."""
from functools import lru_cache
from pathlib import Path
import math
import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1920, 1080
INK, PAPER, WHITE = '#18181b', '#f8f5ed', '#fffdf8'
YEL, GRAY, BLUE = '#ffd60a', '#716b62', '#b9d5e6'
RUST, WOOD, GREEN = '#c64b36', '#ba8358', '#7d9b77'
ROOT = Path(__file__).resolve().parents[3]
FONT = ROOT / 'render/avtokredit/kod/fonts/Oswald-Bold.ttf'
POSES = Path(os.environ['NETUPI_POSES'])


@lru_cache(maxsize=100)
def font(size):
    return ImageFont.truetype(str(FONT), size)


def txt(d, xy, text, size, fill=INK, anchor='mm'):
    d.text(xy, text, font=font(size), fill=fill, anchor=anchor, spacing=6, align='center')


def box(d, coords, color, radius=22, stroke=INK, width=5):
    d.rounded_rectangle(tuple(int(v) for v in coords), radius, fill=color, outline=stroke, width=width)


def line(d, points, color=INK, width=6):
    d.line(points, fill=color, width=width, joint='curve')


def label(d, x, y, text, size=44, bg=YEL, fg=INK):
    r = d.textlength(text, font=font(size)) / 2 + 25
    box(d, (x-r, y-size*.69, x+r, y+size*.79), bg, 11, None)
    txt(d, (x,y), text, size, fg)


def ease(v):
    v = min(1, max(0, v))
    return 1-(1-v)**3


def interp(a, b, v):
    return a+(b-a)*v


def key(d, x, y, s=1):
    d.ellipse((x-49*s,y-49*s,x+49*s,y+49*s),fill=YEL,outline=INK,width=max(3,int(7*s)))
    d.ellipse((x-16*s,y-16*s,x+16*s,y+16*s),fill=PAPER,outline=INK,width=max(2,int(4*s)))
    d.polygon([(x+44*s,y-16*s),(x+150*s,y-16*s),(x+174*s,y+9*s),(x+146*s,y+35*s),
               (x+126*s,y+35*s),(x+126*s,y+13*s),(x+104*s,y+13*s),(x+104*s,y+33*s),
               (x+75*s,y+33*s),(x+75*s,y+17*s),(x+44*s,y+17*s)], fill=YEL, outline=INK, width=max(3,int(7*s)))


def cup(d, x, y, s=1):
    for side in (-1,1):
        cx=x+side*77*s
        d.ellipse((cx-41*s,y-41*s,cx+41*s,y+47*s),fill='#df9b27',outline=INK,width=max(2,int(6*s)))
    d.polygon([(x-90*s,y-65*s),(x+90*s,y-65*s),(x+76*s,y+42*s),(x+34*s,y+80*s),
               (x+15*s,y+85*s),(x+15*s,y+124*s),(x+65*s,y+124*s),(x+65*s,y+146*s),
               (x-65*s,y+146*s),(x-65*s,y+124*s),(x-15*s,y+124*s),(x-15*s,y+85*s),
               (x-35*s,y+80*s),(x-76*s,y+42*s)],fill=YEL,outline=INK,width=max(2,int(7*s)))
    txt(d,(x,y+2*s),'1',int(65*s))


def pizza(d, x, y, s=1, eaten=False):
    box(d,(x-220*s,y-152*s,x+220*s,y+134*s),'#d3a272',int(18*s),INK,max(2,int(6*s)))
    box(d,(x-200*s,y-135*s,x+200*s,y+102*s),'#f2cf99',int(14*s),'#9f6b48',max(2,int(4*s)))
    if eaten:
        d.pieslice((x-110*s,y-127*s,x+110*s,y+93*s),190,244,fill='#ffbc5b',outline=INK,width=max(2,int(3*s)))
    else:
        d.ellipse((x-110*s,y-127*s,x+110*s,y+93*s),fill='#ed9c50',outline='#9d573c',width=max(2,int(11*s)))
        for a in range(0,360,60):
            r=math.radians(a)
            line(d, [(x,y-17*s),(x+106*s*math.cos(r),y-17*s+106*s*math.sin(r))], '#b87139', max(2,int(3*s)))
    for dx,dy in ([(-58,-65),(-42,-93)] if eaten else [(-58,-65),(-46,29),(-8,-85),(20,44),(49,-57),(66,11),(-19,-8)]):
        d.ellipse((x+(dx-14)*s,y+(dy-14)*s,x+(dx+14)*s,y+(dy+14)*s),fill=RUST)


def laptop(d, x, y, s=1):
    box(d,(x-105*s,y-147*s,x+105*s,y-14*s),'#3b4249',int(12*s),INK,max(2,int(5*s)))
    box(d,(x-94*s,y-134*s,x+94*s,y-25*s),BLUE,int(6*s),None)
    d.polygon([(x-106*s,y-15*s),(x+106*s,y-15*s),(x+134*s,y+14*s),(x-134*s,y+14*s)], fill='#afb9bd', outline=INK,width=max(2,int(5*s)))


@lru_cache(maxsize=240)
def hero_image(pose, n, height, flip):
    frames = sprite_files(pose)
    with Image.open(frames[n % len(frames)]) as frame:
        region = (30, 340, 1030, 1620)
        image = frame.crop(region).resize((round(height*1000/1280),height),Image.Resampling.LANCZOS)
    return ImageOps.mirror(image) if flip else image


@lru_cache(maxsize=None)
def sprite_files(pose):
    paths = sorted((POSES/pose).glob('*.png'))
    if not paths:
        raise FileNotFoundError(POSES/pose)
    return paths


def hero(im, x, floor, h, u, pose='idle', flip=False):
    d = ImageDraw.Draw(im)
    d.ellipse((x-h*.22,floor-17,x+h*.25,floor+11), fill='#c9bcab')
    frame = hero_image(pose, int(u*12), h, flip)
    im.paste(frame,(round(x-frame.width/2), round(floor-h)),frame)


@lru_cache(maxsize=18)
def backdrop(mode):
    im = Image.new('RGB',(W,H),PAPER)
    d = ImageDraw.Draw(im)
    if mode in ('arena','night'):
        sky, field = ('#dbedf0','#d88770') if mode=='arena' else ('#272641','#78677d')
        d.rectangle((0,0,W,575),fill=sky)
        d.ellipse((72,85,226,239),fill='#fff0a5')
        d.polygon([(0,474),(300,255),(670,505),(1050,340),(1580,511),(1920,288),(1920,660),(0,660)],fill='#b3cdba' if mode=='arena' else '#4c4864')
        d.rectangle((0,565,W,H),fill=field)
        for x in (-1100,-580,-80,480,1070,1570,2150):
            line(d,[(960+(x-960)*.24,568),(x,1080)],'#fae5cf',8)
        line(d,[(0,568),(W,568)],'#fae5cf',8)
    elif mode in ('room','evening','empty'):
        wall, floor = ('#e5c49b','#a67557') if mode=='evening' else ('#eae1d1','#d3b796')
        d.rectangle((0,0,W,720),fill=wall)
        d.polygon([(0,0),(580,142),(580,692),(0,836)],fill='#d7c5b2' if mode!='evening' else '#b58e72')
        d.polygon([(580,695),(W,695),(W,H),(0,H),(0,835)],fill=floor)
        for x in (-1270,-420,430,1280,2130,2980,3830):
            line(d,[(960+(x-960)*.33,699),(x,H)],'#b59b7f' if mode!='evening' else '#906448',3)
        for y in (754,833,969): line(d,[(0,y),(W,y)],'#b59b7f' if mode!='evening' else '#906448',3)
        box(d,(1240,146,1708,532),'#8db6cf' if mode!='evening' else '#655d81',8,INK,8)
        d.ellipse((1512,182,1606,276),fill='#ffe496')
        d.polygon([(1253,475),(1380,288),(1583,511),(1688,352),(1698,521),(1253,521)],fill='#abbd9e' if mode!='evening' else '#87789b')
        line(d,[(1468,151),(1468,528)],INK,7)
        line(d,[(1245,337),(1702,337)],INK,7)
        d.polygon([(1250,540),(1696,540),(1919,807),(983,857)],fill='#efcf8f' if mode=='evening' else '#ebd3ac')
        box(d,(143,293,491,820),'#8e644b',8,INK,8)
        box(d,(176,323,457,789),'#b68459',6,'#80563f',5)
        d.ellipse((399,565,421,587),fill=YEL,outline=INK,width=3)
        box(d,(508,470,557,527),WHITE,5,INK,4)
        line(d,[(536,489),(548,492),(555,504),(570,499),(578,507)],'#8e614b',3)
        if mode != 'empty':
            box(d,(1586,601,1900,776),'#9eb19d',34,INK,7)
            box(d,(1604,686,1910,778),'#bdc8ac',23,INK,6)
            d.rectangle((1633,770,1651,810),fill=INK)
            line(d,[(871,156),(871,315)],INK,5)
            d.polygon([(807,315),(930,315),(974,412),(763,412)],fill='#fff1b3',outline=INK,width=5)
        else:
            line(d,[(871,155),(871,324)],INK,5)
            d.ellipse((849,313,893,374),fill='#ffdf82',outline=INK,width=5)
    else:
        # Тонкие неподвижные метки оставляют форму и текст читаемыми.
        for x in range(84,W,84):
            for y in range(72,H,84):
                d.ellipse((x,y,x+2,y+2),fill='#dfd8ca')
    return im


def arch(d,x,y,s=1):
    box(d,(x-302*s,y-130*s,x-255*s,y+346*s),INK,8,None)
    box(d,(x+255*s,y-130*s,x+302*s,y+346*s),INK,8,None)
    box(d,(x-330*s,y-159*s,x+330*s,y-48*s),YEL,12,INK,max(2,int(7*s)))
    txt(d,(x,y-109*s),'ФИНИШ',int(71*s))
    for dx in (-279,279):
        d.ellipse((x+(dx-26)*s,y+319*s,x+(dx+26)*s,y+371*s),fill='#423b3e',outline=INK,width=max(2,int(6*s)))
        d.ellipse((x+(dx-8)*s,y+337*s,x+(dx+8)*s,y+353*s),fill=WHITE)


def table(d,x,y,props=''):
    for dx in (-347,347):
        box(d,(x+dx-15,y-42,x+dx+15,y+162),'#724e43',8,INK,5)
    box(d,(x-438,y-97,x+438,y+8),'#98664b',22,INK,7)
    box(d,(x-440,y-120,x+440,y-14),'#c48c60',22,INK,7)
    if props=='work':
        laptop(d,x-84,y-47,.9)
        for dx, dy in [(139,-75),(193,-68)]:
            box(d,(x+dx-25,y+dy-27,x+dx+25,y+dy+32),WHITE,4,INK,3)
            for k in range(3):
                line(d,[(x+dx-14,y+dy-12+k*10),(x+dx+14,y+dy-12+k*10)],GRAY,2)
        line(d,[(x+254,y-38),(x+317,y-69)],GRAY,8)
        line(d,[(x+301,y-61),(x+329,y-77)],RUST,17)
    if props in ('dinner','dinner_last'):
        pizza(d,x,y-43,.58,props=='dinner_last')
        for dx in (-276,276):
            d.ellipse((x+dx-43,y-108,x+dx+43,y-58),fill=WHITE,outline=INK,width=4)
            box(d,(x+dx+65,y-125,x+dx+92,y-73),BLUE,9,INK,3)


def phone(d, x, y, mode, text, u):
    box(d,(x-298,y-316,x+298,y+309),INK,48,None)
    box(d,(x-275,y-292,x+275,y+281),'#e3eade',32,None)
    box(d,(x-255,y-272,x+255,y-187),WHITE,17,None)
    txt(d,(x,y-231),'ЧАТ С КЕНТОМ',37)
    if mode=='voice':
        box(d,(x-244,y-95,x+237,y+56),WHITE,23,None)
        d.polygon([(x-208,y-59),(x-208,y+12),(x-158,y-24)],fill=INK)
        for k in range(27):
            dy=13+31*abs(math.sin(k*1.69))*abs(math.cos(k*.2))
            line(d,[(x-132+k*13,y-21-dy),(x-132+k*13,y-21+dy)], RUST if k<min(26,int(u*8)) else '#acaca2',5)
    else:
        active = text
        if mode == 'draft':
            active=text[:max(1,int(u*19))]
        if mode == 'erase':
            active=text[:max(0,len(text)-int(u*23))]
        color=YEL if mode in ('chat_send','sms') else WHITE
        cy=y-35+int(55*(1-ease(u/.28)))
        box(d,(x-242,cy-90,x+241,cy+70),color,22,None)
        txt(d,(x,cy-10),wrap(active,430,40),40)
        if mode in ('chat_send','sms'):
            for dx in (174,192):
                line(d,[(x+dx,cy+44),(x+dx+6,cy+51),(x+dx+17,cy+38)],INK,3)
    box(d,(x-246,y+170,x+244,y+240),WHITE,20,None)
    txt(d,(x-215,y+203),'Сообщение',30,GRAY,'lm')
    line(d,[(x+177,y+204),(x+220,y+204)],INK,5)
    line(d,[(x+204,y+190),(x+220,y+204),(x+204,y+218)],INK,5)


def wrap(text, width, size):
    rows, row = [], ''
    for word in text.split():
        item=f'{row} {word}'.strip()
        if row and font(size).getlength(item)>width:
            rows.append(row)
            row=word
        else:
            row=item
    return '\n'.join(rows+[row])


def calendar(d, x, y, mode, text, u):
    box(d,(x-415,y-258,x+415,y+271),WHITE,31,INK,8)
    box(d,(x-392,y-233,x+392,y-133),YEL,17,None)
    txt(d,(x,y-187),'ПЯТНИЦА' if mode in ('friday','day') else 'КАЛЕНДАРЬ',52)
    days=('ПН','ВТ','СР','ЧТ','ПТ','СБ','ВС')
    for k,day in enumerate(days):
        cx=x-336+k*112
        for row in range(2):
            box(d,(cx-49,y-107+row*145,cx+49,y+20+row*145),'#eee9dd' if k!=4 else '#fbe5a1',12,None)
            if row==0: txt(d,(cx,y-66),day,30)
            else: txt(d,(cx,y+98),str(11+k),31,GRAY)
    if mode in ('friday','calendar_squeeze','day'):
        cy=y+100+int(90*(1-ease(u/.35)))
        box(d,(x-276,cy-63,x+276,cy+65),RUST if mode=='calendar_squeeze' else YEL,17,INK,6)
        txt(d,(x,cy),wrap(text,500,41),41,WHITE if mode=='calendar_squeeze' else INK)
    elif mode in ('later','weeks'):
        cy=y+30+math.sin(u*2)*24
        box(d,(x-305,cy-70,x+305,cy+80),INK,17,None)
        txt(d,(x,cy+2),wrap(text,540,49),49,WHITE)

ARENA = {'finish_break','finish','workers','finish_move','trophy','water','ribbon_table'}
ROOM = {'door_empty','door_year','doorbell','door_guest','empty','pizza','echo','bowl','phone','switch',
        'furnished','bubble','hall','socks','wifi','table_now','table_then','chair','counter','boxes',
        'photo','two_plates','dinner','dinner_last','pizza_last','drawer'}
CHATS = {'chat','draft','erase','voice','chat_send','chat_reply','sms'}
DATES = {'calendar','calendar_squeeze','weeks','day','friday','later'}


def track_scene(im, mode, u, duration, cover=False):
    d=ImageDraw.Draw(im)
    moving=mode in ('finish_move','workers')
    step=ease(u/max(.8,duration)) if moving else 0
    x=1110+step*440
    arch(d,x,443,.89)
    if mode=='water':
        box(d,(1320,495,1460,801),BLUE,32,INK,8)
        box(d,(1357,464,1420,525),WHITE,10,INK,6)
        label(d,1390,632,'ВОДА',35)
        hero(im,1060,914,410,u,'reach',True)
        return
    if moving:
        hero(im,x-274,786,305,u,'push')
        hero(im,x+294,775,287,u,'push')
        for k in range(4):
            online=900+k*28+step*430
            line(d,[(online,765+k*12),(online+67,765+k*12)],WHITE,5)
    pose='walkR' if mode=='finish_break' else 'hold'
    cx=interp(730,1130,ease(u/.65)) if mode=='finish_break' else 910 if cover else 1040
    hero(im,cx,880,510,u,pose)
    if mode in ('finish_break','finish'):
        snap=ease(u/.63)
        y=660
        d.polygon([(810,y-15),(1010-snap*132,y-17+snap*60),(1034-snap*132,y+6+snap*26),(810,y+13)],fill=YEL,outline=INK,width=4)
        d.polygon([(1110+snap*103,y+1+snap*65),(1380,y-17),(1380,y+13),(1080+snap*103,y+22+snap*25)],fill=YEL,outline=INK,width=4)
        for k in range(10):
            a=k*.64
            lx=1080+math.cos(a)*(73+140*snap)
            ly=y+math.sin(a)*(43+96*snap)
            line(d,[(lx,ly),(lx+13,ly+11)],YEL if k%2 else WHITE,7)
    else:
        cup(d,cx+30,628+math.sin(u*4)*10,.87 if mode!='trophy' else 1.28)


def room_scene(im, mode, u, duration):
    d=ImageDraw.Draw(im)
    if mode=='switch':
        box(d,(740,328,1486,877),'#d7c5b2',27,INK,6)
        box(d,(980,432,1200,731),WHITE,16,INK,8)
        box(d,(1032,489,1146,647),'#ebe9e4',13,INK,5)
        line(d,[(1128,512),(1193,542),(1220,600),(1272,589),(1314,626)],RUST,12)
        a=100+int(20*math.sin(u*4))
        d.ellipse((1212-a,580-a,1212+a,580+a),outline=YEL,width=13)
        return
    if mode in ('door_empty','door_year','doorbell','door_guest'):
        q=ease(u/.78)
        if mode=='doorbell':
            box(d,(508,458,565,536),YEL,11,INK,4)
            for n in range(3):
                r=55+n*44+(u*187)%44
                d.ellipse((536-r,497-r,536+r,497+r),outline=YEL,width=4)
        else:
            d.rectangle((158,307,478,813),fill='#514b54')
            if mode=='door_guest':
                hero(im,328,810,410,u,'hold')
                pizza(d,330,646,.32)
            d.polygon([(156,305),(470-q*190,320-q*66),(470-q*190,794+q*25),(156,813)],fill='#b68459',outline=INK,width=7)
            d.ellipse((424-q*186,563,446-q*186,585),fill=YEL,outline=INK,width=4)
            hero(im,810+q*145,911,540,u,'walkR' if mode!='door_guest' else 'reach',mode=='door_guest')
        return
    if mode in ('photo','two_plates','pizza','empty','echo','boxes'):
        if mode=='pizza':
            box(d,(865,751,1079,863),'#c99d72',9,INK,6)
            line(d,[(964,753),(964,790)],'#f4d5a4',16)
            hero(im,974,919,503,u,'sit')
            box(d,(865,809,1079,889),'#bf9068',8,INK,6)
            line(d,[(963,810),(963,844)],'#f4d5a4',15)
            pizza(d,1290,816,.6)
        elif mode in ('photo','two_plates'):
            box(d,(747,291,1656,900),WHITE,9,INK,7)
            box(d,(771,313,1631,805),'#d8b58c',4,None)
            line(d,[(774,620),(1631,620)],'#9b6e54',7)
            for dx in (-173,173):
                d.ellipse((1200+dx-103,650,1200+dx+103,756),fill=WHITE,outline='#b38463',width=7)
                d.ellipse((1200+dx-76,666,1200+dx+76,737),outline='#e1d3bd',width=4)
            txt(d,(1200,853),'ДЕНЬ ПЕРЕЕЗДА',31)
        else:
            hero(im,1150,904,550,u,'call' if mode=='echo' else 'idle')
            for j,(x,y) in enumerate(((1387,802),(1508,714))):
                box(d,(x-107,y-74,x+107,y+66),'#c99d72',8,INK,6)
                line(d,[(x,y-75),(x,y-24)],'#f4d5a4',17)
                if j==1: line(d,[(x-70,y+20),(x+70,y+20)],'#977052',5)
            if mode=='echo':
                for j in range(3):
                    rr=49+j*42+math.sin(u*8-j)*18
                    d.arc((1244-rr,478-rr,1244+rr,478+rr),-55,57,fill=YEL,width=7)
        return
    if mode=='bowl':
        d.ellipse((798,625,1524,897),fill='#768a87',outline=INK,width=9)
        d.ellipse((811,610,1511,810),fill='#a1b5ae',outline=INK,width=10)
        key(d,1066,interp(452,706,ease(u/.47)),1.55)
        return
    if mode=='pizza_last':
        pizza(d,1230,623,1.6,True)
        return
    if mode in ('table_now','table_then','dinner','dinner_last','drawer','counter','chair'):
        x,y=1200,746
        if mode in ('dinner','dinner_last'):
            hero(im,905,866,452,u,'sit')
            hero(im,1522,865,445,u+.4,'sit',True)
        elif mode=='chair':
            box(d,(1184,483,1491,804),'#c99862',19,INK,8)
            for cx in (1216,1455): box(d,(cx-15,697,cx+15,900),'#886046',6,INK,5)
            box(d,(1149,714,1529,785),'#d2ac78',10,INK,8)
        elif mode in ('counter','table_now'):
            hero(im,1316,879,546,u,'point' if mode=='table_now' else 'hold',True)
        props={'table_now':'work','table_then':'dinner','dinner':'dinner','dinner_last':'dinner_last'}
        table(d,x,y,props.get(mode,''))
        if mode=='drawer':
            shift=ease(u/.76)*110
            box(d,(985,748+shift,1420,825+shift),'#956449',14,INK,7)
            laptop(d,1200,780+shift,.67)
        return
    hero(im,1229 if mode!='hall' else 1050+u%2*105,889,535,u,
         'walkR' if mode=='hall' else 'call' if mode in ('phone','wifi') else 'shrug')
    if mode=='furnished': table(d,1230,763)
    if mode=='socks':
        line(d,[(805,436),(1700,500)],INK,6)
        for k,c in enumerate((BLUE,YEL,RUST)):
            x=1025+184*k
            d.polygon([(x,457+k*14),(x+87,458+k*14),(x+91,595),(x+139,633),(x+113,687),
                       (x+31,674),(x+1,612)],fill=c,outline=INK,width=7)
    if mode=='wifi':
        for k in range(3):
            r=57+k*49
            d.arc((1457-r,465-r,1457+r,465+r),222,318,fill=WHITE,width=11)
        line(d,[(1414,399),(1511,500)],RUST,13)


def chart(d,x,y,up,u):
    box(d,(x-414,y-255,x+417,y+280),WHITE,24,INK,7)
    line(d,[(x-322,y-164),(x-322,y+178),(x+335,y+178)],INK,7)
    for dy in (-104,-16,72): line(d,[(x-308,y+dy),(x+325,y+dy)],'#ddd9d1',3)
    points=[(x-279+k*73,y+120-245*ease(k/8)) for k in range(9)] if up else [
        (x-279+k*73,y-126+244*ease(k/8)) for k in range(9)]
    through=max(2,min(9,round(u*9)+2))
    line(d,points[:through],RUST if up else GREEN,17)
    ex,ey=points[through-1]
    d.ellipse((ex-14,ey-14,ex+14,ey+14),fill=YEL,outline=INK,width=4)
    txt(d,(x+260,y+223),'ВРЕМЯ',26,GRAY)


def icon(d,x,y,mode,u,text):
    if mode in ('bike','route','map'):
        if mode=='bike':
            for dx in (-159,159):
                d.ellipse((x+dx-96,y-48,x+dx+96,y+144),fill=WHITE,outline=INK,width=12)
            line(d,[(x-160,y+46),(x-72,y-85),(x+25,y+47),(x-160,y+46),(x-49,y+46),
                    (x+94,y-91),(x+160,y+45)],GREEN,15)
            line(d,[(x+94,y-91),(x+68,y-144),(x+144,y-144)],INK,12)
            line(d,[(x-107,y-85),(x-37,y-85)],INK,12)
        else:
            box(d,(x-409,y-253,x+408,y+246),'#e4ebd9',23,INK,7)
            for dx,dy in ((-280,-140),(147,120),(225,-127),(-199,95)):
                box(d,(x+dx-72,y+dy-56,x+dx+72,y+dy+56),'#c2d7bc',14,None)
            pts=[(x-300,y+117),(x-197,y+117),(x-123,y-72),(x+88,y-72),(x+154,y+64),(x+299,y+64)]
            line(d,pts,WHITE,39); line(d,pts,RUST,11)
            for px,py in (pts[0],pts[-1]): d.ellipse((px-24,py-24,px+24,py+24),fill=YEL,outline=INK,width=7)
            px,py=pts[min(5,int(u*2)%6)]
            d.ellipse((px-11,py-11,px+11,py+11),fill=INK)
    elif mode in ('work','lunch','cafe'):
        if mode=='work':
            laptop(d,x,y+160,2.8)
            label(d,x,y-43,'В РАБОТЕ' if 'ДЕДЛАЙН' not in text else 'ПЯТНИЦА СВОБОДНА',40)
        else:
            d.ellipse((x-341,y-214,x+345,y+254),fill='#d8c1a5',outline=INK,width=8)
            d.ellipse((x-268,y-142,x+69,y+174),fill=WHITE,outline=INK,width=8)
            for dx,dy in ((-140,9),(-47,33)):
                box(d,(x+dx-62,y+dy-78,x+dx+68,y+dy+59),'#e1a962',23,'#a27442',7)
            d.ellipse((x+147,y-91,x+264,y+17),fill=WHITE,outline=INK,width=8)
            d.ellipse((x+107,y-118,x+234,y+17),fill='#94654d',outline=WHITE,width=12)
            for j in range(2):
                line(d,[(x+153+j*36+math.sin(u*3)*13,y-133),(x+159+j*38,y-201)],WHITE,8)
    elif mode in ('inventory','pair','formula','tag','science','check','stop'):
        options=text.split(' / ')
        if len(options)==1 and mode=='formula': options=['МЕЧТА СБЫЛАСЬ','ДЛЯ ЧЕГО ОНА МНЕ?','ОДНО ДЕЙСТВИЕ']
        elif len(options)==1 and mode=='pair': options=['РАДОСТЬ ТИШЕ','ОЖИДАНИЯ ВЫШЕ']
        elif len(options)==1 and mode=='inventory': options=['ТО, ЧЕГО Я ХОТЕЛ','ТО, ЧТО У МЕНЯ ЕСТЬ']
        for j,part in enumerate(options):
            yy=y+(j-(len(options)-1)/2)*174
            shift=104*(1-ease((u-j*.1)/.3))
            black=mode in ('stop','science')
            box(d,(x-407+shift,yy-70,x+409+shift,yy+70),INK if black else (YEL if j==len(options)-1 else WHITE),23,INK,7)
            txt(d,(x+shift,yy),wrap(part,755,52),52,WHITE if black else INK)
    elif mode in ('salary','raise','price','receipt'):
        for j in range(3):
            box(d,(x-309+j*17,y-119-j*16,x+313+j*17,y+130-j*16),'#acc2a0',15,INK,7)
        face='РУБ.' if mode in ('salary','price') else '+' if mode=='raise' else 'ЧЕК'
        txt(d,(x+29,y-6),face,122)
        if mode=='price': label(d,x+261,y+127,'ЦЕННИК',35)
    elif mode in ('shipping','tool','swatches'):
        if mode=='swatches':
            for j,c in enumerate((WOOD,'#ac8674','#e3cfb7',GREEN)):
                box(d,(x-345+j*163,y-178+j*18,x-168+j*163,y+147+j*18),c,19,INK,8)
                box(d,(x-328+j*163,y+62+j*18,x-184+j*163,y+123+j*18),WHITE,5,None)
        elif mode=='shipping':
            dx=interp(-134,72,ease(u/.88))
            box(d,(x-364+dx,y-148,x+245+dx,y+102),WOOD,20,INK,8)
            box(d,(x+172+dx,y-83,x+337+dx,y+102),YEL,25,INK,8)
            for a in (-174,215):
                d.ellipse((x+a+dx-57,y+55,x+a+dx+57,y+169),fill=INK)
                d.ellipse((x+a+dx-21,y+92,x+a+dx+21,y+134),fill=WHITE)
            txt(d,(x-70+dx,y-37),'ДОСТАВКА',51)
        else:
            line(d,[(x-286,y+127),(x+200,y-106)],GRAY,32)
            line(d,[(x+114,y-63),(x+330,y-167)],RUST,100)
    else:
        raise ValueError(mode)


def visuals(mode,text,u,duration):
    if mode in ARENA:
        if mode=='ribbon_table' and u>.52:
            im=backdrop('evening').copy()
            room_scene(im,'dinner',u,duration)
            d=ImageDraw.Draw(im)
            q=ease((u-.52)/.45)
            end=interp(931,1566,q)
            line(d,[(793,700),(interp(850,1356,q),interp(700,690,q)),(end,712)],YEL,19)
        else:
            im=backdrop('arena').copy()
            track_scene(im,'finish' if mode=='ribbon_table' else mode,u,duration)
    elif mode=='split':
        first=backdrop('empty').copy()
        room_scene(first,'pizza',u,duration)
        other=backdrop('evening' if 'ПЯТНИЦА' in text else 'room').copy()
        room_scene(other,'dinner' if 'ПЯТНИЦА' in text else 'table_now',u,duration)
        seam=int(960+290*(1-ease(u/.4)))
        first.paste(other.crop((seam,0,W,H)),(seam,0))
        line(ImageDraw.Draw(first),[(seam,0),(seam,H)],YEL,15)
        im=first
    elif mode in ROOM:
        im=backdrop('empty' if mode in ('door_empty','empty','pizza','echo','photo','two_plates','boxes')
                    else 'evening' if mode in ('doorbell','door_guest','dinner','dinner_last','pizza_last','drawer')
                    else 'room').copy()
        room_scene(im,mode,u,duration)
    else:
        im=backdrop('paper').copy()
        d=ImageDraw.Draw(im)
        if mode in CHATS: phone(d,1314,603,mode,text,u)
        elif mode in DATES: calendar(d,1305,605,mode,text,u)
        elif mode in ('chart','chart_up'): chart(d,1290,594,mode=='chart_up',u)
        elif mode=='key':
            key(d,1170+96*ease(u/.44),547+40*math.sin(u*5),2.65)
        elif mode=='end':
            im.paste(INK,(0,0,W,H))
            txt(ImageDraw.Draw(im),(962,524),'ВСЁ. НЕ ТУПИ.',165,YEL)
        else: icon(d,1270,604,mode,u,text)
    return im
