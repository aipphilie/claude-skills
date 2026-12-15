import os,json,urllib.request as u,base64
from pathlib import Path
p=Path('voice.mp3')
if p.exists(): raise SystemExit('voice.mp3 already exists')
body=dict(text=Path('script.txt').read_text().strip(),model_id='eleven_v4',language_code='ru')
url='https://api.elevenlabs.io/v1/text-to-speech/TX3LPaxmHKxFdv7VOQHJ/with-timestamps?output_format=mp3_44100_128'
try:
 j=json.load(u.urlopen(u.Request(url,json.dumps(body).encode(),{'xi-api-key':os.environ['ELEVENLABS_API_KEY'],'Content-Type':'application/json'}),timeout=180))
except u.HTTPError as ex:
 detail=json.load(ex).get('detail',{}); print(ex.code,detail.get('status'),detail.get('message','')[:290]);raise SystemExit(1)
p.write_bytes(base64.b64decode(j['audio_base64']))
a=j['alignment']
Path('align.json').write_text(json.dumps(a,ensure_ascii=False))
print(a['character_end_times_seconds'][-1],len(a['characters']))
