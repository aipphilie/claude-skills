import json,subprocess as sp,numpy as np
from pathlib import Path
for name,ver in [('Golubi','clean'),('Golubi-NE','ad')]:
 p=f'{name}-1080p.mp4'
 v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))['streams']
 assert (v['width'],v['height'],v['codec_name'],a['codec_name'],int(v['nb_frames']))==(1080,1920,'h264','aac',1860)
 assert all(abs(float(s['duration'])-62)<.03 for s in [a,v])
 caps=Path(ver+'.srt').read_text()
 assert caps.count('-->')==30 and ('NE VPN' in caps)==(ver=='ad')
 assert ('Ссылка в шапке профиля.' in caps)==(ver=='ad')
 x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-xerror','-i',p,'-vn','-f','f32le','-ac','1','-ar','24000','-']),np.float32)
 print(name,v['duration'],a['duration'],v['nb_frames'],float(abs(x).max()))
 assert max(abs(x))<1.01
 for st in caps.strip().split('\n\n'):
  s,t=st.splitlines()[1].split(' --> ')
  def sec(a):return float(a[3:5])*60+float(a[6:].replace(',','.'))
  assert np.std(x[int(sec(s)*24000):int(sec(t)*24000)])>.035
