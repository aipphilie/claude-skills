"""Render series MP4s, matching narration, poses and word highlights."""
import argparse
from bisect import bisect_right
from functools import lru_cache
import json
import math
import os
from pathlib import Path
import subprocess as sp
import wave

import numpy as np
from PIL import Image, ImageDraw

from artwork import GOLD, GRAY, INK, PROPS, ROOT, WHITE, box, face, label, title
from voice import EPISODES, WORK

OUT=Path(os.environ["VIRAL_OUT"])
POSES=Path(os.environ["VIRAL_POSES"])
FPS=30

@lru_cache(maxsize=180)
def actor(pose,frame,height):
    paths=sorted((POSES/pose).glob("*.png"))
    with Image.open(paths[frame%len(paths)]) as image:
        return image.crop((29,337,1030,1621)).resize((round(height*1001/1284),height),Image.Resampling.LANCZOS)

def hero(im,pose,x,foot,height,t):
    cutout=actor(pose,int(t*14)%18,height)
    im.paste(cutout,(round(x-cutout.width/2),foot-height),cutout)

@lru_cache(maxsize=1)
def studio():
    im=Image.new("RGB",(1080,1920),WHITE)
    d=ImageDraw.Draw(im)
    for y in range(524,1280,48):
        for x in range(150,950,48):
            d.ellipse((x,y,x+2,y+2),fill=GRAY)
    return im

def art(episode,scene,u,heading,cover=False):
    im=studio().copy()
    d=ImageDraw.Draw(im)
    prop=PROPS[episode["id"]]
    position=[(540,763,295),(538,798,355),(710,795,337),(297,803,335),(732,803,332),(515,790,343),(540,800,321)][scene]
    x,foot,height=position
    if episode["id"]=="voice":
        x=261 if scene%2 else 817
        foot=1157
        height=406
    if episode["id"]=="argument":
        prop(d,scene,u,episode["accent"])
        hero(im,"point",290,1111,395,u)
        if scene!=1:hero(im,"shrug",790,1111,395,u+.23)
    else:
        pose=("shock","stop","reach","point","shrug","point","walkR")[scene]
        if scene==6 and not cover:
            x=min(920,round(x+max(0,u-1.6)*142))
        hero(im,pose,x,foot,height,u)
        prop(d,scene,u,episode["accent"])
    if not cover:
        beat=int(u/1.26)
        if beat%3 in (1,2):
            # Two crop sizes act as cutaways while titles stay anchored.
            margin=47 if beat%3==1 else 77
            im.paste(im.crop((margin,485+margin//2,1080-margin,1250-margin//2)).resize((1080,765),Image.Resampling.BILINEAR),(0,485))
    d=ImageDraw.Draw(im)
    label(d,(540,269),"НЕ ТУПИ",39)
    cover_y=507 if episode["id"]=="argument" else 610
    title(d,heading,cover_y if cover else 397)
    if 2<=scene<=5 and not cover:
        active=min(3,scene-1)
        for i in range(1,4):
            px=540+(i-2)*87
            box(d,(px-28,1291,px+28,1347),GOLD if i==active else WHITE,r=14,w=4)
            label(d,(px,1319),str(i),32)
    return im

def subtitles(d,words,t):
    at=[word[1] for word in words]
    index=bisect_right(at,t)-1
    if index<0 or t>words[-1][2]+.12:
        return
    offset=index//3*3
    labels=[w[0].upper() for w in words[offset:offset+3]]
    size=38
    while sum(face(size).getlength(s)+13 for s in labels)>432:
        size-=1
    widths=[face(size).getlength(s) for s in labels]
    x=(1080-sum(widths)-13*(len(labels)-1))/2
    for i,(text,w) in enumerate(zip(labels,widths)):
        active=offset+i==index
        y=1410-round(3*max(0,1-(t-at[index])*12)) if active else 1410
        if active:
            box(d,(x-4,y-size*.58,x+w+4,y+size*.66),GOLD,None,7)
        d.text((x+w/2,y),text,font=face(size),fill=INK,stroke_width=0 if active else 2,stroke_fill=WHITE,anchor="mm")
        x+=w+13

def load_audio(path):
    command=["ffmpeg","-v","error","-i",str(path),"-ar","48000","-ac","1","-f","f32le","-"]
    return np.frombuffer(sp.check_output(command),"<f4")

def mix(scratch,scenes,length):
    rate=48000
    output=np.zeros(round(length*rate),np.float32)
    def layer(sound,when,gain):
        p=round(when*rate)
        count=min(len(sound),len(output)-p)
        if count>0:output[p:p+count]+=sound[:count]*gain
    layer(load_audio(scratch/"voice.wav"),0,.94)
    for index,code in enumerate((23,5,4,43,26,6,19)):
        effect=next((ROOT/"zvuki").glob(f"{code:02}-*.mp3"))
        layer(load_audio(effect),scenes[index]["at"],.13)
    t=np.arange(6600)/rate
    for beat in np.arange(0,length-.15,.42):
        hz=88 if round(beat/.42)%4==0 else 69
        sound=np.sin(2*np.pi*hz*t)*np.minimum(1,t/.016)*np.exp(-t*29)
        layer(sound,beat,.045)
    output*=.96/max(1,np.abs(output).max())
    with wave.open(str(scratch/"mix.wav"),"wb") as stream:
        stream.setparams((1,2,rate,0,"NONE",""))
        stream.writeframes((output*32767).astype("<i2").tobytes())

def render(episode):
    scratch=WORK/episode["id"]
    scenes=json.loads((scratch/"timing.json").read_text())
    starts=[scene["at"] for scene in scenes]
    frames=math.ceil((scenes[-1]["words"][-1][2]+.67)*FPS)
    mix(scratch,scenes,frames/FPS)
    for variant,heading in zip(("A","B"),episode["covers"]):
        art(episode,0,.4,heading,True).save(OUT/f'{episode["id"]}-cover-{variant}.jpg',quality=93)
    path=OUT/f'{episode["id"]}.mp4'
    proc=sp.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r",str(FPS),"-i","-",
                   "-i",str(scratch/"mix.wav"),"-c:v","libx264","-threads","3","-preset","ultrafast","-crf","20",
                   "-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart",str(path)],stdin=sp.PIPE)
    assert proc.stdin
    for index in range(frames):
        t=index/FPS
        scene=max(0,bisect_right(starts,t)-1)
        picture=art(episode,scene,max(0,t-starts[scene]),scenes[scene]["title"])
        subtitles(ImageDraw.Draw(picture),scenes[scene]["words"],t)
        proc.stdin.write(picture.tobytes())
    proc.stdin.close()
    if proc.wait():raise RuntimeError(f"Encoding failed for {path.name}")
    print(path,flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("ids",nargs="*")
    selection=parser.parse_args().ids
    OUT.mkdir(parents=True,exist_ok=True)
    for episode in EPISODES:
        if not selection or episode["id"] in selection:render(episode)
