import re,json
from pathlib import Path
import numpy as np
pauses=[(26.22,.34),(47.08,.34),(55.0,.32)]
def edit(t):return t+sum(d for a,d in pauses if t>a)
def stamp(t):
 n=round(t*1000)
 return f'00:{n//60000:02}:{n//1000%60:02},{n%1000:03}'
a=json.loads(Path('align.json').read_text())
s=''.join(a['characters'])
orig=[l.split('|') for l in Path('../v1/cues.txt').read_text().splitlines()]
rows=orig[:6]+orig[30:]+orig[11:30]
def norm(c):return c.lower().replace('ё','е')
letters=[i for i in range(len(s)) if s[i].isalpha() and not s[i].isascii()]
ptr=0
old=[];new=[]
for t,_,caption in rows:
 text=caption.replace('NE VPN','Нэ Ви-Пи-Эн')
 want=norm(''.join(i for i in text if i.isalpha()))
 got=norm(''.join(s[i] for i in letters[ptr:ptr+len(want)]))
 assert want==got,(want,got)
 sec=a['character_start_times_seconds'][letters[ptr]]
 old.append(float(t));new.append(round(edit(sec)-.06,3) if ptr else 0)
 ptr+=len(want)
assert ptr==len(letters)
old.append(62);new.append(60)
def timing(t):return float(np.interp(t,old,new))
if __name__=='__main__':
 Path('time.json').write_text(json.dumps(list(zip(new,old))))
 blocks=[]
 for i,(_,_,text) in enumerate(rows):
  end=timing({11:23.98,23:47.39,27:57.19,29:61.68}.get(i,old[i+1]))
  blocks.append(f'{i+1}\n{stamp(new[i])} --> {stamp(end)}\n'+text.replace('/','\n'))
 Path('Golubi-v4.srt').write_text('\n\n'.join(blocks)+'\n')
