"""Check the deliverable and speech tracks after building."""

import json
import subprocess
import wave
from math import dist
from pathlib import Path

from acting import scene, speech
from studio import Dialogue, animate, reach
from subtitles import stamp

video = Path("out/ACTING_18s.mp4")
probe = subprocess.check_output(
    ["ffprobe", "-v", "error", "-count_frames", "-show_streams", "-of", "json", str(video)]
)
picture, audio = json.loads(probe)["streams"]
assert (picture["width"], picture["height"]) == (1080, 1920)
assert picture["codec_name"] == "h264" and picture["pix_fmt"] == "yuv420p"
assert picture["avg_frame_rate"] == "30/1" and int(picture["nb_read_frames"]) == 540
assert audio["codec_name"] == "aac" and audio["sample_rate"] == "48000"
assert float(picture["duration"]) == float(audio["duration"]) == 18

assert [speech(f) for f in [306, 309, 314, 323]] == ["MBP", "A", "MBP", "rest"]
assert all(speech(f) == "rest" for f in range(180, 300))
srt = Path("out/ACTING_18s.srt").read_text()
for line in scene["lines"]:
    assert stamp(line["start"]) + " --> " + stamp(line["end"]) in srt
    track = Dialogue(Path("audio") / line["wav"], line["start"])
    assert track.ends[-1] <= (line["end"] - line["start"]) * 1600
    with wave.open(str(track.stem.with_suffix(".wav")), "rb") as wav:
        assert track.rate == wav.getframerate()
        assert track.ends[-1] == wav.getnframes()
    assert track.mouth(track.start - 1) == track.mouth(540) == "rest"
    assert track.cues[0]["start"] == 0
    assert all(prev["end"] == cur["start"] for prev, cur in zip(track.cues, track.cues[1:]))
    assert any(track.mouth(f) in ("O", "A", "E") for f in range(track.start, line["end"]))
for target in ((0, 0), (10, 0), (75, 12), (200, 190)):
    elbow, wrist = reach((0, 0), target, 65, 50)
    assert abs(dist(elbow, wrist) - 50) < 1e-5
    assert abs(dist((0, 0), elbow) - 65) < 1e-5
    assert abs(dist((0, 0), wrist) - min(115, max(15, dist((0, 0), target)))) < 1e-5
assert animate(2, [(0, 0), (2, 1), (2, 5), (4, 7)]) == 5
print("OK: 540 decoded frames, H.264 + AAC, 18 s, five cue sheets, IK and cuts")
