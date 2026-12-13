from pathlib import Path
import json,re,math
load=lambda name: json.loads(Path(name).read_text())
a=load('align.json')
s=''.join(a['characters'])
assert s==Path('script.txt').read_text().strip()
cues=load('lines.json')
words=list(re.finditer(r'\S+',s))
anchors=[];pos=0
for f,x,y in cues:
 text=(x+' '+y).strip()
 n=len(text.split())
 part=s[words[pos].start():words[pos+n-1].end()]
 tm=round(a['character_start_times_seconds'][words[pos].start()]*30)
 print(f,tm,part)
 anchors.append([f,tm])
 pos+=n
assert pos==len(words)
anchors.append([1824,math.ceil(a['character_end_times_seconds'][-1]*30)])
assert all(x[1]<y[1] for x,y in zip(anchors,anchors[1:]))
Path('timing.json').write_text(json.dumps(anchors))
