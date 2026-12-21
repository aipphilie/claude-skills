"""Square-safe portraits and type for 9:16 Reels covers."""

import skia
from PIL import Image
from stage import ROOT, actor, setting, table, joint, exterior, hall, linear
from props import text, box, GOLD, IVORY, NAVY


def tint(c, y, yy, colors):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y), (0, yy)], colors))
    c.drawRect(skia.Rect.MakeWH(1080, 1920), p)


def cover(k):
    surface = skia.Surface(1080, 1920)
    c = surface.getCanvas()
    if k == "friends":
        setting(c, 5, 0.5)
        actor(c, "friend", "startle", 23, 0.29, "rest", "money", 2.02, 782, 957)
        actor(c, "hero", "snap", 21, 0.36, "A", "hand", 2.11, 277, 1013)
        table(c, 1610)
        title = "МЫ ЖЕ ДРУЗЬЯ"
        subtitle = "Я ВЕРНУЛСЯ В 2007-Й"
        size = 110
        tint(c, 216, 780, [0xFF2A1D29, 0xE75A2B2B, 0x001E212B])
    elif k == "door":
        c.drawImageRect(hall, skia.Rect.MakeLTRB(-156, -15, 1250, 1980), linear)
        tint(c, 160, 950, [0xFF0B1429, 0x871B243E, 0x002C2D46])
        actor(c, "father", "concern", 26, 0.44, "rest", "", 2.43, 764, 1069)
        actor(c, "hero", "threat", 20, 0.34, "O", "", 2.32, 266, 1310)
        title = "КТО ЗА ДВЕРЬЮ?"
        subtitle = "Я ВЕРНУЛСЯ В 2007-Й"
        size = 97
        for x, w in [(368, 65), (456, 65), (544, 166)]:
            box(c, x, 694, w, 24, GOLD, 12, 5, NAVY)
    else:
        setting(c, 7, 0.5)
        with joint(c, 1080, -85, 0, -1, 1.05):
            exterior(c, 0.93, 21)
        with joint(c, 540, 1245, 0, 1.0, pivot=(540, 960)):
            actor(c, "hero", "threat", 25, 0.24, "O", "phone", 2.52, 361, 1050)
        title = "ВТОРОЙ КЛЮЧ"
        subtitle = "Я ВЕРНУЛСЯ В 2007-Й"
        size = 111
        tint(c, 198, 710, [0xFF101932, 0xE1212842, 0x00122A33])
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
    out = Image.new("RGB", (972, 576))
    for i, k in enumerate(("mystery", "door", "friends")):
        out.paste(cover(k), (324 * i, 0))
    out.save("work/e2/covers.png")
