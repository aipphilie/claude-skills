"""Kitchen poses, sleeve, grips and props. All distances in drawing units."""

from math import atan2, degrees, hypot

from drawing import Pen
from faces import P
from studio import joint


def torso(c, name):
    s = Pen(c).shape
    suit = P[name]["jacket"]
    if name == "hero":
        s(
            "M-161 414 L-151 225 Q-150 174 -58 149 L-58 105 L58 105 L58 149 Q144 172 151 225 L165 414Z",
            suit,
            7,
        )
        s("M-102 218 L104 218 L104 244 L-102 244Z", P["cream"], 0)
        s("M-143 192 Q-105 168 -61 156 M60 156 Q111 168 144 196", w=8, ink=P["cream"])
        s("M-58 149 L-47 159 M58 149 L46 159 M0 132 L0 415 M-102 216 L-94 388 M102 216 L94 390", w=6)
        s("M-8 131 L8 131 L6 148 L10 184 L-10 184 L-6 148Z", P["cream"], 5)
        s("M-6 148 L6 148", w=4)
    else:
        s("M-216 408 L-208 206 Q-203 166 -80 136 L68 118 Q193 152 213 205 L211 410Z", suit, 8)
        s("M-86 128 L92 125 L88 206 L-71 205Z", P[name]["skin"], 6)
        s("M-76 169 Q5 209 87 166 L23 354 L-15 351Z", P[name]["knit"], 6)
        s("M-60 211 Q4 231 75 206 M-35 188 L-41 214 M-2 194 L-3 222 M31 190 L35 218 M56 184 L61 211", w=4)
        s("M-56 221 L-45 178 M-21 217 L-23 302 M15 222 L14 306 M43 217 L40 270", w=3, ink="6d3021")
        for side in (-1, 1):
            with joint(c, 0, 0, 0, side, 1):
                s(
                    "M0 355 Q89 188 77 103 Q138 138 156 206 Q161 227 144 220 L84 210 L101 239 Q25 279 0 355Z",
                    suit,
                    7,
                )
                s(
                    "M53 223 Q82 167 78 103 Q137 134 156 206 Q162 229 143 221 Q72 198 53 223Z",
                    P[name]["collar"],
                    6,
                )
                s("M149 239 L139 380", w=6)


def segment(c, a, b, width, color, stripe=False):
    """Rounded sleeve with cuffs oriented normal to the forearm."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = hypot(dx, dy)
    s = Pen(c).shape
    with joint(c, *a, degrees(atan2(-dx, dy))):
        r = width / 2
        d = f"M{-r} 0 C{-r} {-1.34 * r} {r} {-1.34 * r} {r} 0 L{r * 0.88} {length} C{r * 0.88} {length + r} {-r * 0.88} {length + r} {-r * 0.88} {length}Z"
        s(d, color, 6)
        if stripe:
            s(f"M{-r * 0.63} -10 L{-r * 0.56} {length}", w=7, ink=P["cream"])


def arm(c, name, shoulder, elbow, wrist):
    color = P[name]["jacket"]
    w = 78 if name == "father" else 64
    segment(c, shoulder, elbow, w, color, name == "hero")
    segment(c, elbow, wrist, w - 6, color, name == "hero")
    # Join the fabric at the elbow without a circular seam.
    Pen(c).oval(*elbow, w * 0.39, w * 0.39, color)
    dx, dy = wrist[0] - elbow[0], wrist[1] - elbow[1]
    with joint(c, *wrist, degrees(atan2(-dx, dy))):
        r = (w - 6) * 0.46
        Pen(c).shape(f"M{-r} -9 Q0 -3 {r} -9 L{r} 11 Q0 16 {-r} 11Z", color, 5)


def mug(c):
    s, o = Pen(c).shape, Pen(c).oval
    o(15, 76, 86, 14, "b57a50")
    s("M47 13 C114 -9 117 64 48 59", w=22)
    s("M47 13 C114 -9 117 64 48 59", w=12, ink="fff4d4")
    s("M-61 0 Q-58 71 -42 74 Q0 85 43 74 Q56 64 61 0Z", "ffefc9", 6)
    s("M-56 30 Q0 42 56 30 L52 45 Q0 57 -53 45Z", "44948b", 0)
    o(0, 0, 61, 13, "fff3d4", 6)
    o(0, 2, 52, 7, "864326")


def spoon(c, x, y, angle, release):
    s = Pen(c).shape
    with joint(c, x, y, angle):
        s(
            "M-58 -4 Q-63 -15 -45 -11 L70 -5 C115 -27 138 16 87 13 L69 5 L-45 2 Q-56 2 -58 -4Z",
            "adb8be",
            5,
        )
        s("M29 -1 L66 0 M86 4 Q100 8 109 1", w=3, ink="fcf8de")
    with joint(c, x - 42 * release, y + 32 * release, angle - 19 * release):
        s(
            "M-32 19 Q-36 -16 -18 -27 Q-8 -35 7 -26 L25 -15 Q38 -4 23 3 Q34 10 24 19 Q30 30 14 35 Q-9 47 -32 19Z",
            P["hero"]["skin"],
            5,
        )
        s("M23 3 L7 0 M24 19 L7 14 M-20 -17 Q-4 -21 3 -8 Q6 3 -9 5 L-19 9", w=4)


def cheek(c, x, y, angle):
    # Local index tip points toward the moustache on screen left.
    with joint(c, x, y, angle):
        s = Pen(c).shape
        s(
            "M-22 8 Q-46 -7 -42 -26 L-72 -50 C-86 -62 -74 -77 -62 -71 L-22 -46 Q-18 -63 -2 -54 Q10 -62 20 -48 Q32 -50 36 -30 Q40 -3 24 10Z",
            P["father"]["skin"],
            5,
        )
        s("M-22 -46 L-8 -29 M-2 -54 L11 -35 M20 -48 L27 -33 M-42 -26 Q-28 -31 -18 -20", w=4)


def palm(c, x, y, angle, skin, fold=0):
    with joint(c, x, y, angle, 1, 1 - fold * 0.24):
        s = Pen(c).shape
        s(
            "M-22 7 Q-36 -14 -29 -31 L-49 -56 Q-55 -71 -41 -71 L-22 -57 L-26 -97 Q-20 -112 -10 -102 L-7 -74 L-6 -110 Q2 -122 11 -109 L12 -76 L15 -98 Q24 -108 29 -94 L28 -65 Q41 -83 45 -68 Q47 -17 22 8Z",
            skin,
            5,
        )
        s("M-22 -57 Q-9 -52 -10 -37 M28 -65 L27 -50", w=4)
