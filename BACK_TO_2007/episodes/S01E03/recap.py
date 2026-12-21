"""Export exactly the recap portion of the current episode."""

import json
from pathlib import Path
import subprocess

d = Path(__file__).parent
shots = json.loads((d / "timeline.json").read_text())
end = next(s["start"] for s in shots if s["id"] == "hush")
subprocess.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        d / "S01E03.mp4",
        "-t",
        str(end / 30),
        "-threads",
        "2",
        "-preset",
        "veryfast",
        "-crf",
        "19",
        "-c:v",
        "libx264",
        "-c:a",
        "aac",
        "-b:a",
        "160k",
        "-movflags",
        "+faststart",
        d / "recap.mp4",
    ],
    check=True,
)
count = subprocess.check_output(
    [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v",
        "-show_entries",
        "stream=nb_frames",
        "-of",
        "csv=p=0",
        d / "recap.mp4",
    ]
)
assert int(count) == end
