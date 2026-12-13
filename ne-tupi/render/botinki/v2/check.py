import json,subprocess
from pathlib import Path
assert ''.join(json.loads(Path('align.json').read_text())['characters'])==Path('script.txt').read_text().strip()
rows=Path('captions.txt').read_text().splitlines()
ts=[float(l.split('|')[0]) for l in rows]
assert len(ts)==46 and ts==sorted(set(ts)) and ts[-1]<84.4
assert 4*3000-8000==4000
assert 40//10*200-600==200 and 600//40==15
assert 50*60-2000==1000
assert 12*300-2400==1200 and 2400-300==2100
assert 5000-2000==3000 and 2*20==40
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json','Seven-1080p.mp4']))
v,a=info['streams']
assert (v['width'],v['height'],v['nb_frames'],v['codec_name'],a['codec_name'])==(1080,1920,'2532','h264','aac')
assert all(abs(float(s['duration'])-84.4)<.035 for s in [v,a])
print('OK',len(ts),v['nb_frames'],v['duration'],a['duration'])
