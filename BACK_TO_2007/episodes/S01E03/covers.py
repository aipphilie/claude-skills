"""Square-safe portraits and type for 9:16 Reels covers."""

import skia
from PIL import Image
from episode import ROOT, actor, joint, door, landing, car, gleam, carton
from props import text, box, GOLD, IVORY, NAVY


def tint(c, y, yy, colors):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y), (0, yy)], colors))
    c.drawRect(skia.Rect.MakeWH(1080, 1920), p)


def cover(k):
    surface = skia.Surface(1080, 1920)
    c = surface.getCanvas()
    if k == "friends":
        landing(c, 0.5)
        actor(c, "friend", "again", 23, 0.46, "rest", "", 2.26, 803, 1031)
        actor(c, "hero", "home", 24, 0.25, "rest", "", 2.34, 261, 1100)
        with joint(c, 549, 1443, -9, 1.08):
            car(c, 0)
            gleam(c, 151, -12, 0.24)
        title = "ЛЁХ, ПРОСТИ"
        size = 118
        tint(c, 216, 780, [0xFF2A1D29, 0xD75A2B2B, 0x001E212B])
    elif k == "door":
        door(c)
        tint(c, 160, 950, [0xFF0B1429, 0x871B243E, 0x002C2D46])
        actor(c, "father", "concern", 26, 0.44, "rest", "", 2.54, 793, 1092)
        actor(c, "hero", "threat", 20, 0.34, "O", "phone", 2.23, 239, 1420)
        title = "КТО ЗВОНИЛ?"
        size = 113
        for x, w in [(368, 65), (456, 65), (544, 166)]:
            box(c, x, 694, w, 24, GOLD, 12, 5, NAVY)
    else:
        with joint(c, 767, 868, 0, 1.14, pivot=(540, 960)):
            carton(c, 0.17, True)
        actor(c, "hero", "threat", 28, 0.79, "O", "", 2.84, 354, 1310)
        title = "ГАЛОЧКА"
        size = 137
        tint(c, 198, 710, [0xFF101932, 0xE1212842, 0x00122A33])
    subtitle = "Я ВЕРНУЛСЯ В 2007-Й"
    tint(c, 1550, 1880, [0x0017263A, 0xFF12192A])
    text(c, subtitle, 540, 365, 65, IVORY, 9)
    text(c, title, 540, 512, size, GOLD, 13)
    box(c, 388, 563, 304, 78, "b13b29", 21, 6, NAVY)
    text(c, "СЕРИЯ 3", 540, 619, 48)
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
    out.save("work/e3/covers.png")
