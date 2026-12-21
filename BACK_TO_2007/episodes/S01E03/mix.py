"""Frame edit and local audio post-production for Episode 3."""

from pathlib import Path
import json, wave
import numpy as np
from edit import read_take, stamp, captions, SPEED


ROOT = Path("episodes/S01E03")
W = Path("work/e3")
W.mkdir(exist_ok=True, parents=True)
R = 48000
S = 1600

rates = {**SPEED, "Chris": 1.14, "Eric": 0.94}
REST = dict(
    prev_loss=3,
    prev_secret=2,
    prev_threat=4,
    bell=0,
    hole=10,
    alone=16,
    lock=9,
    carry=13,
    empty=12,
    missing=13,
    crash=0,
    panic=12,
    gone=17,
    show=18,
    open=10,
    toy=15,
    father=10,
    sorry=9,
    reply=14,
    give=20,
    stop=16,
    cut=15,
    answer=18,
    last=21,
    voice=69,
)


def edit():
    takes = []
    shots = []
    subs = []
    cursor = 0
    for row in (ROOT / "script.txt").read_text().splitlines():
        key, who, tag, text = row.split("|")
        src = (
            ROOT
            if not key.startswith("prev_")
            else ROOT.parent / ("S01E01" if key == "prev_loss" else "S01E02")
        )
        if who != "SFX":
            a, marks = read_take(key.removeprefix("prev_"), who, src, rates)
        else:
            count = 92 if key == "bell" else 20
            a = np.zeros(count * S)
            marks = ["rest"] * count
        if key in ("outside", "panic"):
            a[6200:] += a[:-6200].copy() * 0.27
        if key in ("prev_threat",):
            a = (a - np.convolve(a, np.ones(110) / 110, "same")) * 1.16
        length = len(marks) + REST.get(key, 4)
        if key == "prev_secret":
            subs.extend(
                [
                    [cursor, cursor + 54, "Помнишь наш с тобой\nсекрет?"],
                    [cursor + 54, cursor + 117, "Два коротких,\nодин длинный."],
                    [cursor + 117, cursor + len(marks), "Это я."],
                ]
            )
        elif who != "SFX":
            subs.extend(
                captions(text, cursor, cursor + len(marks) + min(4, REST.get(key, 4)))
            )
        takes.append((cursor, a))
        shots.append(dict(id=key, start=cursor, end=cursor + length, mouth=marks))
        cursor += length
    print(cursor, cursor / 30)
    (ROOT / "timeline.json").write_text(json.dumps(shots, ensure_ascii=False, indent=1))
    (W / "subs.json").write_text(json.dumps(subs, ensure_ascii=False))
    captions_out = sorted(
        subs
        + [
            [x["start"], x["end"], "[Два коротких звонка и один длинный]"]
            for x in shots
            if x["id"] == "bell"
        ]
    )
    (ROOT / "S01E03.srt").write_text(
        "\n".join(
            f"{i}\n{stamp(a)} --> {stamp(b)}\n{t}\n"
            for i, (a, b, t) in enumerate(captions_out, 1)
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
        ("prev_loss", "prev_threat", [50, 57, 65, 64, 60, 57, 55, 52], 0.69),
        ("hush", "outside", [38, 45, 46, 41], 0.62),
        ("name", "man", [53, 60, 64, 69], 0.52),
        ("box", "missing", [38, 45, 50, 53, 52, 45, 46, 41], 0.36),
        ("panic", "show", [40, 47, 51, 46], 0.31),
        ("toy", "reply", [50, 57, 65, 64, 62, 60, 57, 55], 0.83),
        ("keep", "game", [53, 60, 64, 69, 67, 65, 64, 60], 0.58),
        ("game", "stop", [57, 64, 69, 72, 76, 72, 69, 64], 0.19),
        ("hint", "wrong", [38, 45, 50, 46], 0.54),
    ]:
        for j, i in enumerate(range(at(begin, 0), at(end, 0), round(R * step))):
            hz = 440 * 2 ** ((notes[j % len(notes)] - 69) / 12)
            if j % 4 == 0:
                tap(i, hz / 2, step * 5, 0.025)
            if j % 8 != 6:
                tap(i, hz * 2, step * 2.8, 0.019 if j % 4 else 0.035)
    # One mechanical doorbell. Its pitch wavers as the striker vibrates.
    for start, stop in [(8, 15), (22, 29), (39, 65)]:
        u = np.arange((stop - start) * S) / R
        wavelet = 2 * np.pi * 418 * u + 0.53 * np.sin(2 * np.pi * 47 * u)
        ring = (
            np.sin(wavelet)
            + 0.53 * np.sin(2.01 * wavelet)
            + 0.24 * np.sin(3.2 * wavelet)
        )
        i = at("bell", 0) + start * S
        lay(i, 0.069 * ring * np.minimum(1, 200 * u) * np.minimum(1, 150 * (u[-1] - u)))
        tap(i, 172, 0.104, 0.075, -90, 0.23)
        tap(i + len(u), 833, 0.31, 0.054)

    for key in ("prev_threat", "hole", "gone", "fist", "stop", "voice"):
        tap(at(key, 0.18), 80, 1.22, 0.093, -33)
    for k in ["lock", "crash", "father", "open", "cut", "wrong"]:
        tap(at(k, 0.08), 184, 0.28, 0.092, -230, 0.31)
        wash(at(k, 0.07), 0.51, 0.021, 11)
    for k in ("stairs", "back"):
        for j in range(10):
            i = at(k, 0.03 + j * 0.084)
            tap(i, 124 - j % 2 * 34, 0.24, 0.085, -158, 0.33)
            tap(i + 4850, 210, 0.17, 0.027, -110, 0.15)
    for k in ["find", "open", "stop", "hint"]:
        for j in range(3):
            tap(at(k, 0.43) + j * 3270, 1255 + j * 326, 1.17, 0.029)
    for k in ["carry", "missing", "show", "last", "answer"]:
        for f in [0.22, 0.32, 0.72, 0.82]:
            tap(at(k, f), 82, 0.23, 0.087, -172)
    for i in [at("game", 0.1), at("bridge", 0.04), at("hit", 0)]:
        tap(i, 93, 1.9, 0.064, 98, 0.13)
        wash(i, 1.5, 0.015, 37)
    tap(at("bridge", 0.72), 221, 0.53, 0.112, -340, 0.6)
    for h in (47, 73, 109):
        tap(at("voice", 0.52), h, 2.1, 0.089, -6)
    wash(at("voice", 0.5), 2.1, 0.023, 105)
    out[-14400:] *= np.linspace(1, 0, 14400)


if __name__ == "__main__":
    edit()
