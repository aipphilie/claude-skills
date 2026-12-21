"""Clean vector cels in the three original casting panels' local coordinates."""

import json
from pathlib import Path
import skia
from drawing import Pen, INK
from faces import lips
from studio import joint

H, F, D = "hero", "friend", "father"
spec = {n: json.loads(Path(f"art/{n}/2007/masks.json").read_text()) for n in (H, F, D)}


def face(c, n, turn, look, lid, brow, slope, m, smile, wet=0, lag=0):
    x, y = spec[n]["origin"]
    p = Pen(c)
    s = p.shape
    o = p.oval
    skin = "febd86" if n == D else "fdc18b"
    hair = {H: "633527", D: "593326", F: "ae542e"}[n]
    drop = {"A": 5, "O": 3, "L": 2}.get(m, 0)
    with joint(c, -x, -y):
        for u, v in {
            H: [(174, 232), (404, 231)],
            F: [(191, 256), (412, 238)],
            D: [(74, 206), (294, 195)],
        }[n]:
            o(u - turn * 6, v, 24, 31, skin, 7)
        with joint(c, x, y, 0, 1, 1 + drop / 145, pivot=(x, y)):
            s(
                {
                    H: "M180 169 Q180 70 284 76 Q394 70 399 159 C411 265 380 333 291 333 Q173 334 180 169Z",
                    F: "M191 194 Q211 76 331 76 Q410 91 409 209 C411 385 206 426 191 194Z",
                    D: "M76 212 Q75 43 171 43 Q278 29 290 211 C299 354 71 377 76 212Z",
                }[n],
                skin,
                7,
            )
        if n == F:
            for a, b in [
                (224, 263),
                (237, 280),
                (253, 267),
                (361, 259),
                (377, 271),
                (386, 253),
            ]:
                o(a + turn * 10, b, 3, 3, INK)
        for i, (ex, ey, rx, ry, ix, iy, ir, jr) in enumerate(spec[n]["eyes"]):
            side = i * 2 - 1
            with joint(
                c,
                ex + turn * 16 - side * abs(turn) * 2,
                ey + side * turn * 1.6,
                0,
                1 - 0.16 * max(0, side * turn),
                1,
            ):
                w = rx - 3
                if lid >= 0.94:
                    s(f"M{-w} -3 Q0 13 {w} -3", w=6)
                else:
                    h = (ry - 3) * (1 - lid)
                    a = skia.Path().addOval(
                        skia.Rect.MakeLTRB(-w, -h + lid * 4, w, h + lid * 4)
                    )
                    c.save()
                    c.clipPath(a, doAntiAlias=True)
                    o(0, 0, 55, 55, "fffcf4")
                    u = look[0] + (ix - ex - 10) * 0.65
                    v = look[1] + (iy - ey + 6) * 0.6
                    o(u, v, ir, jr, "585d34" if n == F else "505936")
                    o(u + 2, v, ir * 0.66, jr * 0.66, "301e19")
                    o(u + ir * 0.48, v - jr * 0.33, 5.9, 5.9, "ffffff")
                    if wet:
                        o(0, h + 6, 35, 6 + wet * 6, "a9d8e6")
                    c.restore()
                    s(a, w=5.8)
                    s(
                        f"M{-w * 0.86} {-h * 0.5 + lid * 4} C{-w * 0.53} {-h * 1.17 + lid * 4} {w * 0.53} {-h * 1.17 + lid * 4} {w * 0.86} {-h * 0.5 + lid * 4}",
                        w=6.9,
                    )
                with joint(c, 0, -55 - brow, side * slope):
                    if n == H and i == 1:
                        s(
                            "M-30 4 L1 -7 L5 4 L-27 12Z M13 -9 Q20 -8 29 1 Q31 6 28 6 L17 2Z",
                            INK,
                            2,
                        )
                    elif n == H:
                        s("M-35 2 Q-15 -15 34 -1 L31 10 Q-10 -6 -35 2Z", INK, 3)
                    elif n == D:
                        s(
                            "M-32 9 Q-5 -19 20 -13 Q26 -12 23 -4 Q-3 -5 -29 14Z"
                            if not i
                            else "M-27 -12 Q0 -16 29 13 L25 17 Q0 -2 -27 -3Z",
                            INK,
                            4,
                        )
                    elif i:
                        s("M-26 5 Q6 -24 31 -6 Q37 2 28 -1 Q0 -11 -26 9Z", INK, 4)
        with joint(c, turn * 19, 0):
            if n == D:
                s(
                    "M106 245 C110 221 135 222 163 226 C191 225 225 203 245 233 Q239 246 230 241 Q225 255 210 250 Q187 267 149 258 Q134 267 125 253 Q108 261 106 245Z",
                    hair,
                    3,
                )
                s("M169 182 Q141 231 175 229 Q201 227 192 213", skin, 6)
            else:
                s(
                    "M286 214 Q269 248 295 248"
                    if n == H
                    else "M301 220 Q280 255 304 263",
                    w=6,
                )
        with joint(c, x + turn * 16, y + {H: 75, F: 78, D: 108}[n]):
            if m == "rest" and smile > 6:
                s("M-24 3 Q5 14 39 -8 M36 -12 L42 -6", w=6)
            else:
                lips(c, m, smile, n == D)
        with joint(c, x, y - 85, lag * 0.8, 1, pivot=(x, y - 85)):
            if n == H:
                s(
                    "M177 204 Q132 148 166 106 L138 116 Q148 73 188 68 Q171 45 175 26 Q193 43 222 44 C292 6 373 26 389 73 C438 91 440 150 410 203 L402 205 L396 155 Q375 128 368 103 L347 109 L352 94 Q259 137 208 121 L182 164Z",
                    hair,
                    7,
                )
                s("M163 107 L178 106 M208 121 L197 116", w=6)
                s("M263 72 Q310 47 351 66", w=6, ink="a4593c")
            elif n == F:
                s(
                    "M155 239 Q138 190 165 139 L134 176 Q135 105 220 54 L183 63 C242 2 367 16 383 60 L387 36 Q410 46 405 71 Q439 77 444 127 L430 122 Q439 146 421 205 L410 206 Q408 140 370 100 Q324 148 280 166 L300 133 C228 196 175 199 155 239Z",
                    hair,
                    6,
                )
                s("M224 97 Q281 40 357 59", w=7, ink="e6935c")
            else:
                s(
                    "M76 177 Q33 122 67 83 L117 68 Q74 99 76 177Z M250 68 L306 102 Q308 143 282 170Z",
                    "b7aba6",
                    7,
                )
                s("M55 136 L76 116 M268 121 Q284 137 300 139 M276 144 L292 155", w=4)
                s(
                    "M45 77 C85 74 79 16 152 10 Q209 5 241 40 C273 33 314 68 307 123 Q277 115 259 94 Q237 23 160 76 Q79 126 45 77Z",
                    hair,
                    7,
                )
                s("M241 40 L233 57", w=5)
                s("M120 50 Q162 18 204 35", w=5, ink="955940")
