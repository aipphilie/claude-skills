from pathlib import Path
import subprocess
base=Path('../v2')
if not (base/'mix.wav').exists():subprocess.run(['python3','mix.py'],cwd=base,check=True)
ad=Path('../../vstrecha/full')
speech=next(l for l in (ad/'script.txt').read_text().splitlines() if 'приют' in l)
raw=(base/'script.txt').read_text()
assert raw.count('Едем на работу.')==1
Path('script.txt').write_text(raw.replace('Едем на работу.',speech+'\nЕдем на работу.'))
caps=[]
for row in (base/'captions.txt').read_text().splitlines():
 t,x,y=row.split('|');f=round(float(t)*30)
 caps.append((987 if f==834 else f+162*(f>=825),x,y))
caps.extend([(825,'КСТАТИ, У НАС ЕСТЬ','СВОЙ VPN.'),(884,'50% ДОХОДА','ОТ ВАШИХ ПОДПИСОК'),(932,'МЫ ОТПРАВЛЯЕМ В ПРИЮТ','ДЛЯ ЖИВОТНЫХ.')])
caps.sort()
def tc(f):
 n=round(f*1000/30)
 return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
srt=[]
for i,(f,x,y) in enumerate(caps):
 end=caps[i+1][0] if i+1<len(caps) else 2694
 srt.append(f'{i+1}\n{tc(f)} --> {tc(end)}\n'+(x+'\n'+y).strip())
Path('Seven-NE.srt').write_text('\n\n'.join(srt)+'\n')
# The sponsor read is isolated from the dry narration of the previous release.
graph="""[0:a]asplit=2[pre][post];
[pre]atrim=end=27.5,asetpts=PTS-STARTPTS,afade=t=out:st=27.46:d=0.04[a];
[post]atrim=start=27.5,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.03[b];
[1:a]atrim=start=36.62:end=42.73,asetpts=PTS-STARTPTS,atempo=1.145,highpass=f=65,loudnorm=I=-15:LRA=8:TP=-2,aresample=44100,aformat=channel_layouts=stereo,apad,atrim=end_sample=238140,afade=t=in:st=0:d=0.02,afade=t=out:st=5.32:d=0.08[ad];
[a][ad][b]concat=n=3:v=0:a=1[dry];
[2:a]atrim=duration=0.7,volume=0.11,adelay=27455:all=1[coin];
[dry][coin]amix=inputs=2:normalize=0:duration=first[out]"""
subprocess.run(['ffmpeg','-v','error','-y','-i',str(base/'mix.wav'),'-i',str(ad/'voice.mp3'),'-i','../../../zvuki/10-monetki.mp3','-filter_complex',graph,'-map','[out]','-ar','44100','mix.wav'],check=True)
