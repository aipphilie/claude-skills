"""Реквизит и крупные планы второго монтажа."""
from PIL import Image, ImageDraw

INK, CREAM, WHITE = "#19191c", "#e7dcc8", "#fffdf8"
GOLD, GREEN, RED, BLUE = "#ffd60a", "#a9c49b", "#d35543", "#b3d8e1"
X = 540


def box(d, coords, fill, r=16, stroke=INK, width=5, shadow=True):
    x0,y0,x1,y1=coords
    if shadow:
        d.rounded_rectangle((x0+7,y0+12,x1+7,y1+12),r,fill="#cbbda7")
    d.rounded_rectangle(coords,r,fill=fill,outline=stroke,width=width)


def lines(d, points, color=INK, width=6):
    d.line(points,fill=color,width=width,joint="curve")


def ease(t):
    return 1-(1-min(1,max(0,t)))**3


def check(d,x,y,s=1,color=INK):
    lines(d,[(x-24*s,y),(x-7*s,y+18*s),(x+31*s,y-25*s)],color,max(3,round(10*s)))


def chip(d,x,y):
    box(d,(x-41,y-33,x+41,y+33),"#f3c96e",10,width=3,shadow=False)
    for dx in (-15,15):
        lines(d,[(x+dx,y-32),(x+dx,y+32)],INK,2)
    for dy in (-9,9):
        lines(d,[(x-40,y+dy),(x+40,y+dy)],INK,2)


def card(im,x,y,angle=0,lock=False):
    layer=Image.new("RGBA",(608,396))
    d=ImageDraw.Draw(layer)
    box(d,(20,20,583,368),RED,37,width=8)
    d.polygon([(34,281),(480,31),(569,31),(569,85),(151,353),(34,353)],fill="#df7663")
    chip(d,124,159)
    lines(d,[(80,284),(284,284)],WHITE,13)
    for r in (16,32,49):
        d.arc((470-r,161-r,470+r,161+r),-60,62,fill=WHITE,width=5)
    if lock:
        d.arc((247,116,361,240),181,360,fill=INK,width=15)
        box(d,(238,182,373,292),GOLD,17,width=6)
        d.ellipse((296,218,317,239),fill=INK)
        lines(d,[(306,234),(306,255)],INK,8)
    layer=layer.rotate(angle,Image.Resampling.BICUBIC,expand=True) if angle else layer
    im.paste(layer,(round(x-layer.width/2),round(y-layer.height/2)),layer)


def note(d,x,y,label,text,w=420,h=163,color=GREEN):
    box(d,(x-w/2,y-h/2,x+w/2,y+h/2),color,16)
    box(d,(x-w/2+14,y-h/2+13,x+w/2-14,y+h/2-13),None,11,INK,2,False)
    for dx in (-w*.35,w*.35):
        d.ellipse((x+dx-10,y-10,x+dx+10,y+10),fill=INK)
    text(d,label,x,y,64,max_width=w*.64)


def envelope(d,x,y,color,label,text,open_amount=0,scale=1):
    w,h=345*scale,228*scale
    x0,x1,y0,y1=x-w/2,x+w/2,y-h/2,y+h/2
    box(d,(x0,y0,x1,y1),color,20,width=6)
    if open_amount:
        d.polygon([(x0+1,y0+7),(x,y0-92*scale*open_amount),(x1-1,y0+7)],fill=CREAM,outline=INK,width=5)
        note(d,x,y0+50-81*open_amount,label,text,137*scale,67*scale)
    d.polygon([(x0+4,y0+32),(x,y+32*scale),(x1-4,y0+32),(x1-4,y1-8),(x0+4,y1-8)],fill=color)
    lines(d,[(x0+4,y0+32),(x,y+32*scale),(x1-4,y0+32)],INK,max(3,int(4*scale)))
    box(d,(x-w*.36,y+36*scale,x+w*.36,y+92*scale),WHITE,8,width=3,shadow=False)
    text(d,label,x,y+64*scale,int(42*scale),max_width=w*.66)


def receipt(d,x,y,rows,text,progress=1):
    left,right=x-292,x+292
    top=y-253
    bottom=y+max(145,285*progress)
    box(d,(left,top,right,bottom),WHITE,5,width=6)
    d.polygon([(left+5,bottom-10)]+[(left+5+j*28,bottom+(-1)**j*12) for j in range(21)]
              +[(right-5,bottom-10)],fill=WHITE)
    lines(d,[(left+34,top+67),(right-34,top+67)],CREAM,4)
    for i,(label,value,color) in enumerate(rows):
        yy=top+129+i*115
        if yy>bottom-25:
            break
        if i==len(rows)-1:
            box(d,(left+25,yy-43,right-25,yy+43),color,10,None,shadow=False)
        text(d,label,left+177,yy,43,max_width=248)
        text(d,value,right-124,yy,58,max_width=209)
    for j in range(30):
        bx=x-160+j*11
        if j%5!=1:
            d.rectangle((bx,bottom-45,bx+2+j%3,bottom-20),fill=INK)


def phone(d,x,y,text,mode,u=.6):
    box(d,(x-241,y-343,x+241,y+343),INK,57,width=7)
    box(d,(x-219,y-313,x+219,y+305),"#eaf0e8",37,None,shadow=False)
    box(d,(x-54,y-319,x+55,y-288),INK,11,None,shadow=False)
    box(d,(x-201,y-250,x+201,y-158),WHITE,15,None,shadow=False)
    text(d,"БАНК",x,y-205,53)
    if mode=="call":
        d.ellipse((x-84,y-99,x+84,y+69),fill=BLUE,outline=INK,width=5)
        d.arc((x-52,y-67,x+47,y+35),28,153,fill=INK,width=14)
        text(d,"СВЯЗЬ С БАНКОМ",x,y+111,39,max_width=367)
        for k in range(3):
            r=27+((u*125+k*28)%81)
            d.arc((x-r,y+191-r,x+r,y+191+r),-170,-10,fill=GREEN,width=5)
    else:
        text(d,"ДОСРОЧНО" if mode=="transfer" else "ПЛАТЁЖ ВНЕСЁН",x,y-86,50,max_width=372)
        text(d,"5 000" if mode=="transfer" else "ПОДТВЕРЖДЕНО",x,y+15,72,max_width=355)
        button=GOLD if u<.27 else GREEN
        box(d,(x-186,y+135,x+186,y+233),button,23,shadow=False)
        check(d,x,y+185,1.15)


def scale(d,x,y,text,u,negative=False):
    d.ellipse((x-311,y+195,x+311,y+255),fill="#d7c9b1")
    box(d,(x-232,y+180,x+232,y+236),INK,18,shadow=False)
    box(d,(x-28,y-147,x+28,y+190),INK,15,shadow=False)
    tilt=67*ease(u/.47)*(1 if negative else -1)
    left,right=y-121-tilt,y-121+tilt
    lines(d,[(x-290,left),(x+290,right)],INK,14)
    d.ellipse((x-30,y-151,x+30,y-91),fill=GOLD,outline=INK,width=7)
    for dx,cy,label,color in ((-264,left,"29 000",BLUE),(264,right,"36 000" if negative else "21 000",RED if negative else GREEN)):
        lines(d,[(x+dx-128,cy+112),(x+dx,cy),(x+dx+128,cy+112)],INK,6)
        box(d,(x+dx-146,cy+112,x+dx+146,cy+183),color,14)
        text(d,label,x+dx,cy+148,57)


def groceries(d,x,y,s=1):
    for dx,dy,w,h,col in ((-95,-20,112,208,BLUE),(41,10,110,147,RED),(123,70,111,90,GOLD)):
        xx,yy=x+dx*s,y+dy*s
        box(d,(xx-w*s/2,yy-h*s,xx+w*s/2,yy),col,max(7,int(13*s)),width=5)
        lines(d,[(xx-w*.31*s,yy-h*.27*s),(xx+w*.31*s,yy-h*.27*s)],WHITE,max(5,int(10*s)))
    box(d,(x-193*s,y-11*s,x+187*s,y+115*s),CREAM,17,width=6)
    for i in range(-2,3):
        lines(d,[(x+i*61*s,y+16*s),(x+i*56*s,y+85*s)],INK,4)


def render(im,mode,u,text):
    """Рисует кадр с реквизитом. Общая ось композиции проходит через X."""
    d=ImageDraw.Draw(im)
    y=910
    h=ease(u/.39)
    if mode in ("hook","card_lock","loop"):
        card(im,X,y,-10+10*h,mode=="card_lock")
        if mode=="loop":
            for shift in (-1,1):
                r=345
                d.arc((X-r,y-290,X+r,y+290),25 if shift<0 else 205,154 if shift<0 else 334,fill=GOLD,width=18)
    elif mode=="bank":
        for i in range(3):
            note(d,X+(i-1)*180,y+156-ease((u-i*.08)/.51)*205,"",text,w=200,h=101)
        d.polygon([(X-369,y-98),(X,y-318),(X+369,y-98)],fill=GOLD,outline=INK,width=8)
        box(d,(X-316,y-104,X+316,y+132),WHITE,16,width=8)
        for j in (-1,0,1):
            box(d,(X+j*177-36,y-84,X+j*177+36,y+103),BLUE,5,width=5,shadow=False)
        box(d,(X-349,y+103,X+349,y+171),INK,15,shadow=False)
        box(d,(X-58,y+120,X+58,y+140),"#6d6863",7,None,shadow=False)
    elif mode in ("sheet","rate","rank","mark","next","cleared"):
        numbers=("32%","19%","0%")
        colors=(RED,BLUE,GREEN)
        labels=("КРЕДИТКА","КРЕДИТ","РАССРОЧКА")
        for i in range(3):
            yy=y+(i-1)*174+(1-ease((u-i*.075)/.33))*102
            active=(mode=="rank" and i==0) or (mode=="next" and i==1)
            bg=GOLD if active else colors[i]
            box(d,(X-368,yy-66,X+368,yy+68),bg,19,width=7)
            text(d,labels[i],X-128,yy,53,max_width=371)
            if mode=="cleared" or mode in ("mark","next") and i==0:
                check(d,X+239,yy,.84)
                if i==0 and mode!="cleared":
                    lines(d,[(X-300,yy+17),(X+32,yy-18)],INK,7)
            elif mode=="sheet":
                for j in range(3):
                    lines(d,[(X+108+j*45,yy+20),(X+140+j*45,yy+20)],INK,5)
            else:
                text(d,numbers[i],X+229,yy,78,max_width=130)
    elif mode=="expenses":
        for j,(label,col) in enumerate((("ЖИЛЬЁ",BLUE),("ЕДА",GOLD),("ДОРОГА",GREEN))):
            x=X+259*(j-1)
            yy=y+92*(1-ease((u-j*.1)/.32))
            box(d,(x-114,yy-225,x+114,yy+152),col,18,width=6)
            if j==0:
                d.polygon([(x-85,yy-61),(x,yy-155),(x+85,yy-61)],fill=INK)
                box(d,(x-59,yy-65,x+59,yy+35),WHITE,4,shadow=False)
                box(d,(x-15,yy-8,x+15,yy+35),INK,4,shadow=False)
            elif j==1:
                groceries(d,x,yy-22,.50)
            else:
                box(d,(x-83,yy-110,x+83,yy+13),INK,14,shadow=False)
                box(d,(x-64,yy-94,x+64,yy-48),WHITE,7,None,shadow=False)
                for dx in (-48,48):
                    d.ellipse((x+dx-15,yy-1,x+dx+15,yy+30),fill=INK)
            text(d,label,x,yy+95,50,max_width=201)
    elif mode in ("balance","deficit","surplus"):
        scale(d,X,y-72,text,u,mode!="surplus")
        if mode!="balance":
            box(d,(X-309,y+243,X+309,y+387),RED if mode=="deficit" else GREEN,23,width=8)
            text(d,"−7 000" if mode=="deficit" else "+8 000",X,y+314,111)
    elif mode in ("salary","compare","receipt","result","subtract"):
        rows={
            "salary":(("ЗАРПЛАТА","80 000",GREEN),),
            "compare":(("ДОХОД","80 000",BLUE),("РАСХОДЫ","−51 000",BLUE),("ОСТАТОК","29 000",GOLD)),
            "receipt":(("ПЛАТЁЖ","В МЕСЯЦ",BLUE),("СРОК","",BLUE),("ВСЕГО","К ОПЛАТЕ",GOLD)),
            "result":(("ДОХОД","",BLUE),("− РАСХОДЫ","",BLUE),("− ПЛАТЕЖИ","",GOLD)),
            "subtract":(("ДОХОД","80 000",BLUE),("РАСХОДЫ","−51 000",BLUE),("ПЛАТЕЖИ","−21 000",GOLD)),
        }
        receipt(d,X,y,rows[mode],text, h if mode=="receipt" else 1)
        if mode=="salary":
            for k in range(3):
                note(d,X-111+k*111,y+175+k*34-31*h,"",text,w=302,h=118)
    elif mode in ("call","transfer","paid"):
        phone(d,X,y,text,mode,u)
    elif mode=="date":
        box(d,(X-293,y-231,X+293,y+293),WHITE,24,width=8)
        box(d,(X-275,y-213,X+275,y-112),RED,14,None,shadow=False)
        text(d,"ДАТА ПЛАТЕЖА",X,y-165,51)
        for dx in (-159,159):
            d.ellipse((X+dx-18,y-253,X+dx+18,y-210),fill=INK)
        text(d,"16",X,y+23,218)
        d.arc((X-121,y-96,X+121,y+143),0,round(356*h),fill=RED,width=14)
        lines(d,[(X-202,y+192),(X+202,y+192)],CREAM,7)
    elif mode in ("calendar","shift"):
        box(d,(X-356,y-256,X+356,y+256),WHITE,28,width=7)
        box(d,(X-337,y-235,X+337,y-131),GOLD,18,None,shadow=False)
        text(d,"ГРАФИК",X,y-185,61)
        for i in range(6):
            xx=X-232+(i%3)*232
            yy=y-49+(i//3)*170
            box(d,(xx-99,yy-60,xx+99,yy+60),BLUE,12,None,shadow=False)
            text(d,str(12+i),xx,yy,63)
        dx=232*h if mode=="shift" else 0
        box(d,(X-99+dx,y+61,X+99+dx,y+181),RED,12,width=6)
        text(d,"СРОК",X+dx,y+120,46)
    elif mode=="weeks":
        box(d,(X-391,y-248,X+391,y+230),WHITE,22,width=7)
        groceries(d,X,y-55,.82)
        for j in range(4):
            xx=X+(j-1.5)*170
            box(d,(xx-70,y+111,xx+70,y+198),GOLD if j<=int(u*5) else BLUE,9,shadow=False)
            text(d,str(j+1),xx,y+149,51)
    elif mode=="cash":
        envelope(d,X,y+158,BLUE,"ПРОДУКТЫ",text,h*.55,1.58)
        for j in range(3):
            note(d,X+(j-1)*63,y-233+212*ease((u-j*.1)/.54)+j*24,"",text,w=290,h=114)
    elif mode in ("split","reserve","arrow","envelopes"):
        if mode in ("split","reserve","arrow"):
            if mode=="split":
                note(d,X,y-199-31*h,"8 000",text)
                for side in (-1,1):
                    lines(d,[(X,y-110),(X,y-20),(X+side*209,y-20),(X+side*209,y+37)],INK,8)
                for side,label,col in ((-1,"3 000",BLUE),(1,"5 000",GOLD)):
                    envelope(d,X+side*209,y+168,col,label,text,h)
            else:
                label,color=("3 000",BLUE) if mode=="reserve" else ("5 000",GOLD)
                envelope(d,X,y+170,color,label,text,h,1.65)
                note(d,X,y-190+163*ease((u-.08)/.74),label,text,w=360)
        else:
            for j in range(4):
                xx=X+(-192 if j%2==0 else 192)
                yy=y+(-143 if j<2 else 158)
                q=ease((u-j*.1)/.29)
                envelope(d,xx,yy+64*(1-q),GOLD if j==0 else BLUE,f"{j+1} НЕД.",text,q*.65,.97)
    elif mode=="pen" or mode=="number":
        box(d,(X-339,y-250,X+339,y+257),WHITE,33,width=7)
        text(d,"ОСТАТОК",X,y-121,81)
        lines(d,[(X-212,y+128),(X+212,y+128)],INK,8)
        if mode=="number":
            text(d,"?",X,y+25,150)
        else:
            px=X-214+377*h
            lines(d,[(px,y+111),(px+156,y-65)],INK,24)
            lines(d,[(px+75,y+30),(px+154,y-65)],GOLD,31)
    else:
        return False
    return True
