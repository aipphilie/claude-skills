"""Vector props. The same truck, notebook and keys recur across shots."""

from functools import lru_cache
import skia
from drawing import INK, Pen, paint
from studio import joint

IVORY = "fff1ce"
NAVY = "192436"
GOLD = "ffbf4e"
SKIN = "fdc18b"


@lru_cache(None)
def font(size):
    return skia.Font(
        skia.Typeface.MakeFromName("DejaVu Sans", skia.FontStyle.Bold()), size
    )


def text(c, label, x, y, size, color=IVORY, width=0, ink=NAVY):
    f = font(size)
    left = x - f.measureText(label) / 2
    if width:
        c.drawString(label, left, y, f, paint(ink, width))
    c.drawString(label, left, y, f, paint(color))


def box(c, x, y, w, h, fill, r=0, b=0, ink=INK):
    rect = skia.Rect.MakeXYWH(x, y, w, h)
    c.drawRoundRect(rect, r, r, paint(fill))
    if b:
        c.drawRoundRect(rect, r, r, paint(ink, b))


def badge(c, label):
    w = font(42).measureText(label) + 66
    box(c, 74, 193, w, 80, NAVY, 18)
    box(c, 74, 193, 12, 80, GOLD, 6)
    text(c, label, 74 + w / 2, 249, 42)


def salt(c):
    s, o = Pen(c).shape, Pen(c).oval
    s("M-29 -48 L27 -48 L42 47 Q0 57 -41 47Z", "add7d9", 5)
    s("M-27 4 Q0 -11 29 -15 L34 39 Q0 46 -34 39Z", "fff8dc", 0)
    s("M-30 -44 Q-37 -86 0 -89 Q38 -87 30 -44Z", "ae4f37", 5)
    for x in (-17, 0, 17):
        o(x, -69, 4, 4, INK)
    s("M-21 -31 L-25 -5", w=6, ink="fff9ed")


def keyring(c, theta):
    s, o = Pen(c).shape, Pen(c).oval
    o(0, 0, 33, 35, None, 12, INK)
    o(0, 0, 33, 35, None, 6, "ccd5cf")
    for i, angle in enumerate([theta + 23, theta * 0.57 - 31, theta - 3]):
        with joint(c, 0, 28, angle):
            s(
                "M-9 43 C-55 14 -16 -12 0 -10 C42 -9 36 36 10 43 L10 100 L32 100 L32 112 L20 112 L20 125 L34 125 L34 142 L-9 142Z",
                ["ada289", "d0d6cf", "efac48"][i],
                5,
            )
            o(0, 10, 9, 7, INK)
            s("M0 49 L0 131", w=3, ink="fff7cf")


def grip(c, x, y, angle, obj, skin=SKIN):
    with joint(c, x, y, angle):
        s = Pen(c).shape
        s("M-33 10 Q-51 -34 -19 -44 L18 -45 Q42 -38 33 11 Q10 41 -33 10Z", skin, 6)
        obj()
        s("M-26 13 Q-53 -20 -21 -33 Q-4 -46 7 -33 Q13 -21 -9 -15 L-5 8", skin, 5)
        for i in range(3):
            with joint(c, 21, -24 + 16 * i, 4, 1 - i * 0.09, 1):
                s("M23 3 Q19 -14 -11 -9 C-23 -7 -21 7 -9 9 Q17 17 23 3Z", skin, 4)


def notebook(c, opened=False, t=0):
    s = Pen(c).shape
    if not opened:
        box(c, -152, -194, 304, 400, "23534b", 11, 9)
        box(c, -143, -184, 287, 374, "e9d8b7", 4, 4)
        box(c, -152, -202, 286, 381, "478374", 7, 8)
        s("M-124 -196 L-124 172", w=5, ink="1b5649")
        box(c, -82, -120, 176, 97, "fff0cd", 4, 4)
        text(c, "РЕЙСЫ", 6, -73, 29, NAVY)
        text(c, "2007", 6, -39, 23, "804734")
        s("M85 163 L125 127 L128 162Z", "779077", 0)
        return
    box(c, -263, -314, 526, 628, "30584a", 11, 9)
    box(c, -247, -302, 490, 598, "ffedc8", 5, 4)
    for j in range(14):
        y = -192 + j * 34
        s(f"M-242 {y} L239 {y}", w=1.6, ink="a9b8ae")
    text(c, "НОЯБРЬ  2007", 0, -232, 34, "424858")
    for x in [-90, 72]:
        s(f"M{x} -190 L{x} 251", w=2, ink="b68e78")
    for j, (day, km, fuel) in enumerate(
        [
            ("03 СБ", "224", "68 л"),
            ("04 ВС", "—", "?"),
            ("07 СР", "182", "54 л"),
            ("10 СБ", "216", "65 л"),
            ("11 ВС", "—", "?"),
        ]
    ):
        y = -138 + j * 78
        for x, label in zip([-168, -8, 158], [day, km, fuel]):
            with joint(c, x, y, -3):
                text(
                    c,
                    label,
                    0,
                    0,
                    43 if label == "?" else 30,
                    "ad3a28" if label == "?" else "354961",
                )
        if fuel == "?":
            a = min(1, max(0, t * 3 - (0 if j == 1 else 1.4)))
            if a > 0:
                c.drawArc(
                    skia.Rect.MakeXYWH(112, y - 49, 92, 68),
                    -144,
                    354 * a,
                    False,
                    paint("b83725", 5),
                )


def watch(c):
    s, o = Pen(c).shape, Pen(c).oval
    box(c, -52, -123, 104, 235, "583d32", 14, 7)
    for y in [-98, 93]:
        s(f"M-42 {y} L42 {y}", w=4, ink="c5935e")
    o(0, 0, 90, 90, "c5afa1", 8)
    o(0, 0, 76, 76, NAVY, 5)
    for i in range(12):
        with joint(c, 0, 0, i * 30):
            s("M0 -55 L0 -68", w=5, ink=IVORY)
    for angle, length in [(248.5, 39), (102, 57)]:
        with joint(c, 0, 0, angle):
            s(f"M0 0 L0 {-length}", w=7, ink=IVORY)
    o(0, 0, 7, 7, GOLD)
    s("M-37 -63 L-19 -41 L-26 -34 L-8 -21 M-19 -41 L-2 -46", w=2, ink="bdcfd5")


def truck(c, spin, photo=False):
    s, o = Pen(c).shape, Pen(c).oval
    o(0, 160, 543, 43, "4b4851")
    box(c, -490, 47, 930, 63, "2c3041", 12, 10)
    s("M-532 -215 L111 -215 L90 41 L-483 41Z", "527981", 10)
    for i in range(6):
        x = -474 + i * 95
        s(f"M{x} -185 L{x + 16} 9", w=14, ink="37545b")
        s(f"M{x + 7} -185 L{x + 23} 9", w=4, ink="81a3a2")
    box(c, -537, -227, 660, 30, "8ea59b", 4, 8)
    s(
        "M126 81 L128 -194 Q133 -264 189 -267 L348 -267 Q380 -266 393 -224 L426 -78 L505 -53 L529 74Z",
        "648e82",
        11,
    )
    s("M156 -107 L161 -217 Q164 -232 190 -233 L340 -233 L373 -111Z", "283949", 8)
    if photo:
        o(264, -168, 49, 61, "514449")
        s("M218 -169 Q206 -240 261 -239 Q320 -239 321 -177 L219 -165Z", INK, 5)
        s("M193 -110 Q205 -148 265 -146 Q320 -146 353 -112Z", "34333b", 4)
    s("M162 -119 L225 -224 L258 -223 L194 -119Z", "90adb1", 0)
    s("M156 -88 L156 53 L321 53 L373 -90Z", None, 5)
    box(c, 178, -71, 48, 13, INK, 5)
    box(c, 361, -226, 49, 98, NAVY, 12, 6)
    box(c, 371, -216, 29, 76, "a3bab0", 6)
    box(c, 434, -33, 77, 43, "ffe4a3", 6, 6)
    box(c, 458, 58, 87, 28, "4a5860", 6, 7)
    for x in (-340, -150, 353):
        o(x, 78, 87, 87, "282738", 9)
        o(x, 78, 55, 55, "81898a", 7)
        with joint(c, x, 78, spin):
            for j in range(6):
                with joint(c, 0, 0, j * 60):
                    o(0, 36, 6, 6, "343844")
        o(x, 78, 19, 19, "535561", 5)
    box(c, -204, -150, 259, 107, "325564", 5, 5)
    text(c, "117", -75, -64, 91, "fff0cf")


def print_photo(c):
    box(c, -408, -265, 816, 530, "fff0ca", 6, 6)
    box(c, -383, -242, 766, 446, "839092")
    with joint(c, -45, 15, 0, 0.62):
        truck(c, 0, True)
    # Indistinct reflection. The print never identifies a face.
    with joint(c, 224, -51, -7):
        box(c, -78, -128, 156, 253, "282531", 26, 6)
        box(c, -65, -118, 130, 227, "706764", 21)
        Pen(c).oval(5, -61, 34, 41, "3a3232")
        Pen(c).shape("M-55 83 L-51 8 Q0 -57 52 6 L54 83Z", "47383b", 0)
        for j in range(3):
            with joint(c, 2, 52, j * 14 - 17):
                box(c, -30, -44, 50, 78, "a4ab79", 3, 3)
                Pen(c).oval(-6, -3, 13, 16, "727d5f")
        for side in [-1, 1]:
            Pen(c).oval(39 * side, 42, 21, 29, "c3906d", 4)


def disc(c):
    box(c, -130, -161, 260, 322, "101c31", 9, 8)
    box(c, -118, -147, 236, 295, "315775", 3)
    s = Pen(c).shape
    for i in range(6):
        y = i * 34 - 34
        s(f"M-113 {y} L113 {y - 60}", w=10, ink="5c9ca3")
    s("M-111 58 L-78 3 L33 -13 L69 14 L111 22 L104 64 L-103 91Z", "cb4930", 6)
    s("M-60 12 L24 -3 L51 15 L-76 35Z", NAVY, 4)
    for x in [-66, 71]:
        Pen(c).oval(x, 65 - x * 0.12, 21, 22, NAVY, 4)
    text(c, "ТУРБО", 0, -71, 52, GOLD, 8)
    text(c, "PC   /   CD-ROM", 0, 133, 20)
