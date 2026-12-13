import json,subprocess
from pathlib import Path
d=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json','Seven-NE-1080p.mp4']))
v,a=d['streams']
assert (v['width'],v['height'],v['nb_frames'],v['codec_name'],a['codec_name'])==(1080,1920,'2694','h264','aac')
assert all(abs(float(s['duration'])-89.8)<.035 for s in [v,a])
s=Path('script.txt').read_text()
assert s.index('ты переплатишь двести')<s.index('ви-пи-эн')<s.index('Едем на работу')
srt=Path('Seven-NE.srt').read_text()
assert srt.count('-->')==49 and '00:00:27,500 -->' in srt and '--> 00:00:32,900' in srt
assert Path('../v2/Seven-1080p.mp4').is_file()
print(v['duration'],a['duration'],v['nb_frames'])
