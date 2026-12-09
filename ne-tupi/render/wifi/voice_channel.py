"""Generate one cached channel narration and map its alignment to edit cues."""
import base64
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.request import Request, urlopen

work = Path(os.environ["WIFI_WORK"])
rows = [line.split("|") for line in Path(__file__).with_name("scenes.txt").read_text().splitlines()]
text = " ".join(line for _, _, line in rows)
cache = work / "eleven.json"
if not cache.exists():
    voice = "hU3rD0Yk7DoiYULTX1pD"
    req = Request(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps",
                  data=json.dumps({"model_id":"eleven_v4","text":text}).encode(),
                  headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"],"Content-Type":"application/json"})
    with urlopen(req, timeout=110) as response:
        cache.write_bytes(response.read())
result = json.loads(cache.read_text())
(work/"voice.mp3").write_bytes(base64.b64decode(result["audio_base64"],validate=True))
alignment = result["alignment"]
spoken = "".join(alignment["characters"])
cursor = 0
timeline = []
for mode,title,line in rows:
    offset=spoken.index(line,cursor)
    words=[[m.group(),alignment["character_start_times_seconds"][offset+m.start()],
            alignment["character_end_times_seconds"][offset+m.end()-1]] for m in re.finditer(r"\S+",line)]
    timeline.append(dict(mode=mode,title=title,at=words[0][1],end=words[-1][2],words=words))
    cursor=offset+len(line)
(work/"timeline.json").write_text(json.dumps(timeline,ensure_ascii=False))
subprocess.run(["ffmpeg","-v","error","-y","-i",str(work/"voice.mp3"),str(work/"voice.wav")],check=True)
print("Speech ends at",timeline[-1]["end"])
