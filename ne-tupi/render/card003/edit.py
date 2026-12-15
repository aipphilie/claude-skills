"""One shared picture edit after 00:07, four independent openings."""
import argparse
import bisect,json,math,os,subprocess as sp,wave
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[2]
W=Path(os.environ['CARD_WORK'])
O=Path(os.environ['CARD_OUT'])
poses=Path(os.environ['CARD_POSES'])
checkout=Path(os.environ['CARD_CHECKOUT'])
B=[0,3,7,10,14,20,28,35,42,47,54,60]
words=[json.loads((W/f'{i}.json').read_text()) for i in range(14)]
lime,red,gold,white,black='#e7efdf','#ff8a7a','#ffd60a','#ffffff','#19191c'
@lru_cache(maxsize=180)
def font(n):
    return ImageFont.truetype(str(R/'render/avtokredit/kod/fonts/Oswald-Bold.ttf'),n)
@lru_cache(maxsize=180)
def symbol_font(n):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def text(d,s,x,y,n=70,c=white,w=845):
    face=symbol_font if any(ch in s for ch in '≈≠→▼₽') else font
    while face(n).getlength(s)>w:n-=1
    d.text((x,y),s,font=face(n),anchor='mm',fill=c)
def strip(d,s,y,bg=lime,n=75):
    d.rounded_rectangle((94,y-61,986,y+65),20,fill=bg)
    text(d,s,540,y,n,black,823)
@lru_cache(maxsize=1)
def base():
    im=Image.new('RGB',(1080,1920),white)
    d=ImageDraw.Draw(im)
    for y in range(500,1290,48):
        for x in range(132,972,48):
            d.ellipse((x,y,x+2,y+2),fill='#e8e5de')
    return im

@lru_cache(maxsize=80)
def actor(p,n,h):
    files=sorted((poses/p).glob('*.png'))
    with Image.open(files[n%len(files)]) as a:
        return a.crop((29,337,1030,1621)).resize((int(h*1001/1284),h),Image.Resampling.LANCZOS)
def hero(im,p,x,b,h,u,lying=False):
    a=actor(p,int(u*11)%16,h)
    if lying:a=a.rotate(85,expand=True,resample=Image.Resampling.BICUBIC)
    im.paste(a,(round(x-a.width/2),round(b-a.height)),a)
@lru_cache(maxsize=16)
def cardpic(size):
    a=Image.new('RGBA',(700,400));d=ImageDraw.Draw(a)
    d.rounded_rectangle((5,5,694,394),42,fill=black,outline=white,width=7)
    for k in range(5):d.arc((289+k*29,-260+k*20,1110+k*20,457+k*19),80,224,fill=lime,width=9)
    d.rounded_rectangle((55,91,146,157),11,fill=gold)
    for x in (83,116):d.line((x,93,x,155),fill=black,width=3)
    d.line((58,124,145,124),fill=black,width=3)
    text(d,'КРЕДИТНАЯ КАРТА',233,287,54,white,370)
    return a.resize((size,round(size*4/7)),Image.Resampling.LANCZOS)
def card(im,x,y,size):
    a=cardpic(size);im.paste(a,(int(x-a.width/2),int(y-a.height/2)),a)
@lru_cache(maxsize=30)
def shop(n):
    with Image.open(checkout/f'kassa-{n:03}.jpg') as a:
        scene = a.crop((110,0,1180,720)).resize((920,620),Image.Resampling.LANCZOS)
    # Match the cream studio backdrop of the reused checkout to the white set.
    rgb = np.asarray(scene, dtype=np.float32)
    distance = np.max(np.abs(rgb - (248,229,191)), axis=2)
    white_mix = np.clip((22-distance)/15, 0, 1)[...,None]
    return Image.fromarray(np.rint(rgb+(255-rgb)*white_mix).astype(np.uint8))
def elapsed(i,word):
    return next(v[1] for v in words[i] if v[0].lower().strip('.,?!')==word)
def frame(t,variant=0,cover=False):
    i=bisect.bisect_right(B,t)-1
    j=variant if variant and t<7 else i
    u=t-(0 if j>10 else B[i])
    ww=words[j]; wi=max(0,bisect.bisect_right([v[1] for v in ww],u)-1)
    im=base().copy();d=ImageDraw.Draw(im)
    header=['РЕКЛАМНАЯ ПАУЗА','РЕКЛАМНАЯ ПАУЗА','СТОП. ЭТО БИЗНЕС','01   /   ПОКУПКА','01   /   ПОКУПКА','02   /   ТАРИФ','03   /   ПРОЦЕНТЫ','03   /   ПРОЦЕНТЫ','ВЫПИСКА','ТРИ ПРАВИЛА','БЕСПЛАТНО?!'][i]
    text(d,'НЕ ТУПИ   /   ДЕНЬГИ',540,255,38,black)
    strip(d,header,349,red if 6<=i<=8 else gold,73)
    if i<2 or i==10:
        for k in range(44):
            x=70+(k*277+int(24*math.sin(t*2+k)))%920;y=455+(k*47+int(t*115))%840
            d.line((x,y,x+8+(k%4)*2,y+8),fill=[black,'#44a384',gold,red][k%4],width=5)
        hero(im,'hold',540,1190,655,t)
        size=540
        if t<.52:size=round((1110-570*t/.52)/18)*18
        if t>=59.3:size=round((540+570*(t-59.3)/.7)/18)*18
        card(im,540,893,size)
        if i==10 and u<4.2:
            text(d,'БЕСПЛАТНОЕ ОБСЛУЖИВАНИЕ',540,1134,53,black)
            msg='≠ БЕСПЛАТНЫЕ ДЕНЬГИ'
        elif i==10:msg='ЗАЧЕМ БАНК ДАЁТ КАРТУ?'
        elif j==11:msg='КТО ПЛАТИТ ЗА «БЕСПЛАТНО»?'
        elif j==13:msg='БЕСПЛАТНО?!'
        elif i==0:msg='ЛИМИТ 100 000 ₽'
        else:msg=('0 ₽ ЗА ОБСЛУЖИВАНИЕ' if wi<2 else '0% В ЛЬГОТНЫЙ ПЕРИОД' if wi<7 else 'КЕШБЭК') if j!=12 else ('100 000 ₽ ЛИМИТ' if u<2 else '0 ₽ ЗА ОБСЛУЖИВАНИЕ' if u<4 else 'КЕШБЭК')
    elif i==2:
        hero(im,'shock',540,1152,545,0 if wi<2 else u)
        msg='НА ЧЁМ ОН ЗАРАБАТЫВАЕТ?'
    elif i==3:
        im.paste(shop(1+int(u*24)%100),(80,510))
        msg='КОМИССИЯ С ПОКУПКИ'
        if wi>=5:card(im,600,1000,370)
    elif i==4:
        for k,name in enumerate(('МАГАЗИН','БАНК-ЭКВАЙЕР','БАНК ТВОЕЙ КАРТЫ')):
            y=571+k*233
            if k==2 and wi<3:continue
            d.rounded_rectangle((184,y-67,896,y+64),20,fill=black)
            text(d,name,540,y,61,white)
            if k<2 and (k==0 or wi>=3):
                text(d,'▼',540,y+113,51,black)
        msg='ЧАСТЬ КОМИССИИ → БАНКУ КАРТЫ'
    elif i==5:
        items=['СНЯТИЕ НАЛИЧНЫХ','ПЕРЕВОДЫ','СТРАХОВКИ','УВЕДОМЛЕНИЯ']
        active=0 if wi<3 else 1 if wi==3 else 2 if wi==4 else 3
        for k,item in enumerate(items):
            y=585+k*156
            d.rounded_rectangle((161,y-55,919,y+55),24,fill=black if k==active else white)
            text(d,item,540,y,58,gold if k==active else black)
        msg='ПО ТАРИФУ И УСЛОВИЯМ УСЛУГ'
    elif i==6:
        d.rounded_rectangle((239,550,841,1111),35,fill=white,outline=black,width=8)
        d.rectangle((242,599,838,710),fill=black)
        text(d,'ЛЬГОТНЫЙ ПЕРИОД',540,650,55,white,550)
        text(d,'50 000 ₽',540,842,121,black,550)
        text(d,'ДОЛГ',540,1009,75,black)
        if wi>=10:d.line((306,1072,778,741),fill=red,width=18)
        msg='ВОЗМОЖНЫ ПРОЦЕНТЫ' if wi>=12 else 'ДОЛГ 50 000 ₽'
    elif i==7 or (i==8 and wi<4):
        hero(im,'idle',525,1123,404,u,True)
        d.rounded_rectangle((212,1108,874,1168),15,fill=black)
        day=min(2,int(u/2.35)) if i==7 else 2
        text(d,'ПРИМЕР  •  50 000 ₽  •  40% ГОДОВЫХ',540,569,50,black)
        text(d,'≈55 ₽/ДЕНЬ',540,728,107,black)
        text(d,'ДЕНЬ '+str(day+1)+'   /   ≈'+str((55,110,164)[day])+' ₽',540,863,59,black)
        msg='ЕСЛИ ДОЛГ НЕ МЕНЯЕТСЯ'
    elif i==8:
        text(d,'МИНИМАЛЬНЫЙ',540,646,89,black)
        text(d,'ПЛАТЁЖ',540,776,103,black)
        text(d,'≠',540,929,113,black)
        msg='ПЛАТЁЖ ДЛЯ ЛЬГОТЫ'
    else:
        for k,item in enumerate(('ПРОВЕРЬ КОМИССИИ','ПОГАСИ В СРОК','ТРАТЬ ПО СИЛАМ')):
            if wi<(0,4,10)[k]:continue
            y=647+k*174
            d.rounded_rectangle((154,y-65,926,y+65),22,fill=black)
            text(d,item,540,y,64,gold)
        msg='ПРОВЕРЬ УСЛОВИЯ СВОЕЙ КАРТЫ'
    # Cut to the prop as it is named. Leave the conditions and math fixed.
    if not cover and i in (0,1,2,3,6,10) and t<59.25:
        close=(i==0 and 1.15<u<2.2 or i==1 and 1.0<u<2.6 or
               i==2 and wi>=2 or i==3 and 1.05<u<2.05 or
               i==6 and 2.6<u<4.2 or i==10 and 1.5<u<2.65)
        if close:
            im.paste(im.crop((154,540,926,1120)).resize((920,692),Image.Resampling.BILINEAR),(80,451))
    if not cover:
        strip(d,msg,1235,gold,65)
    if cover:
        strip(d,'КТО ПЛАТИТ ЗА «БЕСПЛАТНО»?',622,gold,70)
    elif u<ww[-1][2]+.12 and t<59.86:
        group=wi//3*3
        values=[w[0].upper() for w in ww[group:group+3]]
        n=38
        while sum(font(n).getlength(w)+12.5 for w in values)>428:n-=1
        widths=[font(n).getlength(w) for w in values]
        x=(1080-sum(widths)-12.5*(len(values)-1))/2
        for k,(w,width) in enumerate(zip(values,widths)):
            active=k+group==wi
            if active:d.rounded_rectangle((x-4,1399-n*.52,x+width+4,1399+n*.68),7,fill=gold)
            d.text((x+width/2,1400),w,font=font(n),anchor='mm',fill=black,stroke_width=0 if active else 2,stroke_fill=white)
            x+=width+12.5
    return im
def encode(name,start,end,variant=0):
    p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(W/f'{name}.mp4')],stdin=sp.PIPE)
    for k in range(start*30,end*30):p.stdin.write(frame(k/30,variant).tobytes())
    p.stdin.close()
    if p.wait():raise RuntimeError('video encode')
def audio(name,v):
    rate=48000
    mix=np.zeros(60*rate)
    for i in ([v] if v else [0,1])+list(range(2,11)):
        with wave.open(str(W/f'{i}.wav')) as f:a=np.frombuffer(f.readframes(f.getnframes()),'<i2')/32768
        pos=0 if i>10 else B[i]*rate
        mix[pos:pos+len(a)]+=a*.93
    stop=7+elapsed(2,'нет')
    for beat in np.arange(0,60,60/144):
        if stop-.2<beat<stop+.44 or 27.8<beat<29:continue
        t=np.arange(6600)/rate
        tone=np.sin(2*np.pi*(56*t+1.3*(1-np.exp(-t*24))))*np.exp(-t*27)
        p=int(beat*rate);n=min(len(t),len(mix)-p);mix[p:p+n]+=.069*tone[:n]
    def fx(index,when,gain):
        path=next((R/'zvuki').glob(f'{index:02}-*.mp3'))
        a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),'-ac','1','-ar','48000','-f','f32le','-']),'<f4')
        p=int(when*rate);n=min(len(a),len(mix)-p);mix[p:p+n]+=gain*a[:n]
    for code,when,level in [(23,0,.14),(9,0.12,.11),(7,12.7,.1),(10,14+elapsed(4,'банк'),.14),(39,27.8,.09),(17,36,.07),(17,42,.06),(6,54,.11)]:
        fx(code,when,level)
    for kw in ('снятие','переводы','страховки','уведомления'):fx(5,20+elapsed(5,kw),.14)
    for kw in ('проверяй','погашай','трать'):fx(4,47+elapsed(9,kw),.12)
    mix[-800:]*=np.linspace(1,0,800)
    with wave.open(str(W/f'{name}.wav'),'wb') as f:
        f.setparams((1,2,rate,0,'NONE',''));f.writeframes((mix/max(1,np.abs(mix).max())*31900).astype('<i2').tobytes())
if __name__=='__main__':
    O.mkdir(parents=True,exist_ok=True)
    parser=argparse.ArgumentParser()
    parser.add_argument('--hook-a',action='store_true',help='Render only the selected hook A')
    args=parser.parse_args()
    frame(.65,11 if args.hook_a else 0,cover=True).save(O/'cover.jpg',quality=95)
    encode('body',7,60)
    versions=[('hook-A',11)] if args.hook_a else [('master',0),('hook-A',11),('hook-B',12),('hook-C',13)]
    for name,v in versions:
        encode(name,0,7,v);audio(name,v)
        listing=W/'join.txt';listing.write_text(f"file '{name}.mp4'\nfile 'body.mp4'\n")
        sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(listing),'-i',str(W/f'{name}.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',str(O/f'credit-card-{name}.mp4')],check=True)
