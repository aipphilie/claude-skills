"""Сводит закадровый голос, музыку канала и звуки действий."""
import argparse
from pathlib import Path
import subprocess

import numpy as np
from timeline import AUDIO, timeline

RATE=44100
ROOT=Path(__file__).resolve().parents[3]
FX=ROOT/'zvuki'
BED=ROOT/'youtube/ne-znayu-chego-hochu/render/muz/loop1.mp3'
EVENTS={
    'finish_break':('05-klik.mp3',.10,.35), 'finish_move':('28-tsik-bystro-a.mp3',.094,.22),
    'key':('10-monetki.mp3',.10,.07), 'switch':('05-klik.mp3',.075,.13),
    'split':('03-perehod-swipe.mp3',.075,.02), 'bowl':('10-monetki.mp3',.09,.38),
    'voice':('05-klik.mp3',.082,.12), 'pizza':('14-plyuh.mp3',.069,.31),
    'shipping':('03-perehod-swipe.mp3',.062,.17), 'friday':('05-klik.mp3',.117,.30),
    'chat_send':('12-soobshchenie.mp3',.086,.19), 'chat_reply':('11-uvedomlenie.mp3',.14,.1),
    'doorbell':('06-dzyn-insayt.mp3',.11,.13), 'photo':('32-foto-shchelchok.mp3',.10,.1),
    'ribbon_table':('03-perehod-swipe.mp3',.107,.45), 'formula':('04-pop.mp3',.065,.22),
    'route':('05-klik.mp3',.075,.18), 'pizza_last':('14-plyuh.mp3',.073,.17),
}


def pcm(path):
    cmd=['ffmpeg','-nostdin','-v','error','-i',str(path),'-f','f32le','-ac','1','-ar',str(RATE),'-']
    return np.frombuffer(subprocess.check_output(cmd),dtype='<f4')


def cover_gain(voice):
    samples=2205
    pad=(-len(voice))%samples
    groups=np.pad(voice,(0,pad)).reshape((-1,samples))
    rms=np.sqrt(np.mean(groups**2,axis=1))
    gain=.065-.030*np.minimum(1,rms/.07)
    smooth=np.convolve(np.pad(gain,(2,2),mode='edge'), np.ones(5)/5, mode='valid')
    return np.interp(np.arange(len(voice)),np.arange(len(gain))*samples+samples/2,smooth).astype('float32')


def make_mix(output,meta):
    titles,cues,_,chapters,_,duration=timeline()
    mix=np.zeros(round(duration*RATE),dtype=np.float32)
    for i,start in enumerate(chapters):
        voice=pcm(AUDIO/f'ch{i:02d}.mp3')
        at=round(start*RATE)
        mix[at:at+len(voice)]+=voice*.92
    duck=cover_gain(mix)
    music=pcm(BED)
    # Плавная склейка петли и огибающая, чтобы фон не спорил с голосом.
    overlap=round(.32*RATE)
    cycle=music[:-overlap].copy()
    fade=np.linspace(0,1,overlap,dtype=np.float32)
    cycle[:overlap]=music[-overlap:]*(1-fade)+music[:overlap]*fade
    bed=np.resize(cycle,len(mix))
    intro=round(.6*RATE)
    outro=round(2.1*RATE)
    bed[:intro]*=np.linspace(0,1,intro)
    bed[-outro:]*=np.linspace(1,0,outro)
    mix+=bed*duck
    effects={}
    for cue in cues:
        if cue.mode not in EVENTS:
            continue
        name,gain,delay=EVENTS[cue.mode]
        if name not in effects:
            effects[name]=pcm(FX/name)
        sound=effects[name]
        at=round((cue.time+delay)*RATE)
        count=min(len(sound),len(mix)-at)
        mix[at:at+count]+=sound[:count]*gain
    proc=subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','1','-ar',str(RATE),
                         '-i','-','-af','loudnorm=I=-16:TP=-1.8:LRA=7:dual_mono=true,'
                         'aresample=176400,alimiter=limit=.43:attack=4:release=60:level=false:latency=true',
                         '-ar',str(RATE),'-c:a','aac','-b:a','192k',str(output)],
                        input=np.clip(mix,-.99,.99).astype('<f4').tobytes())
    proc.check_returncode()
    stamps=[round(t*1000) for t in chapters+[duration]]
    sections=[';FFMETADATA1','title=Почему ты уже не радуешься тому, о чём мечтал?','artist=Не тупи']
    for i,title in enumerate(titles):
        sections.extend(['[CHAPTER]','TIMEBASE=1/1000',f'START={stamps[i]}',f'END={stamps[i+1]}',f'title={title}'])
    meta.write_text('\n'.join(sections)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('chapters',type=Path)
    args=parser.parse_args()
    make_mix(args.output,args.chapters)
