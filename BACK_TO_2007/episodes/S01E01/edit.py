"""Frame edit and local audio post-production for Episode 1."""

from pathlib import Path
import json, math, wave, subprocess
import numpy as np
from prepare_dialogue import viseme
from sound import sound
from acting import scene

ROOT = Path("episodes/S01E01")
W = Path("work/ep")
W.mkdir(exist_ok=True, parents=True)
R = 48000
S = 1600
REST = {
    "lights": 49,
    "missing": 24,
    "loss": 15,
    "days": 18,
    "rumble": 19,
    "keys": 51,
    "salt": 9,
    "photo": 11,
    "mirror": 9,
    "pass": 12,
    "salt2": 12,
}
SPEED = {"Charlie": 1.02, "Liam": 1.115, "George": 0.945, "Brian": 1.0}


def read_take(key, voice, root=ROOT, speed_map=SPEED):
    stem = root / "takes" / key
    speed = speed_map[voice]
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-i",
            str(stem.with_suffix(".mp3")),
            "-ac",
            "1",
            "-ar",
            str(round(R / speed)),
            "-f",
            "f32le",
            "-",
        ]
    )
    a = np.frombuffer(raw, "<f4").copy()
    active = np.where(abs(a) > 0.008)[0]
    start = max(0, active[0] - 4000)
    a = a[start : active[-1] + 5200]
    a[:192] *= np.linspace(0, 1, 192)
    a[-480:] *= np.linspace(1, 0, 480)
    a *= min(0.85 / abs(a).max(), 0.127 / np.sqrt(np.mean(a * a)))
    align = json.loads(stem.with_suffix(".json").read_text())
    marks = {}
    tag = False
    for ch, t in zip(align["characters"], align["character_start_times_seconds"]):
        if ch == "[":
            tag = True
        if not tag and ch != "ь":
            f = round((t / speed - start / R) * 30)
            if f >= 0:
                marks[f] = viseme(ch.lower())
        if ch == "]":
            tag = False
    shapes = []
    shape = "rest"
    for f in range(math.ceil(len(a) / S)):
        shape = marks.get(f, shape)
        level = np.max(abs(a[f * S : (f + 1) * S]))
        shapes.append("rest" if level < 0.012 else shape)
    return a, shapes


def stamp(f):
    m = round(f * 1000 / 30)
    return f"00:{m // 60000:02}:{m // 1000 % 60:02},{m % 1000:03}"


def captions(text, a, b):
    words = text.split()

    def split(words):
        if len(" ".join(words)) <= 22 or len(words) < 2:
            return [" ".join(words)]
        i = min(
            range(1, len(words)),
            key=lambda i: (
                abs(len(" ".join(words[:i])) - len(" ".join(words[i:])))
                - (5 if words[i - 1][-1] in ".,?!" else 0)
            ),
        )
        return [" ".join(words[:i]), " ".join(words[i:])]

    groups = [
        "\n".join(split(chunk.split()))
        for chunk in (split(words) if len(text) > 44 else [text])
    ]
    total = sum(map(len, groups))
    n = 0
    for g in groups:
        yield [
            a + round((b - a) * n / total),
            a + round((b - a) * (n + len(g)) / total),
            g,
        ]
        n += len(g)


def edit():
    takes = []
    shots = []
    subs = []
    cursor = 0
    for row in (ROOT / "script.txt").read_text().splitlines():
        key, who, tag, text = row.split("|")
        if key == "kitchen":
            sound(scene, W)
            with wave.open(str(W / "mix.wav"), "rb") as wav:
                a = (
                    np.frombuffer(wav.readframes(wav.getnframes()), "<i2")
                    .reshape(-1, 2)
                    .mean(axis=1)
                    / 32768
                )
            length = 540
            marks = []
            for line in scene["lines"]:
                subs.extend(
                    captions(line["text"], cursor + line["start"], cursor + line["end"])
                )
        else:
            a, marks = read_take(key, who)
            length = len(marks) + REST.get(key, 6)
            subs.extend(
                captions(text, cursor, cursor + len(marks) + min(4, REST.get(key, 6)))
            )
        takes.append((cursor, a))
        shots.append(dict(id=key, start=cursor, end=cursor + length, mouth=marks))
        cursor += length
    print(cursor, cursor / 30)
    (ROOT / "timeline.json").write_text(json.dumps(shots, ensure_ascii=False, indent=1))
    (W / "subs.json").write_text(json.dumps(subs, ensure_ascii=False))
    (ROOT / "S01E01.srt").write_text(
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

    # Original plucked motif. Leave the hug and the last answer exposed.
    for begin, end, notes, step in [
        ("freeze", "lights", [50, 57, 65, 64, 60, 57, 55, 52], 0.69),
        ("wake", "salt2", [53, 60, 69, 67, 65, 60, 62, 64], 0.81),
        ("deadline", "rumble", [50, 57, 65, 64, 60, 57, 55, 52], 0.72),
        ("rumble", "keys", [38, 45, 46, 45], 0.52),
    ]:
        for j, i in enumerate(range(at(begin, 0), at(end, 0), round(R * step))):
            hz = 440 * 2 ** ((notes[j % len(notes)] - 69) / 12)
            if j % 4 == 0:
                tap(i, hz / 2, step * 5, 0.025)
            if j % 8 != 6:
                tap(i, hz * 2, step * 2.8, 0.019 if j % 4 else 0.035)
    for key in ["evicted", "keys"]:
        for j in range(6):
            tap(at(key, 0.51) + j * 2350, 1400 + 330 * (j % 3), 0.4, 0.046, rough=0.12)
    for key in [
        "box",
        "found",
        "mileage",
        "reply",
        "take",
        "photo",
        "mirror",
        "missing",
        "date",
        "game",
    ]:
        wash(at(key, 0.17), 0.47, 0.014, 12)
        tap(at(key, 0.34), 132, 0.21, 0.05, -160, 0.2)
    for j in range(3):
        tap(at("coins", 0.1 + j * 0.12), 1250 + j * 300, 0.37, 0.056, rough=0.06)
    for j in range(3):
        tap(at("call", 0.04) + j * 3700, 467 + 102 * j, 0.13, 0.033)
    for key in ["lights", "rumble", "truck", "pass"]:
        i = at(key, 0.11)
        wash(i, 2.1, 0.035, 112)
        tap(i, 65, 3, 0.064, 19, 0.028)
    i = at("lights", 0.63)
    for hz in [340, 426]:
        tap(i - 13400, hz, 0.74, 0.08)
    tap(i, 122, 1.3, 0.35, -145, 0.33)
    wash(i, 0.46, 0.12, 6)
    for j in range(21):
        tap(i + int(rng.random() * 21000), rng.integers(1800, 3900), 0.35, 0.032)
    tap(i + 8000, 1680, 3, 0.024)
    for j in range(5):
        tap(at("days", 0) + j * 24000, 785, 0.07, 0.029, rough=0.41)
    tap(at("keys", 0.67), 95, 2.8, 0.17, -20)
    out[-14400:] *= np.linspace(1, 0, 14400)


if __name__ == "__main__":
    edit()
