from pathlib import Path
import numpy as np,subprocess as sp,scipy.signal as sig
from scipy.io.wavfile import write
F=44100
def decode(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(F),'-']),np.float32)
rows=[s.split('|') for s in Path('cues.txt').read_text().splitlines()]
def stamp(t):
 n=round(t*1000)
 return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
def prep(i):
 t,n,s=rows[i];t=float(t);n=int(n)
 end={29:61.78,34:21.55,11:24.06,23:47.55,27:57.34}.get(i,float(rows[(i+1)%len(rows)][0]))
 x=decode(f'raw/{i}.mp3')
 ids=np.where(abs(x)>.009)[0];x=x[max(0,ids[0]-1100):ids[-1]+2200]
 if i in (4,28,33,23):
  a=np.flatnonzero(abs(x)>.008); gaps=np.flatnonzero(np.diff(a)>F*.18)
  for g in gaps[::-1]:x=np.r_[x[:a[g]+2400],x[a[g+1]-1600:]]
 limit=end-t-.045;scale=max(.9,len(x)/F/limit)
 print(i,round(len(x)/F,2),round(limit,2),round(scale,2))
 if scale!=1:
  x=np.frombuffer(sp.run(['ffmpeg','-loglevel','error','-f','f32le','-ac','1','-ar',str(F),'-i','-','-af',f'atempo={scale:.5f}','-f','f32le','-'],input=x.tobytes(),stdout=sp.PIPE,check=True).stdout,np.float32)
 x=x[:int(limit*F)]
 x=sig.sosfilt(sig.butter(2,240 if i in (17,18,19,7,31,33) else 76,fs=F,btype='high',output='sos'),x)
 x=np.tanh(x/(np.std(x)*4.1))
 if n>95:x+=.22*np.roll(x,950)
 if i in (17,18,19,7,31,33):x=sig.sosfilt(sig.butter(2,4200,fs=F,output='sos'),x)
 x*= (.205 if n>85 else .158 if n<0 else .18)/np.std(x)
 x[-820:]*=np.linspace(1,0,820)
 return t,end,x
clips=[prep(i) for i in range(len(rows))]
rng=np.random.default_rng(16)
base=np.zeros((62*F,2))
def put(t,x,v=1,pan=0):
 i=round(t*F);x=x[:len(base)-i]*v
 base[i:i+len(x),0]+=x*(1-pan);base[i:i+len(x),1]+=x*(1+pan)
# Original plucked bass, rim shots and ticking percussion at 148 BPM.
def sound(f,d,drop=0):
 t=np.arange(round(F*d))/F
 return np.sin(2*np.pi*(t*f+drop*(1-np.exp(-26*t))))*np.exp(-5*t/d)*np.minimum(1,t*1100)
tick=sig.sosfilt(sig.butter(2,6500,fs=F,btype='high',output='sos'),rng.normal(size=round(.085*F)))*np.exp(-np.arange(round(.085*F))/630)
kick=sound(56,.29,5)
for begin,end in [(0,13.43),(13.6,20.23),(24.72,34.68),(40.27,45.68),(48.14,50),(51.8,56.31),(57.46,61.69)]:
 for j,t in enumerate(np.arange(begin,end,60/148/2)):
  f=[98,147,196,233,110,147,165,185,98,147,196,233,82,123,165,185][j%16]
  if j%4 in [0,3]:put(t,sound(f,.33,1)+.26*sound(f*2,.33),.066)
  if j%4==0:put(t,kick,.109)
  if j%4==2:put(t,tick+.34*sound(224,.085),.063)
  if j%2:put(t,tick,.024,.24*(-1)**(j//2))
  if j%8 in (1,4,6):put(t,sound(f*4,.19),.022,.32)
# Cab ambience and call tones
for t,d in [(8.9,4.6),(14.2,5.6),(29,5.86),(35,5)]:
 u=np.arange(round(d*F))/F
 v=sig.sosfilt(sig.butter(2,600,fs=F,output='sos'),rng.normal(size=len(u)))
 put(t,(.128*v+.012*np.sin(2*np.pi*(u*77+u*u*5)))*np.sin(np.pi*u/d))
for t in [56.48,56.96,58.74,59.18]:
 for j,f in enumerate([740,987,1245]):put(t+j*.081,sound(f,.29),.055,.16)
for t in [23.49,23.63,23.79]:
 for j in range(3):put(t+j*.013,tick,.079,j*.22-.21)
fx=[(0,26),(.24,4),(.85,1),(1.2,43),(2.14,33),(2.79,4),(3.75,16),(4.68,19),(4.91,22),(5.26,3),(5.72,5),(6.92,20),(7.54,4),(8.88,33),(9.35,23),(10.87,15),(11.58,1),(12.48,10),(13.42,3),(15.46,5),(16.53,4),(18.66,42),(20.28,39),(21.42,1),(24.56,43),(24.83,26),(26.53,4),(27.64,6),(29.03,33),(30.21,41),(31.17,41),(31.74,41),(32.42,41),(32.98,38),(33.38,27),(34.86,3),(35.04,5),(36.83,26),(38.49,19),(39.73,26),(40.16,33),(40.66,32),(42.57,4),(43.32,16),(44.41,23),(45.85,5),(46.64,13),(47.53,42),(48.05,14),(49.87,3),(51.82,5),(53.87,1),(55.68,5),(56.4,4),(57.36,8),(58.28,1),(59.13,38),(60.58,19),(60.94,43),(61.51,42)]
cache={}
for j,(t,k) in enumerate(fx):
 if k not in cache:cache[k]=decode(next(Path('../../../zvuki').glob(f'{k:02}-*.mp3')))[:round(F*.81)]
 x=cache[k].copy();x*=np.minimum(1,np.arange(len(x))[::-1]/5500)
 put(t,x,.12 if k in [4,5,6,13,41] else .175,.19*(-1)**j)
bed=base.copy()
import sys
for name,ids in [('clean',list(range(30))),('ad',list(range(6))+list(range(30,35))+list(range(11,30)))]:
 if len(sys.argv)>1 and name not in sys.argv[1:]:continue
 base=bed.copy();srt=[]
 for j,i in enumerate(ids):
  t,end,x=clips[i];put(t,x)
  srt.append(str(j+1)+'\n'+stamp(t)+' --> '+stamp(end)+'\n'+rows[i][2].replace('/','\n'))
 Path(name+'.srt').write_text('\n\n'.join(srt)+'\n')
 write(name+'.wav',F,(np.tanh(base*1.14)*30100).astype('int16'))
