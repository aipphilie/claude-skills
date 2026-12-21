from pathlib import Path
import numpy as np, json, wave
from edit import read_take, stamp, SPEED

root = Path("episodes/S01E04")
w = Path("work/e4")
w.mkdir(parents=True, exist_ok=True)
R = 48000
rates = {**SPEED, "Chris": 1.14, "Will": 1, "Alice": 0.98}
pause = dict(
    hundred=2,
    voice=5,
    call=7,
    mom=27,
    yday=25,
    windows=9,
    lot=17,
    home=17,
    age=7,
    cash=20,
    price=9,
    deal=13,
    profit=12,
    seller=23,
    number=14,
    mine=19,
    **{"return": 13},
    tell=14,
    sun=10,
    paid=8,
    truck=12,
    bike=15,
    doubt=29,
    trust=17,
    point=14,
    help=22,
    sit=12,
    line=26,
    boy=40,
    which=58,
)
length = dict(turn=49, empty=64, cross=62, dial=142)
parts = {
    "windows": ["ходили."],
    "age": ["пятнадцать.", "седьмой,"],
    "job": ["работу,"],
    "cash": ["рублей."],
    "orders": ["игры."],
    "profit": ["восемьдесят."],
    "number": ["семнадцать..."],
    "mine": ["я."],
    "sun": ["сказал,"],
    "paid": ["сотку."],
    "write": ["записал."],
    "truck": ["проехала."],
    "trust": ["верю."],
    "dad": ["заплатили,"],
    "boy": ["звонил."],
}


def build(alt=False):
    rows = [s.split("|") for s in (root / "script.txt").read_text().splitlines()]
    if alt:
        rows.insert(11, rows.pop(0))
    cursor = 0
    shots = []
    subs = []
    audio = []
    for key, who, tag, line in rows:
        source = {"hundred": "S01E02", "voice": "S01E03"}.get(key, "S01E04")
        if who == "SFX":
            a = np.zeros(length[key] * 1600)
            mouth = ["rest"] * length[key]
        else:
            a, mouth = read_take(key, who, root.parent / source, rates)
            if who == "Alice":
                a = (a - np.convolve(a, np.ones(100) / 100, "same")) * 0.97
            if key in ["mom", "dad"]:
                mouth[:3] = ["MBP"] * 3
                mouth[3:5] = ["A", "A"]
                mouth[5:7] = ["MBP", "MBP"]
            if key == "help":
                obj = json.loads((root / "takes/help.json").read_text())
                for i, letter in enumerate(obj["characters"]):
                    if letter in "пм":
                        j = round(
                            obj["character_start_times_seconds"][i] * 30 / rates[who]
                        )
                        if j < len(mouth) - 2:
                            mouth[j : j + 2] = ["MBP"] * 2
            pieces = line
            for token in parts.get(key, []):
                pieces = pieces.replace(token + " ", token + "|")
            u = 0
            for phrase in pieces.split("|"):
                words = phrase.split()
                if len(phrase) > 23:
                    b = min(
                        range(1, len(words)),
                        key=lambda i: (
                            abs(len(" ".join(words[:i])) - len(phrase) / 2)
                            - (4 if words[i - 1][-1] in ".,?!" else 0)
                        ),
                    )
                    phrase = " ".join(words[:b]) + "\n" + " ".join(words[b:])
                v = u + len(phrase)
                subs.append(
                    [
                        cursor
                        + round(u * len(mouth) / len(line))
                        + (3 if key == "which" else 0),
                        cursor + round(v * len(mouth) / len(line)),
                        phrase,
                    ]
                )
                u = v + 1
        audio.append((cursor, a))
        end = cursor + len(mouth) + (0 if who == "SFX" else pause.get(key, 6))
        shots.append(
            dict(
                id=key,
                source=source,
                start=cursor,
                end=end,
                mouth=mouth + ["rest"] * (end - cursor - len(mouth)),
            )
        )
        cursor = end
    out = np.zeros(cursor * 1600)
    for f, a in audio:
        out[f * 1600 : f * 1600 + len(a)] += a
    effects(out, shots)
    prefix = "B" if alt else "A"
    (w / (prefix + ".json")).write_text(json.dumps([shots, subs], ensure_ascii=False))
    if not alt:
        (root / "timeline.json").write_text(
            json.dumps(shots, ensure_ascii=False, indent=1)
        )
        (root / "S01E04.srt").write_text(
            "\n".join(
                f"{i}\n{stamp(a)} --> {stamp(b)}\n{s}\n"
                for i, (a, b, s) in enumerate(subs, 1)
            )
        )
        print(
            [(s["id"], s["start"], round(s["start"] / 30, 2)) for s in shots],
            cursor,
            cursor / 30,
        )
    with wave.open(str(w / (prefix + ".wav")), "wb") as f:
        f.setparams((2, 2, R, 0, "NONE", "NONE"))
        f.writeframes(
            np.repeat((np.tanh(out * 1.63) * 0.638 * 32767).astype("<i2"), 2).tobytes()
        )


def effects(out, shots):
    rng = np.random.default_rng(117)
    d = {s["id"]: s for s in shots}

    def at(key, t):
        shot = d[key]
        return int(1600 * (shot["start"] + t * (shot["end"] - shot["start"])))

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

    for start, end, notes, step in [
        ("voice", "home", [50, 57, 65, 64, 60, 57, 52, 48], 0.61),
        ("home", "turn", [53, 60, 62, 69, 65, 60, 57, 64], 0.4),
        ("number", "return", [38, 45, 46, 41], 0.54),
        ("empty", "doubt", [45, 52, 53, 60, 59, 52, 48, 47], 0.48),
        ("trust", "dial", [50, 57, 65, 64, 60, 57, 55, 52], 0.67),
    ]:
        for j, i in enumerate(range(at(start, 0), at(end, 0), int(R * step))):
            hz = 440 * 2 ** ((notes[j % len(notes)] - 69) / 12)
            if j % 4 == 0:
                tap(i, hz / 2, step * 4, 0.032)
            tap(i, hz * 2, step * 2.7, 0.029 if j % 4 == 0 else 0.019)
    for k, t in [
        ("hundred", 0.5),
        ("cash", 0.8),
        ("turn", 0.13),
        ("return", 0.56),
        ("point", 0.35),
        ("dial", 0),
        ("dad", 0),
        ("write", 0.25),
    ]:
        wash(at(k, t), 0.47, 0.037, 5)
        wash(at(k, t) + 8500, 0.19, 0.035, 3)
    for k, t in [
        ("call", 0),
        ("home", 0.84),
        ("deal", 0.62),
        ("tell", 0.17),
        ("sit", 0.26),
        ("dial", 0.1),
        ("line", 0),
    ]:
        tap(at(k, t), 212, 0.31, 0.095, -290, 0.27)
    for k in ["cash", "empty"]:
        for j in range(4):
            tap(at(k, 0.08 + j * 0.1), 1210 + j * 206, 0.29, 0.042, -50, 0.2)
    for k in ("turn", "doubt", "paid", "mine"):
        tap(at(k, 0.41), 80, 1.3, 0.085, -31)
    for i in [
        at("job", 0) - 13000,
        at("deal", 0.22),
        at("tell", 0.21),
        at("sit", 0.22),
        at("cross", 0.45),
        at("truck", 0.2),
    ]:
        wash(i, 0.69, 0.059, 54)
    for i in range(at("job", 0), at("turn", 0.26), R * 2):
        wash(i, 2.1, 0.009, 30)
    for j, (a, b) in enumerate(
        [(697, 1336), (770, 1336), (852, 1209), (852, 1336), (941, 1336)]
    ):
        i = at("dial", 0.12 + j * 0.132)
        tap(i, a, 0.25, 0.034)
        tap(i, b, 0.25, 0.031)
        tap(i, 152, 0.11, 0.08, -109, 0.27)
    tap(at("dial", 0.81), 425, 0.74, 0.032)
    wash(at("line", 0), (at("which", 0.43) - at("line", 0)) / R, 0.004, 6)
    out[-17000:] *= np.linspace(1, 0, 17000)


if __name__ == "__main__":
    build()
    build(True)
