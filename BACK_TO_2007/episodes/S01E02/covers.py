"""Square-safe portraits and type for 9:16 Reels covers."""

import skia
from PIL import Image
from stage import ROOT, actor, setting, table, joint
from props import text, box, GOLD, IVORY, NAVY, truck


def tint(c, y, yy, colors):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y), (0, yy)], colors))
    c.drawRect(skia.Rect.MakeWH(1080, 1920), p)


def cover(k):
    surface = skia.Surface(1080, 1920)
    c = surface.getCanvas()
    if k == "friends":
        setting(c, 5, 0.5)
        actor(c, "friend", "food", 28, 0.7, "rest", "bun", 2.02, 782, 957)
        actor(c, "hero", "face", 21, 0.78, "rest", "game", 2.11, 277, 1013)
        table(c, 1610)
        title = "ВТОРОЙ ШАНС?"
        subtitle = "Я ВЕРНУЛСЯ В 2007-Й"
        size = 110
        tint(c, 216, 780, [0xFF2A1D29, 0xE75A2B2B, 0x001E212B])
    else:
        setting(c, 7, 0.5)
        actor(c, "father", "silence", 23, 0.36, "O", "phone", 2.41, 477, 982)
        with joint(c, 478, 1588, 0, 1.04):
            truck(c, 28, True)
        title = "ВТОРОЙ КЛЮЧ"
        subtitle = "Я ВЕРНУЛСЯ В 2007-Й"
        size = 111
        tint(c, 198, 771, [0xFF101932, 0xE1212842, 0x00122A33])
    tint(c, 1550, 1880, [0x0017263A, 0xFF12192A])
    text(c, subtitle, 540, 365, 65, IVORY, 9)
    text(c, title, 540, 512, size, GOLD, 13)
    box(c, 388, 563, 304, 78, "b13b29", 21, 6, NAVY)
    text(c, "СЕРИЯ 2", 540, 619, 48)
    img = Image.fromarray(
        surface.makeImageSnapshot().toarray(
            colorType=skia.ColorType.kRGBA_8888_ColorType
        )
    ).convert("RGB")
    img.save(ROOT / (k + ".jpg"), quality=96, subsampling=0)
    return img.resize((324, 576), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    out = Image.new("RGB", (648, 576))
    for i, k in enumerate(("mystery", "friends")):
        out.paste(cover(k), (324 * i, 0))
    out.save("work/e2/covers.png")
