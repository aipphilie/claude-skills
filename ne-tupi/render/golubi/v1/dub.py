from pathlib import Path
import concurrent.futures as cf,subprocess as sp,time
rows=Path('cues.txt').read_text().splitlines()
Path('raw').mkdir(exist_ok=True)
def make(i):
 _,n,t=rows[i].split('|');n=int(n)
 p=Path(f'raw/{i}.mp3')
 if p.exists() and p.stat().st_size>5000:return
 t=t.replace('/',' ').replace('NE VPN','Нэ ви пи эн').replace('И И.','И-и́.').replace('Боинг','Бо́инг')
 for k in range(4):
  try:
   if sp.run(['edge-tts','--text',t,'--voice','ru-RU-DmitryNeural','--rate=+'+str(8+max(n,0)//9)+'%','--pitch='+format(round(n*.21),'+d')+'Hz','--write-media',str(p)+'.tmp'],stderr=sp.DEVNULL,timeout=33).returncode==0:
    Path(str(p)+'.tmp').replace(p);print('ok',i,flush=True);return
  except sp.TimeoutExpired:pass
  time.sleep(1)
 print('failed',i,flush=True)
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(make,range(len(rows))))
