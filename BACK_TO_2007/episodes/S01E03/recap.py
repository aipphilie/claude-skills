"""Run from BACK_TO_2007 with PYTHONPATH=.:episodes/S01E01:episodes/S01E02."""

from pathlib import Path
import wave
import numpy as np
import acting, direct, stage
from edit import read_take
from props import text, box, NAVY, GOLD, IVORY
from studio import render

ROOT = Path("episodes/S01E03")
W = Path("work/e3")
W.mkdir(parents=True, exist_ok=True)
S = 1600
N = 299
score = np.zeros(N * S)
mouth = {}


def line(at, root, key, who, offset=0):
    a, m = read_take(key, who, root)
    a = a[offset * S :]
    a[:320] *= np.linspace(0, 1, 320)
    score[at * S : at * S + len(a)] += a
    mouth[key] = m[offset:]


line(0, direct.ROOT, "loss", "Charlie")
line(94, stage.ROOT, "date", "George")
line(147, stage.ROOT, "reveal", "Charlie", 59)
line(199, stage.ROOT, "end", "George")


def hit(frame, hz, duration, gain, slide=0):
    t = np.arange(int(duration * 48000)) / 48000
    phase = 2 * np.pi * (hz * t + 0.5 * slide * t * t)
    score[frame * S : frame * S + len(t)] += (
        gain
        * np.minimum(1, t * 250)
        * np.exp(-4 * t / duration)
        * (np.sin(phase) + 0.37 * np.sin(phase * 2.005))
    )


for frame, hz in [(0, 196), (18, 293.66), (33, 392), (53, 369.99), (70, 246.94)]:
    hit(frame, hz, 1.16, 0.046)
hit(82, 51, 0.9, 0.08, 36)
for n in [134, 140, 180, 186]:
    hit(n, 79, 0.21, 0.1, -110)
hit(263, 106, 0.84, 0.18, -67)
hit(263, 570, 0.11, 0.064, -340)
score = np.tanh(score * 1.63) * 0.87
score[-4800:] *= np.linspace(1, 0, 4800)


def draw(c, n):
    if n < 33:
        direct.compose(c, "loss", n, n / 50, "rest")
    elif n < 82:
        acting.draw(c, 463 + n - 33)
    elif n < 110:
        direct.road(c, (n - 82) / 28, True)
    elif n < 135:
        stage.compose(
            c,
            "date",
            n - 94,
            (n - 94) / 66,
            mouth["date"][n - 94] if n - 94 < len(mouth["date"]) else "rest",
        )
    elif n < 210:
        stage.slips(c, "reveal", (n - 135) / 75)
    elif n < 263:
        stage.compose(c, "end", n - 199, (n - 199) / 147, mouth["end"][n - 199])
    else:
        stage.slips(c, "end", (n - 263) / 36)
    if n < 82:
        box(c, 198, 177, 684, 80, NAVY, 17)
        text(c, "В ПРОШЛЫХ СЕРИЯХ", 540, 235, 50, GOLD)
    elif n >= 135 and n < 199:
        text(c, "СЕГОДНЯ 12 НОЯБРЯ", 540, 296, 52, GOLD, 12)
    for a, b, lines in [
        (0, 81, ["Я похоронил отца", "восемнадцать лет назад."]),
        (94, 136, ["Ты на дату посмотри."]),
        (147, 192, ["Следующее воскресенье."]),
        (199, 258, ["Я ещё никуда не ездил,", "сынок."]),
        (261, 294, ["А груз уже сдал."]),
    ]:
        if a <= n < b:
            for j, s in enumerate(lines):
                text(
                    c,
                    s,
                    513,
                    1470 - (len(lines) - 1 - j) * 76,
                    59,
                    IVORY if j == 0 else GOLD,
                    12,
                )
    if n >= 292:
        c.drawColor((int(255 * ((n - 292) / 6)) << 24) | 0x101424)


if __name__ == "__main__":
    with wave.open(str(W / "score.wav"), "wb") as w:
        w.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        w.writeframes((score * 32767).astype("<i2").tobytes())
    render(
        draw,
        W / "score.wav",
        ROOT / "recap.mp4",
        N,
        "В прошлых сериях · Я вернулся в 2007-й · ElevenLabs",
        2,
    )
