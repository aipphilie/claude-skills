"""Conform saved ElevenLabs takes to the 30 fps kitchen timeline. No API calls."""

import itertools
import json
import subprocess
import wave
from pathlib import Path

import numpy as np

AUDIO = Path("audio")
RATE = 48000
# clip, playback ratio, leading trim, end trim, removed pause (seconds)
TAKES = [
    ("Georgev31", 0.945, 0.045, 1.68, None),
    ("Georgev32", 0.955, 0.10, 1.61, None),
    ("Charliev33", 1, 0.10, 3.12, (1.34, 1.98)),
    ("Liamv34", 1.115, 0.01, 3.68, None),
    ("Georgev35", 0.95, 0.04, 1.92, None),
]
# The automatic alignment includes the acting tags and a silent hesitation.
# Frame offsets measured from the start of the conformed teen take.
TEEN = [
    (0, "MBP"),
    (4, "A"),
    (12, "MBP"),
    (16, "rest"),
    (31, "A"),
    (41, "rest"),
    (58, "MBP"),
    (61, "O"),
    (64, "SH"),
    (66, "C"),
    (68, "A"),
    (71, "C"),
    (73, "E"),
    (76, "MBP"),
    (78, "A"),
    (83, "MBP"),
    (85, "C"),
    (87, "E"),
    (89, "MBP"),
    (91, "U"),
    (96, "rest"),
]


def viseme(ch):
    for group, shape in [
        ("мбп", "MBP"),
        ("ая", "A"),
        ("о", "O"),
        ("ую", "U"),
        ("еёэиы", "E"),
        ("фв", "FV"),
        ("шщчж", "SH"),
        ("л", "L"),
    ]:
        if ch in group:
            return shape
    return "C" if ch.isalpha() else "rest"


def conform(n, line, edit):
    clip, ratio, start, end, cut = edit
    stem = AUDIO / "eleven" / clip
    data = json.loads(stem.with_suffix(".json").read_text())
    samples = subprocess.check_output(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-i",
            str(stem.with_suffix(".mp3")),
            "-ar",
            str(round(RATE / ratio)),
            "-ac",
            "1",
            "-f",
            "f32le",
            "-",
        ]
    )

    def pos(t):
        return round(t * RATE / ratio)

    a = np.frombuffer(samples, "<f4").copy()
    if cut:
        l, r = map(pos, cut)
        a[l - 240 : l] *= np.linspace(1, 0, 240)
        a[r : r + 240] *= np.linspace(0, 1, 240)
        a = np.concatenate((a[pos(start) : l], a[r : pos(end)]))
    else:
        a = a[pos(start) : pos(end)]
    a[:192] *= np.linspace(0, 1, 192)
    a[-384:] *= np.linspace(1, 0, 384)
    a *= min(0.82 / abs(a).max(), 0.113 / np.sqrt(np.mean(a * a)))
    assert len(a) <= (line["end"] - line["start"]) * 1600
    cues = {0: ("rest", "")}
    tag = False
    for ch, t in zip(data["characters"], data["character_start_times_seconds"]):
        if ch == "[":
            tag = True
        if not tag and ch != "ь":
            if cut:
                t -= max(0, min(t, cut[1]) - cut[0])
            sample = pos(t - start)
            if 0 <= sample < len(a):
                cues[sample] = (viseme(ch.lower()), ch)
        if ch == "]":
            tag = False
    if n == 4:
        cues = {frame * 1600: (shape, "") for frame, shape in TEEN}
    keys = sorted(cues) + [len(a)]
    track = [
        {"start": p, "end": q, "mouth": cues[p][0], "phone": cues[p][1]}
        for p, q in itertools.pairwise(keys)
    ]
    dest = AUDIO / line["wav"]
    with wave.open(str(dest), "wb") as out:
        out.setparams((1, 2, RATE, 0, "NONE", "NONE"))
        out.writeframes((a * 32767).astype("<i2").tobytes())
    dest.with_suffix(".json").write_text(
        json.dumps({"text": line["text"], "rate": RATE, "cues": track}, ensure_ascii=False, indent=2)
    )
    print(clip, len(a) / RATE, round(20 * np.log10(abs(a).max()), 2))


if __name__ == "__main__":
    lines = json.loads(Path("test/scene.json").read_text())["lines"]
    for i, (line, take) in enumerate(zip(lines, TAKES, strict=True), 1):
        conform(i, line, take)
