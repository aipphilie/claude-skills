"""Animated cast layers with procedural blinks, mouth shapes and jaw motion."""

import json
from pathlib import Path

import skia

from drawing import Pen
from layers import Model
from studio import joint

P = json.loads(Path("art/palette.json").read_text())
models = {n: Model(n, P[n]["skin"]) for n in ("hero", "father")}


def eye(c, model, i, turn, look, lid, brow, slope, wet):
    x, y, rx, ry, white, iris, rim = model.eyes[i]
    side = 2 * i - 1
    far = max(0, side * turn)
    offset = turn * 12 - side * abs(turn) * 2
    with joint(c, x + offset, y + side * turn * 1.5, 0, 1 - 0.115 * far, 1, pivot=(x, y)):
        if lid < 0.94:
            with joint(c, x, y, 0, 1, 1 - lid, pivot=(x, y)):
                white.draw(c)
            c.save()
            aperture = skia.Path().addOval(
                skia.Rect.MakeLTRB(
                    x - rx * 0.855, y - ry * 0.86 * (1 - lid), x + rx * 0.855, y + ry * 0.86 * (1 - lid)
                )
            )
            c.clipPath(aperture, doAntiAlias=True)
            iris.draw(c, look[0] - 10, look[1] + 6)
            if wet:
                with joint(c, x, y + ry * 0.8 * (1 - lid), 0, 1, wet):
                    Pen(c).shape("M-34 -3 Q-19 -9 -6 -5 Q9 -2 29 -6 L28 14 L-34 11Z", "bbdce0", 0)
                    Pen(c).shape("M-15 -4 Q-10 -6 -3 -5", w=2, ink="ffffff")
            c.restore()
            with joint(c, x, y, 0, 1, 1 - lid, pivot=(x, y)):
                rim.draw(c)
        else:
            with joint(c, x, y):
                Pen(c).shape("M-35 -4 Q-5 14 35 -5", w=6)
        with joint(c, x, y - 55 - brow - side * slope * 0.26, side * slope, pivot=(x, y - 55)):
            if model.brows[i] is not None:
                model.brows[i].draw(c)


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
    model = models[name]
    dad = name == "father"
    x, y = model.origin
    with joint(c, -x, -y):
        drop = {"A": 5, "O": 3, "U": 1, "L": 2}.get(kind, 0)
        with joint(c, x, model.seam, 0, 1, 1 + drop / 46, pivot=(x, model.seam)):
            model.jaw.draw(c)
        model.base.draw(c)
        with joint(c, x, model.parting, lag * 0.55, pivot=(x, model.parting)):
            model.crown.draw(c)
        for i in range(2):
            eye(c, model, i, turn, look, lid, brow, slope, wet)
        model.nose.draw(c, 18 * turn, 0)
        if kind == "rest" and smile >= 9:
            model.mouth.draw(c, 14 * turn, 0)
        else:
            with joint(c, x + 14 * turn, y + {"father":111,"godfather":104,"adult":82,"friend":77}.get(name,75)):
                lips(c, kind, smile, dad)
