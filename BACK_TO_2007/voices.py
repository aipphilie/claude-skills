"""Optional regeneration only. Keep recorded WAV + cues together."""

import json
import subprocess
import wave
from pathlib import Path

import numpy as np

from speech import load_voice, record

lines = json.loads(Path("test/scene.json").read_text())["lines"]
father = load_voice()
son = load_voice("denis")
for n, line in enumerate(lines, 1):
    voice = son if n in [3, 4] else father
    output = Path("audio") / line["wav"]
    pitch = [0.90, 0.90, 0.98, 1.15, 0.90][n - 1]
    chunks = ["Пап, а можно я тебя обниму?", "А можно я тебя обниму?"] if n == 4 else [line["text"]]
    samples = []
    marks = []
    for j, text in enumerate(chunks):
        stem = Path(".build") / f"line{n}_{j}"
        if n == 4 and j == 0:
            track = record(voice, text, stem, 1.19)
        else:
            track = record(voice, text, stem, [1.52, 1.37, 1.28, 1.48, 1.53][n - 1])
        rate = round(track["rate"] * pitch)
        raw = subprocess.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-i",
                str(stem.with_suffix(".wav")),
                "-af",
                f"asetrate={rate},aresample=48000",
                "-f",
                "s16le",
                "-",
            ]
        )
        a = np.frombuffer(raw, "<i2").astype(float)
        cues = track["cues"][1:-2]
        if n == 4 and j == 0:
            cues = cues[:4]
        start = max(0, round(cues[0]["start"] * 48000 / rate) - 2700)
        end = min(len(a), round(cues[-1]["end"] * 48000 / rate) + 5200)
        a = a[start:end]
        a[:720] *= np.linspace(0, 1, 720)
        a[-2700:] *= np.linspace(1, 0, 2700)
        origin = len(samples)
        samples.extend(a)
        for cue in cues:
            pos = origin + round(cue["start"] * 48000 / rate) - start
            shape = cue["mouth"]
            if cue["phone"] == "y":
                shape = "E"
            if cue["phone"] == "ə":
                shape = "A"
            marks.append((pos, shape, cue["phone"]))
        marks.append((len(samples) - 3500, "rest", ""))
        if j == 0 and n == 4:
            samples.extend([0] * round(0.48 * 48000))
    limit = (line["end"] - line["start"]) * 1600
    scale = min(1, limit / len(samples))
    data = np.interp(np.arange(round(len(samples) * scale)) / scale, np.arange(len(samples)), samples)
    data *= 26500 / np.max(abs(data))
    with wave.open(str(output), "wb") as out:
        out.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        out.writeframes(data.astype("<i2").tobytes())
    seq = [(0, "rest", "")] + [(round(p * scale), m, h) for p, m, h in marks]
    cues = [
        {"start": p, "end": q, "mouth": m, "phone": h}
        for (p, m, h), (q, _, _) in zip(seq, seq[1:] + [(len(data), "", "")])
        if p < q
    ]
    output.with_suffix(".json").write_text(
        json.dumps({"text": line["text"], "rate": 48000, "cues": cues}, ensure_ascii=False, indent=2)
    )
    print(
        n,
        round(len(data) / 1600, 1),
        round(scale, 3),
        " ".join(str(line["start"] + round(v["start"] / 1600)) + v["phone"] for v in cues),
    )
