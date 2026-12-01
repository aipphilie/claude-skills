"""Сборка Full HD по реальным таймингам речи."""
from bisect import bisect_right
from functools import lru_cache
from pathlib import Path
import argparse
import math
import subprocess

from PIL import Image, ImageDraw
import art
from art import W,H,INK,WHITE,YEL,PAPER
from timeline import FPS, timeline

TITLES, CUES, WORDS, CHAPTERS, DURATIONS, DURATION = timeline()
STARTS=[s.time for s in CUES]
FRAMES=math.ceil(DURATION*FPS)
TEXT_STAGE=art.ARENA | art.ROOM | {'split'}
CLOSEUPS={'trophy':(1090,625), 'switch':(1150,570), 'doorbell':(544,500),
          'pizza_last':(1230,670), 'ribbon_table':(1130,671), 'voice':(1314,560),
          'chat_reply':(1314,510), 'photo':(1260,600), 'bowl':(1180,672)}
groups=[]
group=[]
for word in WORDS:
    text=word[0].strip('«»').upper()
    if group and (len(group)>5 or word[3]!=group[-1][3] or
                  art.font(43).getlength(' '.join(w[0] for w in group)+' '+text)>1310):
        groups.append(group)
        group=[]
    group.append((text,*word[1:]))
    if text.endswith(('.', '?', '!', '…')):
        groups.append(group)
        group=[]
if group:
    groups.append(group)
GROUP_STARTS=[g[0][1]-.035 for g in groups]


@lru_cache(maxsize=600)
def subtitles(index, active):
    group=groups[index]
    widths=[round(art.font(43).getlength(word[0])) for word in group]
    im=Image.new('RGB',(sum(widths)+17*len(widths)+36,82),INK)
    d=ImageDraw.Draw(im)
    x=25
    for i,(item,width) in enumerate(zip(group,widths)):
        if i==active:
            art.box(d,(x-8,10,x+width+8,72),YEL,8,None)
        art.txt(d,(x,42),item[0],43,INK if i==active else WHITE,'lm')
        x+=width+17
    return im


def captions(im,t):
    i=bisect_right(GROUP_STARTS,t)-1
    if i<0 or t>groups[i][-1][2]+.22:
        return
    active=bisect_right([w[1] for w in groups[i]],t)-1
    sub=subtitles(i,active)
    im.paste(sub,((W-sub.width)//2,H-113))


@lru_cache(maxsize=300)
def heading(title,wide):
    width=1660 if wide else 550
    size=86 if wide else 94
    while size>46 and (max(map(art.font(size).getlength, title.split()))>width-58 or
                       len(art.wrap(title,width-58,size).splitlines())>(1 if wide else 4)):
        size-=4
    lines=art.wrap(title,width-58,size).splitlines()
    while not wide and size>50 and len(lines)>1 and len(lines[0])<=2:
        size-=4
        lines=art.wrap(title,width-58,size).splitlines()
    height=round(len(lines)*(size*1.18)+47)
    w=math.ceil(max(art.font(size).getlength(s) for s in lines))+58
    im=Image.new('RGBA',(w+10,height+12))
    d=ImageDraw.Draw(im)
    art.box(d,(9,11,w+8,height+10),INK,16,None)
    art.box(d,(0,0,w-1,height-1),YEL,16,INK,4)
    for j,row in enumerate(lines):
        art.txt(d,(29,21+size*.55+j*size*1.18),row,size,INK,'lm')
    return im


@lru_cache(maxsize=32)
def chapter_label(n,cover=False):
    text='НЕ ТУПИ' if cover or n==0 else f'{n:02d}  /  {TITLES[n].upper()}'
    w=round(art.font(29).getlength(text))+54
    im=Image.new('RGB',(w,46),INK)
    art.txt(ImageDraw.Draw(im),(27,23),text,29,WHITE,'lm')
    return im


def frame(t,cover=None):
    i=max(0,bisect_right(STARTS,t)-1)
    cue=CUES[i]
    next_start=STARTS[i+1] if i+1<len(CUES) else DURATION
    local=t-cue.time
    if cue.mode=='end' and not cover:
        if t>DURATION-.14:
            return Image.new('RGB',(W,H),INK)
        return art.visuals('end',cue.title,local,next_start-cue.time)
    mode='finish_move' if cover else cue.mode
    title=cover or cue.title
    if cover:
        im=art.backdrop('arena').copy()
        art.track_scene(im,'finish_move',.64,1.5,cover=True)
    else:
        im=art.visuals(mode,title,local,next_start-cue.time)
    if not cover and mode in CLOSEUPS and local<.32:
        focus_x,focus_y=CLOSEUPS[mode]
        inset=1-.115*(1-art.ease(local/.32))
        x=(1-inset)*focus_x
        y=(1-inset)*focus_y
        im=im.resize((W,H),Image.Resampling.BILINEAR,(x,y,x+W*inset,y+H*inset))
    if cover:
        im.paste(chapter_label(0,True),(82,67))
        d=ImageDraw.Draw(im)
        art.box(d,(74,220,699,762),INK,23,None)
        art.box(d,(62,206,687,750),YEL,23,INK,6)
        for row,text in enumerate(title.split(' ')):
            art.txt(d,(374,300+168*row),text,119)
        return im
    im.paste(chapter_label(cue.chapter),(79,55))
    wide=mode in TEXT_STAGE
    hdr=heading(title,wide)
    x=79-(int(45*(1-art.ease(local/.24))))
    y=135 if wide else 355+(560-hdr.height)//4
    im.paste(hdr,(x,y),hdr)
    if not wide:
        d=ImageDraw.Draw(im)
        art.line(d,[(82,y+hdr.height+43),(251,y+hdr.height+43)],INK,5)
    captions(im,t)
    return im


def render(a,b,out):
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}',
         '-framerate',str(FPS),'-i','-','-an','-c:v','libx264','-preset','ultrafast',
         '-tune','animation','-threads','2','-crf','18','-pix_fmt','yuv420p',str(out)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as enc:
        for i in range(a,b):
            enc.stdin.write(frame(i/FPS).tobytes())
            if i%480==0:
                print(i,b,flush=True)
        enc.stdin.close()
        if enc.wait():
            raise RuntimeError('FFmpeg failed')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preview',type=Path)
    parser.add_argument('--start',type=int,default=0)
    parser.add_argument('--end',type=int,default=FRAMES)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    if args.preview:
        args.preview.mkdir(parents=True,exist_ok=True)
        for i,cue in enumerate(CUES):
            span=(STARTS[i+1] if i+1<len(CUES) else DURATION)-cue.time
            im=frame(cue.time+min(.62,span*.55))
            im.thumbnail((384,216))
            im.save(args.preview/f'{i:03d}-{cue.mode}.jpg',quality=90)
        frame(0,'ТЕПЕРЬ ЭТО НОРМА').save(args.preview/'cover.jpg',quality=95)
    if args.output:
        render(args.start,args.end,args.output)


if __name__=='__main__':
    main()
