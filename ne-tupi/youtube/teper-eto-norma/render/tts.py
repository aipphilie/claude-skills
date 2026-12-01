"""Озвучивает главы выбранным голосом и сохраняет тайминги."""
import base64
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.request import Request, urlopen

WORK = Path(os.environ['NETUPI_WORK'])
SCRIPT = Path(__file__).resolve().parent.parent / 'ozvuchka-v1.txt'
VOICE = 'hU3rD0Yk7DoiYULTX1pD'
URL = f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128'


def tts(job):
    i, block = job
    title, text = block.strip().split('\n',1)
    mp3 = WORK / 'zvuk' / f'ch{i:02d}.mp3'
    timings = mp3.with_suffix('.json')
    if mp3.is_file() and timings.is_file():
        return
    payload = json.dumps({'text': text.strip(), 'model_id': 'eleven_v4'}, ensure_ascii=False).encode()
    req = Request(URL, data=payload, headers={
        'xi-api-key': os.environ['ELEVENLABS_API_KEY'], 'Content-Type': 'application/json'
    })
    try:
        with urlopen(req, timeout=150) as response:
            data = json.load(response)
    except HTTPError as exc:
        raise RuntimeError(f'Глава {i+1}, ElevenLabs HTTP {exc.code}') from None
    mp3.write_bytes(base64.b64decode(data['audio_base64'], validate=True))
    timings.write_text(json.dumps(data['alignment'], ensure_ascii=False))
    print(title, data['alignment']['character_end_times_seconds'][-1], flush=True)


if __name__ == '__main__':
    (WORK/'zvuk').mkdir(parents=True,exist_ok=True)
    chapters = re.split(r'\n(?=\[)', SCRIPT.read_text().strip())
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(tts, enumerate(chapters)))
