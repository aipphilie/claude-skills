"""Verify the low-bandwidth copy and produce a download for clients without a player."""

import json
import subprocess
from pathlib import Path
from zipfile import ZipFile

video = Path("out/ACTING_mobile.mp4")
probe = subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(video)])
picture, audio = json.loads(probe)["streams"]
assert (picture["width"], picture["height"]) == (540, 960)
assert "Baseline" in picture["profile"] and picture["codec_name"] == "h264"
assert picture["nb_frames"] == "540" and float(picture["duration"]) == 18
assert audio["codec_name"] == "aac" and float(audio["duration"]) == 18
data = video.read_bytes()
assert 0 < data.index(b"moov") < data.index(b"mdat")
subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(video), "-f", "null", "-"], check=True)
with ZipFile("work/ACTING_download.zip", "w") as archive:
    for item in (video, Path("out/ACTING_18s.mp4"), Path("out/ACTING_18s.srt")):
        archive.write(item, item.name)
print("OK: mobile H.264 Baseline + AAC, fast start, full decode")
