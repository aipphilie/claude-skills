"""Mix the channel's foley with a restrained original low pulse."""
import json
import os
import subprocess as sp
import wave
from pathlib import Path
import numpy as np

work=Path(os.environ["WIFI_WORK"])
root=Path(__file__).resolve().parents[2]
shots=json.loads((work/"timeline.json").read_text())
rate=48000
length=max(40,shots[-1]["end"]+1.18,shots[-1]["at"]+2.55)
def load(p):
    return np.frombuffer(sp.check_output(["ffmpeg","-v","error","-i",str(p),"-f","f32le","-ar",str(rate),"-ac","1","-"]),"<f4")
mix=np.zeros(round((length+.04)*rate))
def insert(arr,t,gain):
    start=round(t*rate)
    n=min(len(arr),len(mix)-start)
    if n>0:mix[start:start+n]+=arr[:n]*gain
insert(load(work/"voice.wav"),0,.94)
sounds=[23,4,5,39,21,12,11,26,19,6,5,35,8,7,4,6]
for s,effect in zip(shots,sounds):
    sample=load(next((root/"zvuki").glob(f"{effect:02}-*.mp3")))
    insert(sample,s["at"],.15)
for beat in np.arange(.1,length,.8):
    if shots[3]["at"]-.2<beat<shots[4]["at"]:continue
    warm=beat>=shots[9]["at"]
    t=np.arange(int(.48*rate))/rate
    hz=(98 if warm else 73.416)
    envelope=np.minimum(1,t/.025)*np.exp(-t*11)
    insert((np.sin(2*np.pi*hz*t)+.26*np.sin(4*np.pi*hz*t))*envelope,beat,.045)
mix*=.97/max(1,np.abs(mix).max())
with wave.open(str(work/"mix.wav"),"wb") as w:
    w.setparams((1,2,rate,0,"NONE",""));w.writeframes((mix*32767).astype("<i2").tobytes())
