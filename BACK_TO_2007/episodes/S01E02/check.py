"""Decode both exports and validate the uploaded playback files."""

import subprocess, json, zipfile
from pathlib import Path
from PIL import Image

d = Path("episodes/S01E02")
timeline = json.loads((d / "timeline.json").read_text())
N = timeline[-1]["end"]
assert all(a["end"] == b["start"] for a, b in zip(timeline, timeline[1:]))
prev = 0
for start, end, line in json.loads(Path("work/e2/subs.json").read_text()):
    assert prev <= start < end <= N and line.strip(), line
    prev = end
for pic in ("friends.jpg", "mystery.jpg"):
    with Image.open(d / pic) as img:
        assert img.size == (1080, 1920)
        img.verify()
for file, w in [("S01E02.mp4", 1080), ("mobile.mp4", 540)]:
    path = d / file
    raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)]
    )
    v, a = json.loads(raw)["streams"]
    assert v["codec_name"] == "h264" and v["pix_fmt"] == "yuv420p"
    assert (
        v["width"] == w and v["height"] == w * 16 // 9 and v["avg_frame_rate"] == "30/1"
    )
    assert int(v["nb_frames"]) == N and abs(float(v["duration"]) - N / 30) < 0.001
    assert a["codec_name"] == "aac" and abs(float(a["duration"]) - N / 30) < 0.045
    with path.open("rb") as src:
        assert b"moov" in src.read(96)
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "2",
            "-i",
            str(path),
            "-f",
            "null",
            "-",
        ],
        check=True,
    )
    print(file, N, v["duration"], a["duration"], v["profile"])
archive = Path("work/e2/Reels.zip")
with zipfile.ZipFile(archive, "w") as bundle:
    for name in [
        "S01E02.mp4",
        "mobile.mp4",
        "friends.jpg",
        "mystery.jpg",
        "instagram.txt",
        "S01E02.srt",
    ]:
        bundle.write(d / name, name)
with zipfile.ZipFile(archive) as bundle:
    assert bundle.testzip() is None

# Small download for clients with a size limit per attachment.
with zipfile.ZipFile("work/e2/Phone.zip", "w") as small:
    for name in [
        "mobile.mp4",
        "friends.jpg",
        "mystery.jpg",
        "instagram.txt",
        "S01E02.srt",
    ]:
        small.write(d / name, name)
with zipfile.ZipFile("work/e2/Phone.zip") as small:
    assert small.testzip() is None
