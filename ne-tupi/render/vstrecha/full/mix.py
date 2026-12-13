import json,subprocess,wave
from pathlib import Path
lines=json.loads(Path('lines.json').read_text())
N=json.loads(Path('cuts.json').read_text())[-1]
def stamp(f):
 n=round(f*1000/30)
 return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
with open('subs.srt','w') as w:
 for j,(f,a,b) in enumerate(lines):
  stop=lines[j+1][0] if j+1<len(lines) else N
  print(j+1,file=w);print(stamp(f),'-->',stamp(stop),file=w)
  print((a+'\n'+b).strip()+('\n' if j+1<len(lines) else ''),file=w)
fx=[(1,4),(43,1),(54,17),(98,3),(158,12),(241,4),(252,4),(265,4),(289,23),(377,16),(402,1),(418,32),(462,3),(519,1),(600,26),(650,1),(660,11),(709,12),(758,32),(823,13),(904,12),(957,15),(1001,1),(1060,35),(1178,1),(1251,4),(1358,3),(1384,11),(1436,13),(1519,12),(1549,4),(1587,1),(1658,32),(1705,32),(1769,11),(1817,1)]
cmd=['ffmpeg','-v','error','-y','-i','draft.wav']
graph=['[0:a]aresample=44100,highpass=f=70,loudnorm=I=-16:LRA=9:TP=-2,aresample=44100[v]']
for i,(f,idx) in enumerate(fx,1):
 p=next(Path('../../../zvuki').glob(f'{idx:02}-*.mp3'))
 cmd+=['-i',str(p)]
 graph.append(f'[{i}:a]aresample=44100,atrim=duration=1.3,afade=t=out:st=0.9:d=0.4,volume=0.13,adelay={round(f*1000/30)}:all=1[s{i}]')
graph.append('[v]'+''.join(f'[s{i}]' for i in range(1,len(fx)+1))+f'amix=inputs={len(fx)+1}:duration=first:normalize=0,alimiter=limit=0.92:level=0:latency=1,apad,atrim=duration={N/30}[o]')
subprocess.run(cmd+['-filter_complex',';'.join(graph),'-map','[o]','-ac','2','-ar','44100','mix.wav'],check=True)
