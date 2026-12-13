import subprocess,wave
from pathlib import Path
lines=[s.split('|') for s in Path('captions.txt').read_text().splitlines()]
def stamp(t):
 n=round(float(t)*1000)
 return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
srt=[]
for i,(t,a,b) in enumerate(lines):
 end=lines[i+1][0] if i+1<len(lines) else 84.4
 srt.append(f'{i+1}\n{stamp(t)} --> {stamp(end)}\n'+(a+'\n'+b).strip())
Path('Seven.srt').write_text('\n\n'.join(srt)+'\n')
fx=[(.3,10),(.63,19),(1.93,33),(2.28,4),(2.55,4),(2.8,4),(3.18,4),(3.7,26),(6.09,1),(7.81,9),(8.48,1),(9.08,42),(10,3),(10.64,4),(11.22,4),(11.88,20),(12.58,23),(14.21,6),(16.4,1),(18.12,33),(19.52,10),(20.28,3),(21.89,4),(23.61,4),(24.97,1),(25.41,4),(26.42,9),(27.56,2),(28.78,4),(30.96,9),(31.78,3),(33.5,8),(36.1,10),(37.9,1),(40.1,20),(41.23,9),(43,15),(44.89,23),(45.22,16),(47.24,18),(49.07,8),(51.56,3),(53.6,4),(54.54,11),(55.42,21),(56.77,9),(57.45,2),(58.73,3),(61.49,2),(62.64,17),(64.32,17),(65.72,24),(66.37,31),(67.11,26),(68.74,38),(69.67,1),(71.83,8),(74.12,6),(76.39,3),(76.84,10),(77.31,10),(78.1,34),(79.35,35),(80.04,33),(82.66,19)]
cmd=['ffmpeg','-v','error','-y','-i','voice.mp3']
g=['[0:a]aresample=44100,highpass=f=65,loudnorm=I=-15:LRA=8:TP=-2,aresample=44100[v]']
for i,(t,num) in enumerate(fx,1):
 cmd+=['-i',str(next(Path('../../../zvuki').glob(f'{num:02}-*.mp3')))]
 v=.095 if num in [4,20,28,29,10,8,42,11,12] else .14
 g.append(f'[{i}:a]aresample=44100,atrim=duration=1.1,afade=t=out:st=0.76:d=0.34,volume={v},adelay={round(t*1000)}:all=1[s{i}]')
g.append('[v]'+''.join(f'[s{i}]' for i in range(1,len(fx)+1))+f'amix=inputs={len(fx)+1}:duration=longest:normalize=0,alimiter=limit=0.92:level=0:latency=1,aresample=44100,apad=whole_len=3722040,atrim=end_sample=3722040[o]')
subprocess.run(cmd+['-filter_complex',';'.join(g),'-map','[o]','-ac','2','-ar','44100','mix.wav'],check=True)
