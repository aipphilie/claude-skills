"""Озвучка рилса и пословные тайминги."""
import base64
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

work = Path(os.environ["NETUPI_WORK"])
work.mkdir(parents=True, exist_ok=True)
voice = "hU3rD0Yk7DoiYULTX1pD"
url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128"
if not ((work / "voice.mp3").is_file() and (work / "align2.json").is_file()):
    payload = json.dumps({
        "model_id": "eleven_v4",
        "text": Path(__file__).with_name("ozvuchka.txt").read_text().strip(),
    }).encode()
    request = Request(url, data=payload, headers={
        "xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json",
    })
    with urlopen(request, timeout=100) as response:
        result = json.load(response)
    (work / "voice.mp3").write_bytes(base64.b64decode(result["audio_base64"], validate=True))
    (work / "align2.json").write_text(json.dumps(result["alignment"], ensure_ascii=False))
