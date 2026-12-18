"""Cache the channel voice and keep word timing aligned to each scene."""
import base64
import concurrent.futures
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.request import Request, urlopen

HERE=Path(__file__).parent
WORK=Path(os.environ["VIRAL_WORK"])
EPISODES=json.loads((HERE/"episodes.json").read_text())

def record(episode):
    scratch=WORK/episode["id"]
    scratch.mkdir(parents=True,exist_ok=True)
    lines=[scene[1] for scene in episode["scenes"]]
    request_text="\n".join(lines)
    cache=scratch/"take.json"
    if not cache.exists():
        url="https://api.elevenlabs.io/v1/text-to-speech/hU3rD0Yk7DoiYULTX1pD/with-timestamps"
        request=Request(url,data=json.dumps({"model_id":"eleven_v4","text":request_text}).encode(),
                        headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"],"Content-Type":"application/json"})
        with urlopen(request,timeout=140) as response:
            cache.write_bytes(response.read())
    take=json.loads(cache.read_text())
    (scratch/"voice.mp3").write_bytes(base64.b64decode(take["audio_base64"]))
    alignment=take["alignment"]
    spoken="".join(alignment["characters"])
    starts=alignment["character_start_times_seconds"]
    ends=alignment["character_end_times_seconds"]
    cursor=0
    cut=[]
    for title,line in episode["scenes"]:
        start=spoken.index(line,cursor)
        cursor=start+len(line)
        words=[[m.group(),starts[start+m.start()],ends[start+m.end()-1]] for m in re.finditer(r"\S+",line)]
        cut.append({"title":title,"at":words[0][1],"words":words})
    (scratch/"timing.json").write_text(json.dumps(cut,ensure_ascii=False))
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(scratch/"voice.mp3"),"-ac","1","-ar","48000",str(scratch/"voice.wav")],check=True)
    print(episode["id"],cut[-1]["words"][-1][2],flush=True)

if __name__=="__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(record,EPISODES))
