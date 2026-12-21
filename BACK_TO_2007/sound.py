"""Synthesized room tone, ceramic resonance, chair scrape, breath, cloth."""

import wave
from pathlib import Path

import numpy as np

from studio import mix

RATE = 48000


def sound(scene, work):
    rng = np.random.default_rng(200711)
    t = np.arange(18 * RATE) / RATE
    phase = 2 * np.pi * t

    def noise(size, length):
        return np.convolve(rng.normal(size=size), np.ones(length) / length**0.5, mode="same")

    # Kettle, mains, room
    a = 0.0017 * noise(len(t), 7) * (0.77 + 0.21 * np.sin(phase * 0.28)) + 0.0008 * np.sin(phase * 100)
    a += 0.00053 * np.sin(phase * 1560 + np.sin(phase * 2.7)) * (1 - 0.96 * np.clip((t - 8) / 4, 0, 1))
    for f, level in [(262, 0.09), (271, 0.022), (407, 0.023)]:
        u = np.arange(RATE) / RATE
        hit = sum(
            np.sin(2 * np.pi * hz * u) * np.exp(-decay * u) * v
            for hz, decay, v in [(1342, 10, 0.64), (3285, 7, 0.35), (3321, 12, 0.37), (5260, 21, 0.14)]
        )
        a[f * 1600 : f * 1600 + RATE] += level * (hit + noise(RATE, 3) * np.exp(-137 * u) * 0.43)
    for f, duration, gain, span in [
        (0, 0.45, 0.008, 20),
        (102, 0.48, 0.012, 21),
        (159, 0.53, 0.01, 11),
        (263, 0.78, 0.024, 12),
        (292, 0.36, 0.011, 9),
        (311, 0.34, 0.007, 18),
        (450, 0.64, 0.03, 24),
        (476, 0.62, 0.021, 16),
        (489, 0.64, 0.032, 25),
        (509, 0.5, 0.009, 10),
    ]:
        n = int(RATE * duration)
        u = np.arange(n) / RATE
        envelope = np.sin(np.pi * u / duration) ** 1.6
        event = noise(n, span) - 0.56 * noise(n, span * 3)
        if f == 450:
            event += (
                2.1
                * np.sin(2 * np.pi * (231 * u + 122 * u * u) + 1.4 * np.sin(125 * u))
                * (0.6 + 0.4 * np.sin(93 * u))
            )
        if f == 263:
            event *= np.exp(-1.9 * u)
        a[f * 1600 : f * 1600 + n] += gain * event * envelope * (0.7 if f in (450, 263) else 0.22)
    a *= np.minimum(1, (18 - t) * 5)
    fx = work / "kitchen.wav"
    with wave.open(str(fx), "wb") as out:
        out.setparams((1, 2, RATE, 0, "NONE", "NONE"))
        out.writeframes((a * 32767).astype("<i2").tobytes())
    tracks = [
        (Path("audio") / line["wav"], line["start"], gain)
        for line, gain in zip(scene["lines"], [3, 4, 2, 3, 3])
    ]
    mix(tracks + [(fx, 0, 1)], work / "mix.wav", scene["frames"])
