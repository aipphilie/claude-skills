"""Reels artwork composed from the same layered cast and props as the film."""

import skia
from PIL import Image
from direct import ROOT, bg, pose, acting, joint
from props import text, box, truck, IVORY, GOLD, NAVY


def shade(c, y, y2, colors):
    shader = skia.GradientShader.MakeLinear([(0, y), (0, y2)], colors)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 1080, 1920), skia.Paint(Shader=shader))


def cover(variant):
    frame = skia.Surface(1080, 1920)
    c = frame.getCanvas()
    if variant == "family":
        bg(c, 4)
        with joint(c, 530, 1180, 0, 1.27, pivot=(550, 828)):
            acting.draw(c, 503)
        shade(c, 260, 850, [0xFF251D2B, 0xDE4C2832, 0x00512F25])
        shade(c, 1380, 1830, [0x0038202A, 0xFF291C2A])
        text(c, "Я ВЕРНУЛСЯ", 540, 481, 127, IVORY, 12)
        text(c, "В 2007-Й", 540, 654, 174, GOLD, 14)
        text(c, "93 ДНЯ", 540, 1594, 87, IVORY, 11)
    else:
        bg(c, 3)
        shade(c, 325, 1080, [0xFF101733, 0xDA13223F, 0x62234460])
        pose(c, "hero", "loss", 20, 0.36, "rest", "", 2.24, 523, 982)
        with joint(c, 493, 1524, 0, 1.14):
            truck(c, 40, True)
        shade(c, 1500, 1860, [0x00142032, 0xFF10172A])
        text(c, "93 ДНЯ", 540, 533, 217, GOLD, 12)
        text(c, "ЧТОБЫ СПАСТИ ПАПУ", 540, 636, 78, IVORY, 10)
    box(c, 398, 270, 284, 82, "ae382c", 21, 5, NAVY)
    text(c, "СЕРИЯ 1", 540, 328, 47)
    img = Image.fromarray(
        frame.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    ).convert("RGB")
    img.save(ROOT / f"{variant}.jpg", quality=96, subsampling=0)
    return img.resize((324, 576), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    proof = Image.new("RGB", (648, 576))
    for j, key in enumerate(["family", "mystery"]):
        proof.paste(cover(key), (324 * j, 0))
    proof.save("work/ep/covers.png")
