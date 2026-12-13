import subprocess,wave
from pathlib import Path
lines=[s.split('|') for s in Path('captions.txt').read_text().splitlines()]
def stamp(t):
 n=round(float(t)*1000)
 return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
srt=[]
for i,(t,a,b) in enumerate(lines):
 end=lines[i+1][0] if i+1<len(lines) else 70.4
 srt.append(f'{i+1}\n{stamp(t)} --> {stamp(end)}\n'+(a+'\n'+b).strip())
Path('Boots.srt').write_text('\n\n'.join(srt)+'\n')
fx=[(.12,4),(.38,19),(1.89,1),(3.8,20),(5.48,3),(7.22,10),(8.34,33),(10.46,1),(11,42),(11.95,3),(12.48,17),(13.45,3),(14.16,11),(15.26,1),(16.86,8),(17.71,3),(18.75,9),(19.62,10),(20.14,4),(21.72,28),(22.19,29),(22.6,28),(23.05,29),(24.22,23),(25.08,20),(26.1,20),(26.9,20),(27.67,20),(28.58,1),(31.32,3),(31.87,4),(32.18,4),(32.49,4),(32.81,4),(33.71,9),(34.45,33),(35.69,3),(36.85,12),(39,15),(40.48,1),(41.66,6),(42.61,38),(43.48,19),(44.71,15),(46.55,42),(48.05,23),(49.92,5),(50.93,3),(52.5,10),(53.9,4),(54.79,6),(56.27,34),(58.38,1),(58.74,4),(61.49,3),(62.2,10),(63.02,10),(63.85,10),(64.7,1),(65.6,35),(67.25,3),(67.89,8),(68.8,19)]
cmd=['ffmpeg','-v','error','-y','-i','voice.mp3']
g=['[0:a]aresample=44100,highpass=f=65,loudnorm=I=-15:LRA=8:TP=-2,aresample=44100[v]']
for i,(t,num) in enumerate(fx,1):
 cmd+=['-i',str(next(Path('../../../zvuki').glob(f'{num:02}-*.mp3')))]
 v=.095 if num in [4,20,28,29,10,8,42,11,12] else .14
 g.append(f'[{i}:a]aresample=44100,atrim=duration=1.1,afade=t=out:st=0.76:d=0.34,volume={v},adelay={round(t*1000)}:all=1[s{i}]')
g.append('[v]'+''.join(f'[s{i}]' for i in range(1,len(fx)+1))+f'amix=inputs={len(fx)+1}:duration=longest:normalize=0,alimiter=limit=0.92:level=0:latency=1,aresample=44100,apad=whole_len=3104640,atrim=end_sample=3104640[o]')
subprocess.run(cmd+['-filter_complex',';'.join(g),'-map','[o]','-ac','2','-ar','44100','mix.wav'],check=True)
