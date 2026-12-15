from pathlib import Path
import numpy as np,subprocess as sp,json
p='Golubi-Eleven-v4-1080p.mp4'
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))['streams']
assert (v['width'],v['height'],v['codec_name'],a['codec_name'],int(v['nb_frames']))==(1080,1920,'h264','aac',1800)
assert all(abs(float(s['duration'])-60)<.03 for s in [a,v])
caps=Path('Golubi-v4.srt').read_text()
assert caps.count('-->')==30 and 'Ссылка в шапке профиля.' in caps and 'NE VPN' in caps
x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-xerror','-i',p,'-vn','-f','f32le','-ac','2','-ar','44100','-']),np.float32).reshape(-1,2)
assert np.all(abs(x).max(axis=0)<1.0)
def sec(a):return float(a[3:5])*60+float(a[6:].replace(',','.'))
for st in caps.strip().split('\n\n'):
 s,t=st.splitlines()[1].split(' --> ')
 assert np.std(x[int(sec(s)*44100):int(sec(t)*44100)])>.009,st
print('OK',v['duration'],a['duration'],v['nb_frames'],abs(x).max(axis=0))
