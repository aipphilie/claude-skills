"""Generate one cached voice take, then fit each spoken section to its edit."""
import base64,json,os,re,subprocess as sp
from pathlib import Path
from urllib.request import Request,urlopen
import numpy as np
W=Path(os.environ['CARD_WORK'])
D=Path(__file__).parent
rows=(D/'lines.txt').read_text().splitlines()
bounds=[0,3,7,10,14,20,28,35,42,47,54,60]
cache=W/'take.json'
if not cache.exists():
    req=Request('https://api.elevenlabs.io/v1/text-to-speech/hU3rD0Yk7DoiYULTX1pD/with-timestamps',data=json.dumps(dict(model_id='eleven_v4',text='\n'.join(rows))).encode(),headers={'xi-api-key':os.environ['ELEVENLABS_API_KEY'],'Content-Type':'application/json'})
    with urlopen(req,timeout=160) as r: cache.write_bytes(r.read())
r=json.loads(cache.read_text())
(W/'voice.mp3').write_bytes(base64.b64decode(r['audio_base64']))
a=r['alignment'];st=a['character_start_times_seconds'];en=a['character_end_times_seconds'];t=''.join(a['characters'])
cursor=0
for i,line in enumerate(rows):
    k=t.index(line,cursor);cursor=k+len(line)
    x=max(0,st[k]-.025);y=en[cursor-1]+.035
    length=bounds[i+1]-bounds[i] if i<11 else 7
    speed=max(.9,(y-x)/(length-.12))
    sp.run(['ffmpeg','-v','error','-y','-i',str(W/'voice.mp3'),'-af',f'atrim=start={x}:end={y},asetpts=PTS-STARTPTS,atempo={speed},apad','-t',str(length),'-ar','48000','-ac','1',str(W/f'{i}.wav')],check=True)
    words=[[m.group(),max(0,(st[k+m.start()]-x)/speed),min(length,(en[k+m.end()-1]-x)/speed)] for m in re.finditer(r'\S+',line)]
    (W/f'{i}.json').write_text(json.dumps(words,ensure_ascii=False))
