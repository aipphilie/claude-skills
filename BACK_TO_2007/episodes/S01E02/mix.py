"""Frame edit and local audio post-production for Episode 2."""

from pathlib import Path
import json, wave
import numpy as np
from edit import read_take, stamp, captions, SPEED


ROOT = Path("episodes/S01E02")
W = Path("work/e2")
W.mkdir(exist_ok=True, parents=True)
R = 48000
S = 1600

rates = {**SPEED, "Chris": 1.14}
REST = dict(
    silence=19,
    click=15,
    mark=15,
    memory=12,
    face=17,
    pocket=12,
    pay=15,
    echo=20,
    terms=16,
    race=12,
    relief=10,
    second=15,
    date=26,
    reveal=20,
    end=52,
)


def edit():
    takes = []
    shots = []
    subs = []
    cursor = 0
    for row in (ROOT / "script.txt").read_text().splitlines():
        key, who, tag, text = row.split("|")
        a, marks = read_take(key, who, ROOT, rates)
        if key == "echo":
            a[6200:] += a[:-6200].copy() * 0.27
        if key == "radio":
            a = (a - np.convolve(a, np.ones(110) / 110, "same")) * 1.16
        length = len(marks) + REST.get(key, 7)
        subs.extend(captions(text, cursor, cursor + len(marks) + 4))
        takes.append((cursor, a))
        shots.append(dict(id=key, start=cursor, end=cursor + length, mouth=marks))
        cursor += length
    print(cursor, cursor / 30)
    (ROOT / "timeline.json").write_text(json.dumps(shots, ensure_ascii=False, indent=1))
    (W / "subs.json").write_text(json.dumps(subs, ensure_ascii=False))
    (ROOT / "S01E02.srt").write_text(
        "\n".join(
            f"{i}\n{stamp(a)} --> {stamp(b)}\n{t}\n"
            for i, (a, b, t) in enumerate(subs, 1)
        )
    )
    out = np.zeros(cursor * S, dtype=float)
    for f, a in takes:
        out[f * S : f * S + len(a)] += a
    effects(shots, out)
    out = np.tanh(out * 1.63) * 0.87
    with wave.open(str(W / "master.wav"), "wb") as wav:
        wav.setparams((1, 2, R, 0, "NONE", "NONE"))
        wav.writeframes((out * 32767).astype("<i2").tobytes())


def effects(shots, out):
    rng = np.random.default_rng(117)
    d = {s["id"]: s for s in shots}

    def at(key, t):
        shot = d[key]
        return int(S * (shot["start"] + t * (shot["end"] - shot["start"])))

    def lay(i, a):
        n = min(len(a), len(out) - i)
        if n > 0:
            out[i : i + n] += a[:n]

    def tap(i, hz, duration, gain, slide=0, rough=0):
        u = np.arange(int(R * duration)) / R
        v = 2 * np.pi * (hz * u + slide * u * u / 2)
        env = np.minimum(1, u * 190) * np.exp(-4 * u / duration)
        lay(
            i,
            gain
            * env
            * (
                np.sin(v)
                + 0.37 * np.sin(v * 2.002)
                + 0.14 * np.sin(v * 3.01)
                + rough * rng.normal(size=len(u))
            ),
        )

    def wash(i, duration, level, window):
        n = int(R * duration)
        a = np.convolve(rng.normal(size=n), np.ones(window) / window**0.5, "same")
        lay(i, a * np.sin(np.pi * np.arange(n) / n) ** 1.5 * level)

    for begin, end, notes, step in [
        ("theft", "silence", [38, 45, 50, 46], 0.57),
        ("book", "promise", [50, 57, 65, 64, 62, 60, 57, 55], 0.73),
        ("school", "pay", [55, 62, 71, 67, 69, 66, 62, 57], 0.42),
        ("flinch", "terms", [38, 37, 36, 33], 0.88),
        ("race", "home", [55, 62, 71, 67, 69, 67, 62, 57], 0.44),
        ("home", "date", [50, 57, 65, 64, 60, 57, 55, 52], 0.68),
    ]:
        for j, i in enumerate(range(at(begin, 0), at(end, 0), round(R * step))):
            hz = 440 * 2 ** ((notes[j % len(notes)] - 69) / 12)
            if j % 4 == 0:
                tap(i, hz / 2, step * 5, 0.025)
            if j % 8 != 6:
                tap(i, hz * 2, step * 2.8, 0.019 if j % 4 else 0.035)
    wash(0, 1.4, 0.037, 145)
    for j, (a, b) in enumerate([(697, 1209), (770, 1336), (852, 1477), (697, 1477)]):
        for hz in (a, b):
            tap(at("dial", 0.26 + j * 0.097), hz, 0.17, 0.029)
    for key, t in [
        ("line", 0.01),
        ("click", 0.6),
        ("book", 0.29),
        ("pay", 0.18),
        ("second", 0.4),
    ]:
        tap(at(key, t), 260, 0.13, 0.075, -70, 0.5)
        tap(at(key, t) + 1400, 180, 0.16, 0.046, -80, 0.3)
    for key in [
        "book",
        "mark",
        "pocket",
        "deal",
        "pay",
        "proof",
        "test",
        "paper",
        "second",
        "reveal",
    ]:
        wash(at(key, 0.18), 0.53, 0.025, 9)
    for j in range(16):
        tap(at("memory", 0.12 + j * 0.031), 1290 + 35 * (j % 4), 0.096, 0.026, 50, 0.33)
    for j in range(6):
        tap(at("school", 0.025 + j * 0.035), 876 + 416 * (j % 2), 0.52, 0.027, 0, 0.1)
    for j in range(4):
        tap(at("count", 0.18 + j * 0.043), 1380 + j * 158, 0.38, 0.035, 0, 0.14)
    for k in ["flinch", "terms", "date", "reveal"]:
        for x in [0.2, 0.32, 0.75, 0.87]:
            tap(at(k, x), 75, 0.24, 0.097, -150)
    for hz in (54, 81, 109):
        tap(at("end", 0.63), hz, 2, 0.085, -5)
    out[-14400:] *= np.linspace(1, 0, 14400)


if __name__ == "__main__":
    edit()
