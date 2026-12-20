import argparse,json,shutil,subprocess
from fractions import Fraction
from pathlib import Path
p=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser()
a.add_argument('--media',type=Path)
a.add_argument('--render',type=Path)
args=a.parse_args()
def check(ok,why):
 if not ok:raise SystemExit('FAIL '+str(why))
for tool in ['ffmpeg','ffprobe','node','espeak-ng','rsvg-convert','chromium']:
 print(tool,shutil.which(tool) or 'unavailable')
rows=json.loads((p/'cast/selection.json').read_text())
check([item['row'] for item in rows]==[2,1,1,1,2,3,3,1,1],'cast')
for item in rows:
 f=p/'cast'/item['file']
 with f.open('rb') as stream:check(stream.read(8)==b'\x89PNG\r\n\x1a\n',f)
s=json.loads((p/'test/scene.json').read_text())
end=0
for name,x,y in s['shots']:
 check(x==end and x<y,name)
 end=y
check(end==s['frames']==540,'frames')
last=0
for l in s['lines']:
 check(last<=l['start']<l['end']<=end,l)
 last=l['end']
print('OK cast and timeline')
def probe(f,length,render=False):
 if not shutil.which('ffprobe') or not shutil.which('ffmpeg'):raise SystemExit('Video checks require ffprobe and ffmpeg')
 info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(f)]))
 v=next(i for i in info['streams'] if i['codec_type']=='video')
 audio=next(i for i in info['streams'] if i['codec_type']=='audio')
 check(v['codec_name']=='h264' and audio['codec_name']=='aac',f)
 check((v['width'],v['height'])==((1080,1920) if render else (512,910)),f)
 check(Fraction(v['avg_frame_rate'])==30 and abs(float(info['format']['duration'])-length)<(.08 if render else .25),f)
 if render:check(int(v['nb_frames'])==540 and v['pix_fmt']=='yuv420p' and abs(float(audio['duration'])-18)<.1,'render')
 subprocess.run(['ffmpeg','-v','error','-xerror','-threads','3','-i',str(f),'-map','0:v:0','-map','0:a:0','-f','null','-'],check=True)
 print('OK',f.name,info['format']['duration'])
if args.media:
 for i,d in enumerate([130.2,131.1,142.7,146.5,179.8,179.1],1):probe(args.media/f'R{i:02}.mp4',d)
if args.render:probe(args.render,18,True)
