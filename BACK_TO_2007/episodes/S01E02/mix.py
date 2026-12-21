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

rates = {**SPEED, "Chris": 1.14, "Eric": 0.94}
REST = dict(
    silence=19,
    hold=26,
    again=18,
    concern=10,
    snap=11,
    startle=8,
    joke=16,
    lie=23,
    threat=28,
    secret=28,
    bell=0,
    window2=31,
    caller=12,
    prev_keys=2,
    prev_pass=2,
    prev_loss=10,
    mark=15,
    memory=12,
    face=17,
    pocket=12,
    pay=15,
    echo=6,
    terms=16,
    race=12,
    relief=10,
    second=15,
    date=26,
    reveal=20,
    end=25,
)


def edit():
    takes = []
    shots = []
    subs = []
    cursor = 0
    for row in (ROOT / "script.txt").read_text().splitlines():
        key, who, tag, text = row.split("|")
        src = ROOT if not key.startswith("prev_") else ROOT.parent / "S01E01"
        if who != "SFX":
            a, marks = read_take(key.removeprefix("prev_"), who, src, rates)
        else:
            count = 146 if key == "bell" else 45
            a = np.zeros(count * S)
            marks = ["rest"] * count
        if key == "echo":
            a[6200:] += a[:-6200].copy() * 0.27
        if key in ("radio", "caller", "threat"):
            a = (a - np.convolve(a, np.ones(110) / 110, "same")) * 1.16
        length = len(marks) + REST.get(key, 4)
        if key == "secret":
            subs.extend(
                [
                    [cursor, cursor + 54, "Помнишь наш с тобой\nсекрет?"],
                    [cursor + 54, cursor + 117, "Два коротких,\nодин длинный."],
                    [cursor + 117, cursor + 146, "Это я."],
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
    # The picture already displays this rhythm. Include it in standalone captions too.
    door = shots[-1]
    captions_out = subs.copy()
    if door["id"] == "bell":
        start = door["start"]
        captions_out.extend(
            [
                [start + 8, start + 39, "[Два коротких звонка в дверь]"],
                [start + 39, start + 69, "[Один длинный]"],
            ]
        )
    (ROOT / "S01E02.srt").write_text(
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
        ("prev_loss", "prev_pass", [55, 62, 69, 67], 0.72),
        ("prev_pass", "radio", [38, 45, 50, 46], 0.57),
        ("book", "beg", [50, 57, 65, 64, 62, 60, 57, 55], 0.73),
        ("school", "pay", [55, 62, 71, 67, 69, 66, 62, 57], 0.42),
        ("again", "secret", [50, 57, 65, 64], 0.71),
        ("race", "joke", [55, 62, 71, 67, 69, 67, 62, 57], 0.44),
        ("note", "mirror", [52, 59, 64, 67, 66, 59], 0.7),
        ("mirror", "date", [50, 57, 65, 64, 60, 57, 55, 52], 0.68),
    ]:
        for j, i in enumerate(range(at(begin, 0), at(end, 0), round(R * step))):
            hz = 440 * 2 ** ((notes[j % len(notes)] - 69) / 12)
            if j % 4 == 0:
                tap(i, hz / 2, step * 5, 0.025)
            if j % 8 != 6:
                tap(i, hz * 2, step * 2.8, 0.019 if j % 4 else 0.035)
    wash(at("prev_pass", 0.1), 1.4, 0.037, 145)
    for j, (a, b) in enumerate([(697, 1209), (770, 1336), (852, 1477), (697, 1477)]):
        for hz in (a, b):
            tap(at("dial", 0.06 + j * 0.17), hz, 0.17, 0.029)
    for key, t in [
        ("line", 0.01),
        ("hold", 0.62),
        ("book", 0.29),
        ("pay", 0.18),
        ("second", 0.4),
    ]:
        tap(at(key, t), 260, 0.13, 0.075, -70, 0.5)
        tap(at(key, t) + 1400, 180, 0.16, 0.046, -80, 0.3)
    for key in [
        "book",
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
    for k in ["echo", "terms", "date", "reveal", "lie"]:
        for x in [0.2, 0.32, 0.75, 0.87]:
            tap(at(k, x), 75, 0.24, 0.097, -150)
    for hz in (54, 81, 109):
        tap(at("end", 0.63), hz, 2, 0.085, -5)
    for j in range(5):
        tap(at("prev_keys", 0.55) + j * 2350, 1400 + j * 206, 0.32, 0.034, rough=0.16)
    for k in ("book", "snap", "joke", "end"):
        tap(at(k, 0.08), 85, 1.15, 0.095, -29)
    for j in range(2):
        for h in (420, 450):
            tap(at("hold", 0.65 + j * 0.17), h, 0.18, 0.036)
    for j in range(14):
        tap(at("window2", 0.65) + j * 3610, 890 + 410 * (j % 2), 0.2, 0.049, 12, 0.06)
    tap(at("hello", 0), 256, 0.12, 0.08, -43, 0.61)
    wash(at("caller", 0), 6, 0.005, 3)
    for h in (39, 58, 87):
        tap(at("threat", 0.56), h, 2.1, 0.12, -7)
    wash(at("threat", 0.48), 2.3, 0.026, 112)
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
    for offset in (0, 13, 30):
        tap(at("secret", 0.393) + offset * S, 310, 0.11, 0.042, -125, 0.34)
    tap(at("bell", 0.69), 55, 1.5, 0.15, -9)
    wash(at("bell", 0.66), 1.48, 0.02, 114)
    out[-14400:] *= np.linspace(1, 0, 14400)


if __name__ == "__main__":
    edit()
