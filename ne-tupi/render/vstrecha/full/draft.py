from piper_tts import PiperVoice,SynthesisConfig
import wave,sys,json
from pathlib import Path
import numpy as np
model=PiperVoice.load(sys.argv[1])
rate=22050
all_audio=[];cuts=[0]
for i,text in enumerate(Path('script.txt').read_text().splitlines()):
 cfg=SynthesisConfig(length_scale=1.02,noise_scale=.5,noise_w_scale=.333)
 raw=np.concatenate([x.audio_int16_array for x in model.synthesize(text,syn_config=cfg)])
 nz=np.where(abs(raw)>180)[0]
 raw=raw[max(0,nz[0]-800):nz[-1]+1800]
 pause={2:.46,3:.41,8:.34,9:.32,13:.54,14:.55,17:.43,18:.65}.get(i,.22)
 count=round((len(raw)/rate+pause)*30)
 all_audio.append(np.pad(raw,(0,count*735-len(raw))))
 cuts.append(cuts[-1]+count)
 print(i,round(count/30,2),round(cuts[-1]/30,2),flush=True)
with wave.open('draft.wav','wb') as w:
 w.setparams((1,2,rate,0,'NONE','NONE'));w.writeframes(np.concatenate(all_audio).tobytes())
Path('cuts.json').write_text(json.dumps(cuts))
