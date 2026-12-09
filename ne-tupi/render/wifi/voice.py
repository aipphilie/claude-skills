"""Generate a local scratch narration and its edit decision list."""
import json
import os
import re
import wave
from pathlib import Path

import numpy as np
from piper import PiperVoice, SynthesisConfig

here = Path(__file__).parent
work = Path(os.environ["WIFI_WORK"])
voice = PiperVoice.load(os.environ["PIPER_MODEL"])
rate = voice.config.sample_rate
rate_scale = float(os.getenv("VOICE_LENGTH", ".91"))
audio = []
timeline = []
clock = .07
for row in (here / "scenes.txt").read_text().splitlines():
    mode, title, line = row.split("|")
    signal = np.concatenate([c.audio_float_array for c in voice.synthesize(line, SynthesisConfig(length_scale=rate_scale))])
    loud = np.nonzero(np.abs(signal) > .015)[0]
    signal = signal[max(0,loud[0]-400):loud[-1]+800]
    duration = len(signal)/rate
    words = re.findall(r'\S+', line)
    weights = np.array([max(2,len(w.strip(".,?!"))) + 1 for w in words], dtype=float)
    ends = np.cumsum(weights / weights.sum() * duration)
    timing = [[w,clock+a,clock+b] for w,a,b in zip(words,[0,*ends[:-1]],ends)]
    timeline.append(dict(mode=mode,title=title,at=clock,end=clock+duration,words=timing))
    silence = .19 if mode!="end" else 1.15
    audio.extend([signal, np.zeros(round(silence*rate))])
    clock += duration + silence
with wave.open(str(work/"voice.wav"),"wb") as stream:
    stream.setparams((1,2,rate,0,"NONE",""))
    stream.writeframes((np.clip(np.concatenate([np.zeros(round(.07*rate)),*audio]),-1,1)*30000).astype("<i2").tobytes())
(work/"timeline.json").write_text(json.dumps(timeline,ensure_ascii=False))
print(clock)
