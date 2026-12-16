"""Rebuild only the opening for the two local hook tests."""
import json
import math
import os
from pathlib import Path
import subprocess as sp
import wave
import numpy as np
from PIL import ImageDraw
from piper import PiperVoice, SynthesisConfig
from film import OUT,WORK,shots,starts,artwork,captions

voice=PiperVoice.load(os.environ["PIPER_MODEL"])
sample_rate=48000
first_frames=math.ceil(starts[1]*30)
boundary=first_frames/30
base=OUT/"ne_vpn_reel_A.mp4"
body=WORK/"body.mp4"
def run(*a):
    sp.run(["ffmpeg","-v","error","-y",*map(str,a)],check=True)
run("-ss",f"{boundary:.6f}","-i",base,"-an","-c:v","copy",body)
with wave.open(str(WORK/"mix.wav")) as audio:
    tail=audio.readframes(audio.getnframes())[round(boundary*sample_rate)*2:]
for version,title,line in [
    ("B","КАКАЯ ИЗ НИХ ПОДДЕЛЬНАЯ?","Две одинаковые сети вайфай. Но к одной лучше не подключаться."),
    ("C","ТЫ ПРИШЁЛ ЗА КОФЕ","Ты пришёл в кафе за кофе. А кто-то другой пришёл за твоими данными.")]:
    sound=np.concatenate([c.audio_float_array for c in voice.synthesize(line,SynthesisConfig(length_scale=.91))])
    loud=np.nonzero(np.abs(sound)>.015)[0]
    sound=sound[max(0,loud[0]-450):loud[-1]+800]
    spoken=len(sound)/voice.config.sample_rate
    frames=math.ceil((spoken+.24)*30)
    words=line.split()
    weights=np.array([max(2,len(w.strip(".,?!")))+1 for w in words],float)
    ends=np.cumsum(weights/weights.sum()*spoken)
    s=dict(words=[[w,.06+a,.06+b] for w,a,b in zip(words,[0,*ends[:-1]],ends)],end=.06+spoken)
    shots[0]["title"]=title
    clip=WORK/f"intro-{version}.mp4"
    pipe=sp.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-threads","4","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",str(clip)],stdin=sp.PIPE)
    for k in range(frames):
        t=k/30
        im=artwork(0,t);captions(ImageDraw.Draw(im),s,t);pipe.stdin.write(im.tobytes())
    pipe.stdin.close()
    if pipe.wait():raise RuntimeError("Hook render failed")
    sample=np.interp(np.arange(round(spoken*sample_rate))*voice.config.sample_rate/sample_rate,np.arange(len(sound)),sound)
    head=np.zeros(frames*1600);offset=int(.06*sample_rate)
    head[offset:offset+len(sample)]=sample*.86
    effect=next((Path(__file__).resolve().parents[2]/"zvuki").glob("23-*.mp3"))
    fx=np.frombuffer(sp.check_output(["ffmpeg","-v","error","-i",str(effect),"-f","f32le","-ar","48000","-ac","1","-"]),"<f4")
    n=min(len(head),len(fx));head[:n]+=fx[:n]*.15
    wav=WORK/f"{version}.wav"
    with wave.open(str(wav),"wb") as w:
        w.setparams((1,2,sample_rate,0,"NONE",""));w.writeframes((np.clip(head,-1,1)*32766).astype("<i2").tobytes()+tail)
    listing=WORK/f"{version}.txt"
    listing.write_text(f"file '{clip}'\nfile '{body}'\n")
    run("-f","concat","-safe","0","-i",listing,"-i",wav,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest",OUT/f"ne_vpn_reel_{version}.mp4")
