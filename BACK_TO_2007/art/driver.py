"""Two independent clue inserts, left hand as viewed from the back."""

from pathlib import Path

import skia

from drawing import Pen
from studio import joint


def hand(c, wheel):
    s = Pen(c).shape
    skin = "f1b387"
    contour = "M-87 254 L-81 101 Q-150 19 -143 -57 Q-143 -87 -113 -89 Q-105 -121 -73 -112 L-76 -179 C-76 -233 -13 -236 -12 -186 L-9 -105 L-2 -193 C3 -237 64 -227 62 -181 L58 -2 L91 -42 C126 -72 162 -38 135 -4 L96 64 Q82 97 70 111 L75 232Z"
    if wheel:
        contour = contour.replace(
            "L-76 -179 C-76 -233 -13 -236 -12 -186 L-9 -105 L-2 -193 C3 -237 64 -227 62 -181 L58 -2 L91 -42 C126 -72 162 -38 135 -4 L96 64",
            "L-76 -152 Q-64 -188 -24 -179 Q-9 -174 -9 -146 L-9 -105 L-2 -162 Q2 -199 44 -186 Q67 -180 63 -144 L58 -2 L87 -41 Q125 -65 128 -28 L96 64",
        )
    s(contour, skin, 10)
    s(
        "M-115 -88 Q-94 -96 -82 -79 M-73 -112 L-71 -74 M-11 -105 L-8 -63 M58 -2 Q32 33 37 63",
        w=6,
        ink="9c5740",
    )
    s("M-82 115 Q-26 139 70 111 L71 160 L-82 179Z", "d78a64", 0)
    s("M-130 144 Q-16 165 114 139 L158 443 L-182 443Z", "555344", 11)
    s("M-143 134 L118 130 L126 205 L-151 213Z", "414234", 10)
    s("M-121 194 L98 185", w=4, ink="989077")
    if wheel:
        s("M-66 -131 Q-46 -142 -19 -135 M9 -144 Q30 -156 55 -139", w=5, ink="ad6849")
    else:
        for x in (-45, 30):
            with joint(c, x, -185):
                s("M-14 3 Q-17 -23 0 -21 Q17 -20 14 4 Q3 13 -14 3Z", "fcd1b1", 4, "b77556")


def insert(wheel):
    surface = skia.Surface(1080, 1080)
    c = surface.getCanvas()
    s, o = Pen(c).shape, Pen(c).oval
    if wheel:
        c.clear(0xFF9BAFBB)
        s("M0 316 L200 276 L370 323 L582 273 L1079 297 L1080 790 L0 800Z", "617485", 0)
        s("M0 520 Q540 370 1080 520 L1080 1080 L0 1080Z", "303b4b", 12)
        for x in (420, 830):
            o(x, 802, 179, 179, "182231", 15)
            o(x, 802, 151, 151, "273243", 6, "eda84d")
            with joint(c, x, 802):
                for i in range(-110, 119, 20):
                    with joint(c, 0, 0, i):
                        s("M0 -137 L0 -115", w=8, ink="efb85e")
                s("M0 0 L-82 -79", w=9, ink="e96743")
                o(0, 0, 17, 17, "eab05c")
        o(656, 873, 586, 586, None, 137)
        o(656, 873, 586, 586, None, 107, "393539")
        o(656, 873, 586, 586, None, 9, "635352")
        with joint(c, 376, 519, -27, 1.52):
            hand(c, True)
    else:
        c.clear(0xFF46515D)
        s("M-20 142 L1120 615 L1120 1150 L-20 1150Z", "303946", 0)
        for y in range(510, 1160, 104):
            s(f"M-20 {y} L1120 {y + 420}", w=10, ink="414958")
        with joint(c, 635, 450, 13):
            s("M-260 -337 L289 -337 L289 397 L-260 397Z", "151c29", 0)
            s("M-270 -375 L276 -375 L276 375 L-270 375Z", "2c6555", 11)
            s("M-265 -358 L270 -358 L270 358 L-265 358Z", "ead5ab", 7)
            s("M-270 -381 L260 -381 L260 340 L-270 340Z", "428773", 10)
            s("M-234 -374 L-234 336", w=7, ink="245049")
            s("M-134 -267 L164 -267 L164 -94 L-134 -94Z", "fff1cd", 6)
            for y in [-214, -180, -146]:
                s(f"M-110 {y} L142 {y}", w=4, ink="9a8967")
            s(
                "M-94 -188 Q-68 -214 -71 -180 L-47 -199 Q-21 -170 -13 -195 L5 -185 L24 -204 Q40 -177 79 -199",
                w=5,
                ink="424c60",
            )
        with joint(c, 420, 677, 23, 1.45):
            hand(c, False)
    surface.makeImageSnapshot().save(
        "art/driver/" + ("wheel" if wheel else "notebook") + ".png", skia.kPNG
    )


if __name__ == "__main__":
    Path("art/driver").mkdir(exist_ok=True)
    for wheel in (False, True):
        insert(wheel)
