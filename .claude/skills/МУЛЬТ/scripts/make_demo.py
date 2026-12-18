#!/usr/bin/env python3
"""Make an original small demonstration scene. Nothing is downloaded."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import struct
import wave

from PIL import Image, ImageDraw


def create_demo(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    mouth_dir = folder / "mouth"
    mouth_dir.mkdir(exist_ok=True)

    bg = Image.new("RGB", (1280, 720), "#162f46")
    pen = ImageDraw.Draw(bg)
    pen.ellipse((970, 80, 1130, 240), fill="#f0c98e")
    pen.rectangle((0, 580, 1280, 720), fill="#213f3e")
    for i, x in enumerate(range(0, 1280, 90)):
        h = 70 + (i * 41) % 230
        pen.rectangle((x, 580 - h, x + 72, 580), fill="#244359")
        for wy in range(600 - h, 560, 35):
            pen.rectangle((x + 12, wy, x + 22, wy + 14), fill="#d5a862")
    bg.save(folder / "background.png")

    hero = Image.new("RGBA", (420, 510), (0, 0, 0, 0))
    draw = ImageDraw.Draw(hero)
    draw.rounded_rectangle((62, 330, 358, 510), radius=75, fill="#d46c54")
    draw.rectangle((184, 304, 236, 355), fill="#f3bb91")
    draw.ellipse((76, 36, 346, 344), fill="#f3bb91")
    draw.ellipse((70, 30, 344, 140), fill="#342e44")
    draw.ellipse((148, 181, 176, 203), fill="#1f2937")
    draw.ellipse((248, 181, 276, 203), fill="#1f2937")
    draw.arc((137, 151, 185, 176), 195, 335, fill="#362c37", width=5)
    draw.arc((239, 151, 287, 176), 195, 335, fill="#362c37", width=5)
    hero.save(folder / "hero_no_mouth.png")

    # Every mouth sprite uses identical dimensions and exactly the same origin.
    for shape in "ABCD":
        mouth = Image.new("RGBA", (92, 63), (0, 0, 0, 0))
        m = ImageDraw.Draw(mouth)
        if shape == "A":
            m.arc((10, 14, 82, 50), 8, 173, fill="#653b3b", width=5)
        elif shape == "B":
            m.ellipse((13, 16, 79, 45), fill="#743840")
            m.line((20, 24, 72, 24), fill="#f2ddd1", width=4)
        elif shape == "C":
            m.ellipse((16, 5, 76, 56), fill="#743840")
            m.ellipse((28, 36, 66, 51), fill="#d57675")
        else:
            m.ellipse((22, 2, 70, 62), fill="#743840")
            m.ellipse((30, 39, 62, 56), fill="#d57675")
        mouth.save(mouth_dir / f"{shape}.png")

    closed = Image.new("RGBA", (220, 57), (0, 0, 0, 0))
    e = ImageDraw.Draw(closed)
    e.rounded_rectangle((27, 4, 190, 45), radius=20, fill="#f3bb91")
    e.arc((40, 13, 80, 35), 0, 180, fill="#543748", width=5)
    e.arc((144, 13, 184, 35), 0, 180, fill="#543748", width=5)
    closed.save(folder / "eyes_closed.png")

    sample_rate = 16000
    seconds = 3.2
    with wave.open(str(folder / "demo_audio.wav"), "wb") as audio:
        audio.setnchannels(1)
        audio.setsampwidth(2)
        audio.setframerate(sample_rate)
        out = bytearray()
        for i in range(round(sample_rate * seconds)):
            t = i / sample_rate
            syllable = int(t / 0.25)
            speaking = syllable % 4 != 3 and 0.4 <= t <= 2.9
            envelope = max(0, min(1, (t % 0.25) / 0.025, (0.25 - (t % 0.25)) / 0.025))
            value = int((11000 if speaking else 0) * envelope * math.sin(t * math.tau * 160))
            out.extend(struct.pack("<h", value))
        audio.writeframes(out)

    scene = {
        "size": [1280, 720],
        "fps": 24,
        "background": "background.png",
        "character": {
            "base": "hero_no_mouth.png",
            "x": 420, "y": 130, "scale": 0.95,
            "mouth": {"x": 163, "y": 261, "sprites": {key: f"mouth/{key}.png" for key in "ABCD"}},
            "eyes": {"closed": "eyes_closed.png", "x": 108, "y": 174,
                     "every_seconds": 2.2, "duration_seconds": 0.14},
        },
        "motion": {"bob_px": 7, "bob_hz": 0.75, "background_pan_px": 18},
    }
    (folder / "scene.json").write_text(json.dumps(scene, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Демо готово: {folder.resolve()}")
    print("Примечание: demo_audio.wav это тестовый звук, а не речь человека.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Создать оригинальные тестовые PNG и WAV")
    parser.add_argument("--output", type=Path, default=Path("demo"))
    create_demo(parser.parse_args().output)
