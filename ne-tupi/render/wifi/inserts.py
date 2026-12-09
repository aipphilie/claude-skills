"""Illustrated cutaways. All the drawings are local to the reel."""
import math
from PIL import Image, ImageDraw

NAVY="#142638"
AQUA="#55e1d3"
MANGO="#ffce39"
RED="#ff745e"
MILK="#fff3d4"
VIOLET="#9e8bea"

def cutaway(im, i, u, fraction, label):
    d=ImageDraw.Draw(im)
    if i==1 or (i==14 and fraction<.59):
        # Espresso machine: polished brass group head, gauge, steam and crema.
        d.rectangle((0,555,1080,1325),fill="#268986")
        for x in range(-100,1200,94):
            d.line((x,555,x-210,1325),fill="#349e94",width=23)
        d.rounded_rectangle((154,590,944,888),44,fill=NAVY,outline=MILK,width=8)
        d.rounded_rectangle((205,636,898,825),31,fill=VIOLET,outline=NAVY,width=8)
        for j in range(7):
            x=238+j*32
            d.line((x,677,x,748),fill=NAVY,width=12)
        d.ellipse((697,643,843,789),fill=MILK,outline=NAVY,width=8)
        for j in range(7):
            a=math.radians(155+37*j)
            d.line((770+49*math.cos(a),716+49*math.sin(a),770+59*math.cos(a),716+59*math.sin(a)),fill=NAVY,width=4)
        a=-1.24+.19*math.sin(u*8)
        d.line((770,716,770+49*math.cos(a),716+49*math.sin(a)),fill=RED,width=9)
        d.rounded_rectangle((411,833,686,914),19,fill=MANGO,outline=NAVY,width=8)
        d.line((649,883,836,923),fill=NAVY,width=24)
        for x in (499,579):
            d.line((x,917,x+3*math.sin(u*23),1064),fill="#643825",width=9)
        d.ellipse((317,1194,775,1260),fill=NAVY)
        d.ellipse((628,1041,765,1174),outline=MILK,width=32)
        d.rounded_rectangle((354,1033,677,1211),70,fill=MILK,outline=NAVY,width=9)
        d.ellipse((355,1018,677,1079),fill=MANGO,outline=NAVY,width=7)
        d.ellipse((378,1030,651,1064),fill="#aa612e")
        for j in range(4):
            x=423+j*51
            h=(u*74+j*22)%100
            d.arc((x,1017-h,x+34,1052-h),95,275,fill=MILK,width=4)
    elif (i==3 and fraction>.49) or i==4:
        d.rectangle((0,555,1080,1325),fill=NAVY)
        for j,(bg,name) in enumerate(((AQUA,"КАФЕ"),(RED,"КОПИЯ"))):
            x=90+470*j
            d.rounded_rectangle((x,686,x+438,1194),32,fill=bg,outline=MILK,width=5)
            label(d,(x+219,758),name,66,NAVY,380)
            for k in range(3):
                r=46+39*k+int(9*math.sin(u*5+j))
                d.arc((x+220-r,1010-r,x+220+r,1010+r),218,322,fill=NAVY,width=12)
            d.ellipse((x+208,990,x+230,1012),fill=NAVY)
            label(d,(x+218,1116),"COFFEE_GUEST",52,NAVY,382)
    elif (i in (7,12) and fraction>.36) or (i==6 and fraction>.64):
        d.rectangle((0,555,1080,1325),fill="#683b69")
        for k in range(12):
            x=(k*126+int(u*53))%1400-110
            d.line((x,556,x-235,1324),fill="#76436e",width=18)
        sh=int(12*math.sin(u*4))
        d.rounded_rectangle((184,698+sh,914,1147+sh),34,fill=NAVY)
        d.rounded_rectangle((163,676+sh,891,1121+sh),34,fill=MILK,outline=NAVY,width=9)
        d.rounded_rectangle((195,714+sh,858,801+sh),21,fill=RED)
        label(d,(528,757+sh),"ПОДДЕЛЬНАЯ СТРАНИЦА",51,NAVY,621)
        for k in range(6):
            x=293+k*91
            d.ellipse((x-15,907+sh,x+15,937+sh),fill=NAVY if k<=int(2+u*5) else VIOLET)
        label(d,(530,1042+sh),"ЗАКРОЙ СТРАНИЦУ" if i==12 else "ПАРОЛЬ ПОД УГРОЗОЙ",50,NAVY,606)
    elif i==10 and fraction>.53:
        d.rectangle((0,555,1080,1325),fill=AQUA)
        d.polygon([(335,686),(619,686),(744,813),(744,1193),(335,1193)],fill=MANGO,outline=NAVY,width=10)
        d.rounded_rectangle((418,824,657,1036),30,fill="#e1a34b",outline=NAVY,width=7)
        for dy in (880,975):d.line((421,dy,652,dy),fill=NAVY,width=6)
        d.rounded_rectangle((489,858,588,1003),22,fill=MANGO,outline=NAVY,width=6)
        label(d,(541,1110),"МОБИЛЬНАЯ СЕТЬ",42,NAVY,354)
        for k in range(4):
            h=29+k*24
            d.rounded_rectangle((768+k*36,887-h,792+k*36,887),6,fill=NAVY if k<1+int(u*4)%5 else MILK)
    elif i==11:
        d.rectangle((0,555,1080,1325),fill=NAVY)
        # Perspective rings advance through the illustrated encrypted tunnel.
        for j in range(14):
            depth=((j/14+u*.19)%1)**1.85
            rx=40+depth*540;ry=21+depth*370
            d.ellipse((540-rx,935-ry,540+rx,935+ry),outline=AQUA if j%3 else VIOLET,width=2+int(depth*6))
        d.arc((449,808,631,998),180,360,fill=MILK,width=23)
        d.rounded_rectangle((421,893,659,1054),24,fill=MANGO,outline=NAVY,width=7)
        d.ellipse((526,937,554,965),fill=NAVY)
        d.line((540,955,540,990),fill=NAVY,width=10)
    else:
        return False
    return True
