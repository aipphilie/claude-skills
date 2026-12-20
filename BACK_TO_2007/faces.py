"""Hand-traced head contours in the original panel coordinate systems."""

import json
from pathlib import Path

from drawing import INK, Pen
from studio import joint

P = json.loads(Path("art/palette.json").read_text())
hair = {name: Path(f"art/{name}/2007/hair.path").read_text() for name in ("hero", "father")}


def eye(c, x, y, side, turn, look, lid, brow, slope, dad, wet):
    s, o = Pen(c).shape, Pen(c).oval
    far = max(0, side * turn)
    with joint(c, x, y, 0, 1 - 0.23 * far, 1):
        height = round(39 * (1 - lid), 2)
        bottom = round(38 * (1 - lid) ** 0.62, 2)
        if height > 3:
            d = f"M-37 0 C-37 {-height * 1.35} 37 {-height * 1.35} 37 0 C37 {bottom * 1.35} -37 {bottom * 1.35} -37 0Z"
            mask = s(d, "fffcf4", 0)
            c.save()
            c.clipPath(mask, doAntiAlias=True)
            a, b = look
            o(a, b, 24, 26, P["iris"])
            o(a + 2, b, 16, 17, P["pupil"])
            o(a + 10, b - 10, 6, 6, "ffffff")
            if wet:
                with joint(c, 0, bottom - 4, 0, 1, wet):
                    s("M-34 -3 Q-19 -9 -6 -5 Q9 -2 29 -6 L28 14 L-34 11Z", "bbdce0", 0)
                    s("M-15 -4 Q-10 -6 -3 -5", w=2, ink="ffffff")
            c.restore()
            s(d, w=6.4)
        else:
            s("M-35 -4 Q-5 14 35 -5", w=6)
        with joint(c, 0, -55 - brow, side * slope, side, 1):
            if dad:
                s("M-31 -6 Q2 -17 32 12", w=13)
            elif side > 0:
                s("M-31 6 Q-19 0 -3 -5 L1 8 L-30 17Z M7 -8 Q21 -13 35 6 Q27 2 11 4Z", INK, 2)
            else:
                s("M-31 4 Q10 -12 35 5 Q6 -2 -29 15Z", INK, 3)


def lips(c, kind, smile, dad):
    s = Pen(c).shape
    with joint(c, 0, 0, 0, 0.83 if dad else 1, 0.78 if dad else 1):
        if kind in ("rest", "MBP"):
            s(f"M-28 1 Q2 {4 + smile} 31 {-smile * 0.55}", w=7 if kind == "MBP" else 6)
            if smile > 6:
                s(f"M28 {-smile * 0.55 - 3} L34 {-smile * 0.55 + 3}", w=4)
            return
        w, h = {
            "A": (25, 19),
            "E": (31, 11),
            "U": (11, 14),
            "O": (16, 18),
            "FV": (23, 7),
            "L": (24, 14),
            "SH": (15, 9),
            "C": (21, 8),
            "breath": (12, 6),
        }[kind]
        with joint(c, 0, 2, 0, w / 26, h / 18):
            curve = round(smile * 0.55)
            mask = s(
                f"M-26 {-curve} C-17 -21 16 -21 26 {-curve} C23 22 -21 25 -26 {-curve}Z", "62291f", 5
            )
            c.save()
            c.clipPath(mask, doAntiAlias=True)
            Pen(c).oval(-2, 20 if kind != "L" else 11, 20, 11, "f58972")
            if kind not in ("O", "U", "breath"):
                s("M-26 -21 L26 -21 L21 -8 Q0 -3 -23 -8Z", "fff8e9", 0)
            if kind in ("FV", "E", "C"):
                s("M-26 20 L26 20 L21 6 Q1 2 -23 6Z", "fff8e9", 0)
            c.restore()


def face(c, name, turn, look, lid, brow, slope, kind, smile, wet=0, lag=0):
    dad = name == "father"
    colors = P[name]
    skin = colors["skin"]
    s, o = Pen(c).shape, Pen(c).oval
    # Origins are at eye level. Hair keeps its own pivot above the bridge.
    with joint(c, -180 if dad else -290, -170 if dad else -205):
        x, y = (181, 167) if dad else (290, 205)
        for side in (-1, 1):
            o(x + side * 111 - 10 * turn, y + 26, 26, 30, skin, 7)
        drop = {"A": 6, "O": 4, "U": 2, "L": 3}.get(kind, 0)
        if dad:
            d = f"M78 165 Q72 43 171 40 Q256 24 281 150 C304 244 284 {324 + drop} {184 + 16 * turn} {329 + drop} Q66 324 77 218Z"
        else:
            d = f"M179 197 C179 90 232 66 302 64 Q405 69 400 207 C399 284 365 {333 + drop} {289 + 18 * turn} {333 + drop} Q178 333 179 197Z"
        s(d, skin, 7.5)
        with joint(c, x - 5 * turn, y - 80, lag, pivot=(x, y - 80)):
            s(hair[name], colors["hair"], 7)
            if dad:
                s("M60 89 Q69 97 83 100 M241 41 L236 60", w=6)
                s(
                    "M55 137 L73 122 L72 164 Q61 153 55 137Z M267 108 L305 126 L293 156 L280 151Z",
                    colors["grey"],
                    0,
                )
                s("M57 147 L72 136 M275 129 L299 141", w=3)
                s("M121 50 Q162 18 205 35", w=5, ink=colors["glint"])
            else:
                s("M151 111 Q162 104 179 106 M197 116 L212 121", w=6)
                s("M262 72 Q310 46 351 66", w=6, ink=colors["glint"])
        with joint(c, x + 22 * turn, y):
            for side in (-1, 1):
                eye(
                    c,
                    side * (46 if dad else 53) - side * abs(turn) * 4,
                    side * turn * 2,
                    side,
                    turn,
                    look,
                    lid,
                    brow + side * slope * 0.26,
                    slope,
                    dad,
                    wet,
                )
            with joint(c, turn * 10, 0):
                if dad:
                    s("M-7 14 Q-36 58 -12 60 Q17 64 12 45", skin, 6)
                    s(
                        "M-74 78 C-70 58 -42 53 -18 59 Q0 66 18 55 C43 46 69 53 73 68 Q70 79 58 79 Q49 91 34 85 Q5 103 -25 91 Q-40 100 -51 88 Q-67 93 -74 78Z",
                        colors["hair"],
                        4,
                    )
                else:
                    s("M-4 10 Q-20 42 5 43", w=6)
            with joint(c, 4 * turn, 112 if dad else 75):
                lips(c, kind, smile, dad)
