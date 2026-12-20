"""Small absolute SVG path vocabulary for procedural cel drawings."""

import re
from functools import lru_cache

import skia

INK = "2e1918"


@lru_cache(1024)
def path(d):
    p = skia.Path()
    seq = iter(re.findall(r"[MLCQZ]|-?\d+(?:\.\d+)?", d))
    for op in seq:
        n = {"M": 2, "L": 2, "C": 6, "Q": 4, "Z": 0}[op]
        fn = {"M": p.moveTo, "L": p.lineTo, "C": p.cubicTo, "Q": p.quadTo, "Z": p.close}[op]
        fn(*(float(next(seq)) for _ in range(n)))
    return p


def paint(color, width=0):
    p = skia.Paint(Color=int("ff" + color, 16), AntiAlias=True)
    if width:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(width)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        p.setStrokeCap(skia.Paint.kRound_Cap)
    return p


class Pen:
    def __init__(self, canvas):
        self.c = canvas

    def shape(self, d, fill=None, w=6, ink=INK):
        p = path(d) if isinstance(d, str) else d
        if fill:
            self.c.drawPath(p, paint(fill))
        if w:
            self.c.drawPath(p, paint(ink, w))
        return p

    def oval(self, x, y, rx, ry, fill, w=0, ink=INK):
        return self.shape(
            skia.Path().addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)), fill, w, ink
        )
