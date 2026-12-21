"""The second key. Shot clock, rigs, props and compositing at 30 fps."""

from pathlib import Path
from functools import lru_cache
from bisect import bisect_right
from math import sin, pi, cos
import json
import skia
import acting, direct
from actors import arm, palm, cheek
from faces import P, face, models
from layers import Model
from drawing import Pen, paint, INK
from studio import joint, blink
from props import (
    text,
    font,
    box,
    grip,
    disc,
    badge,
    notebook,
    keyring,
    GOLD,
    NAVY,
    IVORY,
    SKIN,
)
from direct import bg, linear, road, ease, clothes, debt
from acting import table

ROOT = Path("episodes/S01E02")
scenes = json.loads((ROOT / "timeline.json").read_text())


@lru_cache(None)
def subtitles():
    return json.loads(Path("work/e2/subs.json").read_text())


starts = [s["start"] for s in scenes]
N = scenes[-1]["end"]
school = skia.Image.open(str(ROOT / "art/school.png"))
P["friend"] = {"jacket": "95332d", "skin": SKIN}
models["friend"] = Model("friend", SKIN)
RED = "b43b2d"
BLUE = "344c76"


def setting(c, loc, t):
    if loc in (5, 6):
        w = school.width() / 2
        u = 60 - 120 * t
        c.drawImageRect(
            school,
            skia.Rect.MakeXYWH((loc - 5) * w + 3, 4, w - 6, school.height() - 8),
            skia.Rect.MakeLTRB(-70 + u, -270, 1150 + u, 2170),
            linear,
        )
    else:
        bg(c, 4 if loc == 7 else loc, 40 - 80 * t)
        if loc == 7:
            c.drawColor(0x8831233F)
            c.drawRect(
                skia.Rect.MakeWH(1080, 1920),
                skia.Paint(
                    Shader=skia.GradientShader.MakeRadial(
                        (510, 900), 873, [0x7CF79C30, 0x00131532]
                    )
                ),
            )


def handset(c):
    s = Pen(c).shape
    s(
        "M-22 -122 Q-60 -120 -62 -87 L-57 -57 Q-51 -42 -26 -47 L-12 -48 Q-1 15 -18 63 L-44 57 Q-65 57 -65 89 L-64 116 Q-61 135 -26 139 L5 137 Q33 135 36 83 Q48 2 36 -81 Q35 -120 14 -122Z",
        "a73529",
        7,
    )
    s("M-44 -102 Q16 -123 18 -81 L22 -6 M-48 80 L-17 83", w=6, ink="ef8060")
    s("M-54 -57 L-58 -98 M-60 76 L-59 114", w=8)
    for j in range(26):
        Pen(c).oval(2 + 15 * sin(j * 0.3), 143 + 12 * j, 12, 7, None, 4, "4a2523")


def bun(c):
    s = Pen(c).shape
    s(
        "M-85 27 Q-106 -17 -63 -45 Q-39 -70 14 -64 Q41 -64 65 -46 L53 -36 L67 -22 L57 -5 L71 17 L60 28 L72 47 Q-28 74 -85 27Z",
        "db8233",
        6,
    )
    s("M-78 8 Q-49 -55 45 -43 Q-14 -74 -68 -33Z", "ffcd6b", 0)
    s(
        "M-82 18 Q-62 4 -24 9 Q20 2 57 -5 L71 17 L60 28 L72 47 Q-68 84 -82 18Z",
        "ffe5a0",
        5,
    )
    for x, y in [(-60, -8), (-19, -36), (27, -25), (-34, 24), (42, 19), (2, 39)]:
        Pen(c).oval(x, y, 8, 6, "673634", 2)
    s("M-42 -15 Q-36 -26 -32 -27 M1 -28 L9 -36", w=6, ink="ffde88")


def money(c):
    box(c, -134, -61, 268, 122, "e9cd9d", 4, 5)
    box(c, -123, -51, 246, 100, "e7bd86", 2, 3, "8d5445")
    for x in range(-102, 116, 18):
        Pen(c).oval(x, 0, 15, 39, None, 1, "ce8c5f")
    text(c, "100", -24, 17, 63, "854138", 6, "fce2b9")
    text(c, "₽", 88, 13, 35, "854138")


def jacket(c):
    s = Pen(c).shape
    s(
        "M-167 480 L-159 227 Q-152 166 -59 145 L-53 107 L60 109 L67 145 Q150 166 159 236 L167 480Z",
        P["friend"]["jacket"],
        7,
    )
    s("M-36 129 L36 129 L15 206 L-14 206Z", SKIN, 6)
    s("M-28 181 L31 181 L8 224 L-8 224Z", IVORY, 5)
    for side in [-1, 1]:
        with joint(c, 0, 0, 0, side, 1):
            s("M6 218 Q34 176 30 143 L77 136 L76 178 Q57 205 6 218Z", "9f342d", 6)
            s("M80 178 Q118 188 148 223", w=9, ink=IVORY)
    box(c, -6, 218, 12, 254, INK)
    box(c, -11, 220, 22, 29, IVORY, 3, 4)


def actor(c, n, k, f, t, m, prop="", z=2.54, x=515, y=725):
    side = 1 if n == "hero" else -1
    alarm = k in "theft radio silence flinch terms same reveal face price".split()
    happy = k in "race relief bike desk price food pay promise".split()
    sad = k in "snack pocket end second face echo home".split()
    down = k in "home proof test same second paper book count flinch pocket".split()
    beat = ease((t - 0.04) / 0.19) - ease((t - 0.43) / 0.28)
    lift = ease((t - 0.02) / 0.37)
    if k in ("line", "radio", "silence", "hold", "caller", "threat", "lie"):
        lift = 1
    if k == "hold":
        lift = 1 - ease((t - 0.66) / 0.32)
    if k == "click":
        lift = 1 - ease((t - 0.16) / 0.52)
    shift = ease((f - 7) / 11)
    eyeShift = ease((f - 3) / 3)
    gaze = (
        (1 - ease((t - 0.56) / 0.05))
        if down
        else (ease((t - 0.37) / 0.05) - ease((t - 0.65) / 0.05))
        * (prop != "phone" and bool(prop))
    )
    look = (side * (1 + 11 * eyeShift) * (1 - gaze), (-7 if alarm else 2) + gaze * 15)
    lid = blink(f, [14 if sad else 35, 91, 153])
    if k in ("lie", "threat", "caller", "beg", "again", "concern", "mirror", "window2"):
        sad = True
        if k in ("lie", "threat", "caller"):
            look = (
                -13 + 22 * ease((t - 0.45) / 0.06),
                -7 + 10 * ease((t - 0.7) / 0.24),
            )
        if k == "lie":
            lid = max(lid, ease((t - 0.08) / 0.12) - ease((t - 0.36) / 0.11))
    if k in ("snap", "startle", "hold", "hello", "threat"):
        alarm = True
    if k in ("stay", "joke", "note"):
        happy = True
    if k == "relief":
        lid = max(lid, beat)
    tilt = side * (shift * (8 if sad else -6) + beat * (5 if happy else 2))
    by = 2 * sin(0.08 * f) + (-10 if alarm else 6) * beat
    if k == "snap":
        by -= 23 * beat
        tilt -= 13 * beat
    if k == "threat":
        by += 9 * shift
        tilt = 3 - 9 * shift
    if k in ("race", "relief", "joke"):
        by += 6 * sin(t * 23) * beat
    with joint(c, x, y, 0, z):
        with joint(c, 0, by):
            if n == "friend":
                jacket(c)
            else:
                clothes(c, n)
        arm(c, n, (-126, 204 + by), (-179, 317 + by), (-146, 429 + by))
        with joint(
            c,
            side * (shift * 9 - 12 * beat),
            by + 5 * sin(0.102 * f) + gaze * 11,
            tilt - 3 * sin(6 * t),
        ):
            face(
                c,
                n,
                side * (0.11 + shift * 0.45),
                look,
                lid,
                (12 if alarm else 5) * beat,
                (12 if sad else -7 if alarm else 4) * shift,
                m,
                12 if happy else -7 if sad else 0,
                0.46 * beat if k == "pocket" else 0.85 * ease(t) if k == "again" else 0,
                sin(7 * t),
            )
        X, Y = {
            "phone": (147, 39),
            "keys": (82, 147),
            "book": (67, 226),
            "bun": (48, 203),
            "money": (57, 226),
            "game": (56, 237),
            "sheet": (82, 218),
            "point": (55, 232),
            "offer": (28, 249),
            "fist": (28, 249),
            "hand": (109, 251),
        }.get(prop, (140, 425))
        rx = 153 + (X - 153) * lift
        ry = 393 + (Y - 393) * lift + 3 * sin(f * 0.13)
        if prop == "point":
            ry -= 26 * beat
        if prop in ("offer", "fist"):
            rx -= 91 * ease(t * 1.6)
        if prop == "phone":
            rx += 6 * sin(t * 6)
        arm(
            c,
            n,
            (133, 202 + by),
            (185 - 19 * lift, 305 - 97 * lift if prop == "phone" else 334 - 36 * lift),
            (rx, ry),
        )
        with joint(c, rx, ry, 6 * sin(5 * t)):
            if prop == "phone":
                with joint(c, 4, 0, -9, 0.79):
                    handset(c)
                grip(c, 0, 7, -8, lambda: None)
            elif prop == "keys":
                with joint(c, 0, 0, 0, 0.75):
                    grip(c, 0, 0, 0, lambda: keyring(c, 23 * sin(13 * t) * (1 - t)))
            elif prop == "fist":
                with joint(c, 0, -27, -25):
                    box(c, -39, -39, 78, 76, SKIN, 22, 5)
                    for i in range(4):
                        box(c, -40 + 19 * i, -45 + abs(i - 1) * 4, 20, 45, SKIN, 9, 3)
                    box(c, -19, -11, 58, 24, SKIN, 11, 4)
            elif prop in ("hand", "offer"):
                palm(c, 0, 0, -30 - 32 * beat, SKIN, 0.3)
            elif prop == "point":
                cheek(c, 0, 0, 24 - 37 * beat)
            elif prop:
                with joint(c, -54, -8, -6, 0.59):
                    if prop == "bun":
                        bun(c)
                    if prop == "money":
                        money(c)
                    if prop == "game":
                        disc(c)
                    if prop == "sheet":
                        waybill(c, False, 0.43)
                    if prop == "book":
                        notebook(c)
                grip(c, 0, 10, 0, lambda: None)


def signature(c, x, y, z=1):
    with joint(c, x, y, -6, z):
        Pen(c).shape(
            "M-154 39 Q-58 -97 -96 -2 C-143 102 -38 -101 -68 -33 L-99 47 Q19 -77 -8 -3 Q-45 72 26 -19 Q14 26 43 -6 Q27 31 65 -7 C145 -102 168 20 118 5 Q70 -4 65 14 L175 15 M-127 47 L149 34",
            w=6,
            ink="294f9c",
        )


def waybill(c, future, z=1):
    with joint(c, 0, 0, 0, z):
        box(c, -311, -408, 622, 816, "f3e4c2", 6, 7)
        box(c, -289, -384, 577, 766, "fff2d2", 0, 3, "665041")
        text(c, "ПУТЕВОЙ ЛИСТ", 0, -302, 54, NAVY)
        text(c, "АВТОМОБИЛЬ  № 117", 0, -244, 31, NAVY)
        box(c, -257, -210, 514, 92, "e7dcb8", 3, 3, "70584a")
        text(c, "18.11.2007" if future else "11.11.2007", 0, -144, 59, BLUE)
        for j, (label, val) in enumerate([("РЕЙСЫ", "3"), ("ДИЗТОПЛИВО", "140 л")]):
            y = -51 + j * 81
            text(c, label, -112, y, 31, NAVY)
            text(c, val, 160, y, 43, BLUE)
            box(c, -248, y + 20, 490, 2, "af9e7f")
        text(c, "ПОДПИСЬ ВОДИТЕЛЯ", 0, 116, 30, "665041")
        signature(c, -13, 196, 1.22)
        with joint(c, 93, 303, -8):
            box(c, -151, -35, 302, 70, "fff2d2", 4, 5, RED)
            text(c, "ГРУЗ СДАН", 0, 15, 43, RED)


def wood(c):
    c.clear(0xFFB57649)
    for j in range(9):
        with joint(c, 0, j * 235):
            box(c, 0, 0, 1080, 7, "824b39")
            for x in range(-86, 1080, 430):
                Pen(c).shape(f"M{x} 133 Q{x + 180} 97 {x + 325} 125", w=6, ink="c58952")


def slips(c, k, t):
    wood(c)
    future = k in ("second", "same", "reveal", "end")
    if future:
        with joint(c, 413, 845, -14, 1.37):
            waybill(c, False)
    x = 530
    z = 1.31
    y = 846
    if k in ["proof", "same"]:
        z = 2.16 + 0.20 * t
        y = 313 if future else 359
    if k == "fuel":
        z = 1.65 + 0.35 * t
        y = 840
    if k == "second":
        x += 1040 * (1 - ease(t * 1.7))
        y = 280
        z = 2.12
    if k == "reveal":
        u = ease(t * 2.7)
        z = 2.1 - 0.37 * u
        y = 280 + 871 * u
    if k == "end":
        z = 2.05 + 0.14 * t
        y = 186
        x = 355
    with joint(c, x, y, -4 + 6 * t, z):
        waybill(c, future)
        if k in ["fuel", "reveal", "end"]:
            x0, y0, w, h = {
                "fuel": (47, -38, 221, 114),
                "reveal": (-250, -226, 500, 125),
                "end": (-98, 231, 407, 148),
            }[k]
            c.drawArc(
                skia.Rect.MakeXYWH(x0, y0, w, h),
                -140,
                355 * ease((t - (0.39 if k == "reveal" else 0.08)) * 3),
                False,
                paint(RED, 7),
            )
        if k in ("paper", "second", "same"):
            with joint(c, 277, 313 + 14 * sin(t * 6), -21, 1.3):
                box(c, -32, 0, 64, 375, P["father"]["jacket"], 9, 5)
                cheek(c, 0, 0, 0)


def prop_pass(c, k, t):
    wood(c)
    u = ease(t * 2.5)
    v = ease((t - 0.42) * 2.2)
    # The two cuffs enter from opposite sides. Items change hands at mid-shot.
    if k == "count":
        with joint(c, 499, 839, -8, 2.93):
            money(c)
        for i, val in enumerate([10, 5, 2, 1]):
            y = 1132 - 1640 * (1 - ease((t - 0.07 * i) * 4))
            x = 276 + 170 * i
            Pen(c).oval(x, y, 72, 72, GOLD if i == 0 else "d2d8ce", 8)
            text(c, str(val), x, y + 25, 68, NAVY)
        if t > 0.5:
            text(c, "118 ₽", 531, 540, 141, GOLD, 15)
        return
    if k == "pay":
        with joint(c, 312 - 591 * (1 - u) + 36 * v, 684, 7, 1.77):
            disc(c)
    with joint(c, 515 + 845 * (1 - u) - 262 * v, 935 + 48 * v, -12 + 16 * u, 2.4):
        if k == "pocket":
            bun(c)
        else:
            money(c)
        with joint(c, 96 + 365 * v, 9, -89):
            box(c, -33, -3, 66, 560, "95332d", 8, 6)
            palm(c, 0, 0, 4, SKIN, 0.66)
        with joint(c, -105 - 384 * (1 - v), 27, 76):
            box(c, -32, 1, 64, 500, "3b5040", 8, 5)
            palm(c, 0, 0, 0, SKIN, 0.45)


def phone(c, t, ringing=False):
    wood(c)
    with joint(c, 523, 864, -9, 1.43):
        box(c, -280, -293, 560, 646, "8b2c29", 50, 10)
        box(c, -280, -343, 560, 645, "dc5736", 55, 9)
        box(c, -238, -296, 476, 110, "812e26", 28, 6)
        text(c, "БАЗА", 0, -222, 42)
        for j, v in enumerate("123456789*0#"):
            x = (j % 3 - 1) * 141
            y = j // 3 * 104 - 112
            box(c, x - 56, y - 42, 112, 86, "ffe5b4", 12, 6)
            text(c, v, x, y + 19, 55, NAVY)
        with joint(c, 30, -228 - 643 * ease(t * 4), 90, 1.62):
            handset(c)
        if ringing:
            return
        pos = min(3, t * 5)
        x = [-141, 0, 141, 0]
        y = [-112, -8, 96, 200]
        j = min(2, int(pos))
        a = ease(pos - j)
        with joint(
            c,
            114 + x[j] * (1 - a) + x[j + 1] * a,
            107 + y[j] * (1 - a) + y[j + 1] * a + 11 * sin(10 * pi * t),
            0,
            1.6,
        ):
            box(c, -27, -4, 56, 501, "39394b", 10, 5)
            cheek(c, 0, 0, 0)


def writing(c, t):
    wood(c)
    with joint(c, 507, 779, -5, 1.7):
        notebook(c, True)
        box(c, -231, 191, 465, 83, "ffedc8")
        text(c, "12 ПН", -166, 249, 31, NAVY)
        text(c, "—", 0, 249, 31, NAVY)
        a = ease((t - 0.12) * 2.6)

        def point(u):
            if u < 0.78:
                angle = pi * u / 0.78
                return 157 - 25 * cos(angle), 220 - 23 * sin(angle)
            return 182 - 25 * (u - 0.78) / 0.22, 220 + 27 * (u - 0.78) / 0.22

        x, y = point(a)
        p = skia.Path()
        for i in range(int(a * 100) + 1):
            u = i / 100
            (p.moveTo if i == 0 else p.lineTo)(*point(u))
        c.drawPath(p, paint(BLUE, 7))
        if t > 0.58:
            Pen(c).oval(157, 264, 5, 5, BLUE)
        with joint(c, x + 375 * ease((t - 0.6) * 3), y, -45):
            box(c, -6, 0, 12, 198, BLUE, 4, 3)
            with joint(c, 0, 99, 16):
                box(c, -32, 0, 64, 560, "39394b", 6, 5)
                grip(c, 0, 0, 0, lambda: None)


def compose(c, k, f, t, m):
    i = ids.index(k)
    if k == "theft" and t < 0.27:
        road(c, 0.36 + 0.48 * t / 0.27)
        return
    if k == "dial" and t < 0.67:
        phone(c, t / 0.67)
        return
    if k == "mark":
        writing(c, t)
        return
    if k == "memory":
        with joint(c, 540, 984, 0, 1.12 + t * 0.31, pivot=(530, 1066)):
            setting(c, 6, t)
        if t > 0.35:
            with joint(c, 500, 1780 - 486 * ease((t - 0.35) * 3), -34, 3.2):
                box(c, -77, -20, 154, 431, "3b5040", 20, 8)
                box(c, -77, 4, 154, 25, IVORY, 2)
                palm(c, 0, 0, 4, SKIN, 0.3)
                for j in range(8):
                    Pen(c).oval(-18 + 8 * (j % 5), -16 - 22 * (j // 4), 7, 9, "534336")
                Pen(c).shape(
                    "M-46 75 Q-17 110 43 73 L24 120 L31 131 Q-40 145 -47 94Z",
                    "282824",
                    0,
                )
        badge(c, "Вчера  •  11 ноября")
        return
    if k == "school" and t < 0.39:
        setting(c, 5, t)
        badge(c, "12 ноября 2007")
        return
    if k in ("pocket", "count") or (k == "pay" and t > 0.38):
        prop_pass(c, k, t if k != "pay" else (t - 0.38) / 0.62)
        return
    if k == "echo" or (k == "face" and t > 0.59):
        setting(c, 0, t)
        debt(c, t if k == "echo" else (t - 0.59) / 0.41)
        c.drawColor(0x65372947)
        badge(c, "2026 год")
        if k == "echo":
            with joint(c, 518, 1084, -4, 1.5):
                signature(c, 0, 0, ease(t * 2))
        return
    if (
        k in ["fuel", "same", "reveal"]
        or (k == "paper" and t > 0.45)
        or (k == "second" and t > 0.42)
        or (k == "end" and t > 0.49)
        or (k == "proof" and t > 0.41)
    ):
        a = {"paper": 0.45, "second": 0.42, "end": 0.49, "proof": 0.41}.get(k, 0)
        slips(c, k, (t - a) / (1 - a))
        if k == "end":
            c.drawColor((int(255 * ease((t - 0.82) / 0.18)) << 24) | 0x141725)
        return
    if k == "test" and t > 0.44:
        wood(c)
        with joint(c, 534, 849, -9 + 8 * t, 1.5):
            box(c, -303, -331, 606, 662, "fff3d4", 10, 6)
            text(c, "ДНЕВНИК", 0, -242, 62, NAVY)
            for j, lesson in enumerate(["Алгебра", "История", "Физика"]):
                box(c, -250, -130 + 79 * j, 500, 2, "7d947f")
                text(c, lesson, -108, -150 + 79 * j, 36, BLUE)
                text(c, str(3 + j), 177, -150 + 79 * j, 50, RED)
            text(c, "Подпись родителей", 0, 110, 32, NAVY)
            signature(c, 0, 202, 1.25)
        return
    loc = 4 if i < ids.index("school") else 5 if i < ids.index("mirror") else 7
    if k == "radio":
        loc = 1
    setting(c, loc, t)
    name = (
        "father"
        if k
        in "spare line silence click book bike promise home proof paper second date end".split()
        else "friend"
        if k in "desk face food price pay race".split()
        else "godfather"
        if k == "radio"
        else "hero"
    )
    if k in "dial click book school face flinch relief home".split():
        m = "rest"
    prop = dict(
        theft="point",
        spare="keys",
        line="phone",
        radio="phone",
        silence="phone",
        click="phone",
        book="book",
        bike="point",
        promise="hand",
        desk="offer",
        food="hand",
        snack="bun",
        deal="game",
        hundred="game",
        pay="money",
        race="point",
        home="sheet",
        proof="sheet",
        second="sheet",
        paper="point",
        date="point",
    ).get(k, "")
    z = 2.47 + 0.16 * ease(t)
    if (
        k
        in "dial face flinch terms price end date silence yesterday school relief".split()
    ):
        z = 3.15 + 0.49 * ease(t)
    if k == "dial":
        z = 3.34
    if k == "school":
        z = 2.79
    if k == "silence":
        z = 2.86
    if k == "relief" and t > 0.47:
        actor(c, "friend", "race", f, t, "rest", "hand", 1.76, 809, 753)
        actor(c, "hero", k, f, t, "rest", "bun", 1.85, 246, 799)
        table(c, 1430)
        return
    if k == "home":
        badge(c, "Вечер  •  12 ноября")
    actor(c, name, k, f, t, m, prop, z, 556 if name != "hero" else 494, 735)
    if z < 3:
        table(c, 1578)


ids = [s["id"] for s in scenes]


night = skia.Image.open(str(ROOT / "art/night.png"))


def exterior(c, t, f, near=False):
    # The window is a matte. Father and snow move on separate depth planes.
    scale = 1.168 + (0.55 + 0.16 * ease(t) if near else 0.095 * (1 - t))
    with joint(c, 540, 929, 0, scale, pivot=(380 if near else 470, 816)):
        c.drawImage(night, 0, 0, linear)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(232, 614, 562, 997))
        layer = skia.Paint(Alphaf=0.84)
        layer.setColorFilter(skia.ColorFilters.Blend(0xFF352637, skia.BlendMode.kSrcIn))
        c.saveLayer(None, layer)
        x = 397 if near else 166 + 231 * ease(t * 1.6)
        actor(c, "father", "end", f, t, "rest", "", 0.83, x, 805 + 3 * sin(0.16 * f))
        c.restore()
        c.restore()
    for j in range(55):
        Pen(c).oval(
            (j * 321 - f * (1 + j % 4) * 0.43) % 1080,
            (j * 199 + f * (2 + j % 5)) % 1920,
            2 + j % 3,
            2 + j % 3,
            "e4ebf3",
        )


def two(c, k, f, t, m, loc=5, left=True):
    setting(c, loc, t)
    pal = "friend" if loc == 5 else "father"
    actor(
        c,
        pal,
        k if not left else "desk" if loc == 5 else "home",
        f,
        t,
        "rest" if left else m,
        "bun" if loc == 5 and k == "food" else "",
        1.78,
        805,
        792,
    )
    actor(
        c,
        "hero",
        k if left else "snack",
        f,
        t,
        m if left else "rest",
        "game" if k == "deal" else "",
        1.77,
        250,
        861,
    )
    table(c, 1475)


def portrait(c, n, k, f, t, m, loc, prop="", z=2.7, x=514, y=737):
    setting(c, loc, t)
    actor(c, n, k, f, t, m, prop, z, x, y)
    if z < 3:
        table(c, min(1572, y + z * 381))


def phone_cut(c, k, f, t, m):
    # Alternating shot / reverse shot, with a simultaneous silent reaction.
    if k == "radio" and t < 0.24:
        portrait(c, "father", "silence", f + 45, t, "rest", 4, "phone", 2.92, 413)
    elif k == "radio" and t > 0.57 or k == "silence" and t < 0.56:
        for i, (who, loc) in enumerate([("godfather", 1), ("father", 4)]):
            active = (k == "radio") == (i == 0)
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(0, 932 * i, 1080, 932 + 56 * i))
            with joint(c, 0, 932 * i - 255):
                portrait(
                    c,
                    who,
                    k if active else "line",
                    f,
                    t,
                    m if active else "rest",
                    loc,
                    "phone",
                    2.29,
                    410 + 95 * i,
                    712,
                )
            c.restore()
        box(c, 0, 920, 1080, 19, NAVY)
        box(c, 0, 927, 1080, 4, GOLD)
    elif k == "hold" and t > 0.66:
        phone(c, (1 - t) * 0.78, True)
    else:
        portrait(
            c,
            "godfather" if k == "radio" else "father",
            k,
            f,
            t,
            m,
            1 if k == "radio" else 4,
            "phone",
            2.6 + 0.26 * t,
            432,
        )


hall = skia.Image.open(str(ROOT / "art/hall.png"))


def entrance(c, f, early):
    # Three marks are visible even with the phone muted.
    intervals = (
        [(66, 73), (79, 86), (96, 116)] if early else [(8, 15), (22, 29), (39, 65)]
    )
    active = any(a <= f < b for a, b in intervals)
    n = f - 53 if early else f
    if not early and f >= 66 and f < 107:
        setting(c, 7, 0.75)
        actor(
            c,
            "father",
            "silence",
            f - 65,
            0.22 + 0.004 * (f - 66),
            "rest",
            "",
            1.78,
            802,
            769,
        )
        actor(
            c,
            "hero",
            "threat",
            f - 65,
            0.28 + 0.005 * (f - 66),
            "rest",
            "phone",
            1.89,
            233,
            846,
        )
        table(c, 1456)
        return
    if not early and f >= 107:
        u = ease((f - 107) / 38)
        with joint(c, 540, 1017, 0, 2.3 + u, pivot=(523, 1218)):
            c.drawImage(hall, 0, 0, linear)
            for x in [449, 579]:
                path = skia.Path().addOval(
                    skia.Rect.MakeXYWH(x - 152 * (1 - u), 1262, 96, 22)
                )
                c.drawPath(
                    path,
                    skia.Paint(
                        Color=0xEE211425,
                        AntiAlias=True,
                        MaskFilter=skia.MaskFilter.MakeBlur(
                            skia.BlurStyle.kNormal_BlurStyle, 4
                        ),
                    ),
                )
        c.drawColor((int(255 * ease((f - 137) / 8)) << 24) | 0x0A1020)
        return
    zoom = 2.0 + 0.12 * ease(n / 68) if early else 1.31 + 0.13 * ease(n / 65)
    with joint(
        c,
        540 + int(active) * sin(f * 2) * 3,
        951,
        0,
        zoom,
        pivot=((298 if early else 437), (480 if early else 731)),
    ):
        c.drawImage(hall, 0, 0, linear)
        if active:
            for j in range(3):
                c.drawArc(
                    skia.Rect.MakeXYWH(
                        111 - j * 13, 373 - j * 12, 116 + j * 26, 139 + j * 24
                    ),
                    -46,
                    82,
                    False,
                    paint(GOLD, 3),
                )
    if early:
        c.drawColor(0x32FFAD38)
    for j, (a, b) in enumerate(intervals):
        x = [313, 430, 547][j]
        box(
            c,
            x,
            1153,
            90 if j != 2 else 220,
            32,
            GOLD if f >= a else "706057",
            16,
            5,
            NAVY,
        )
    if not early:
        if f >= 8:
            text(
                c,
                "ДВА КОРОТКИХ" if f < 39 else "ОДИН ДЛИННЫЙ",
                530,
                1293,
                56,
                IVORY,
                10,
            )


def recut(c, k, f, t, m):
    if k == "secret":
        if f < 52:
            portrait(c, "father", "bike", f, t, m, 4, "point", 2.52 + 0.2 * t)
        elif f < 117:
            entrance(c, f, True)
        else:
            two(c, "bike", f - 110, t, m, 4, False)
        return
    if k == "bell":
        entrance(c, f, False)
        return
    if k.startswith("prev_"):
        if k == "prev_loss":
            if f < 33:
                direct.compose(c, "loss", f, t, "rest")
            else:
                acting.draw(c, 462 + f - 33)
        elif k == "prev_pass":
            road(c, 0.22 + 0.61 * t, t < 0.43)
        else:
            direct.compose(c, "keys", f, 0.2 + 0.65 * t, m)
        box(c, 182, 168, 716, 82, NAVY, 16)
        text(c, "В ПРОШЛОЙ СЕРИИ", 540, 226, 52, GOLD)
        return
    if k == "theft":
        if t < 0.73:
            portrait(c, "hero", k, f, t, m, 4, "point", 2.77 + 0.34 * t)
        else:
            two(c, k, f, t, m, 4)
        return
    if k == "spare" and t > 0.5:
        with joint(c, 527, 850, 0, 1.67, pivot=(750, 1232)):
            portrait(c, "father", k, f, t, m, 4, "keys")
        return
    if k == "dial":
        phone(c, t)
        return
    if k == "line" and t < 0.29:
        portrait(c, "hero", "face", f + 4, t, "rest", 4, z=3.14)
        return
    if k in ("line", "radio", "silence", "hold"):
        phone_cut(c, k, f, t, m)
        return
    if k == "book" and t > 0.42:
        if t < 0.74:
            direct.prop_shot(c, "missing", 0.28 + 0.68 * (t - 0.42) / 0.32)
            c.drawColor(0x48212A4E)
            badge(c, "2026 год")
        else:
            writing(c, (t - 0.74) / 0.26)
        return
    if k == "bike" and t > 0.53:
        setting(c, 6, t)
        badge(c, "Вчера  •  11 ноября")
        return
    if k == "beg":
        if t < 0.28:
            two(c, k, f, t, m, 4)
        else:
            portrait(c, "hero", k, f, t, m, 4, "hand", 2.9 + 0.38 * ease(t), 476)
        return
    if k == "concern":
        portrait(c, "father", k, f, t, m, 4, z=2.72 + 0.35 * t)
        return
    if k == "again":
        if t < 0.56:
            portrait(c, "hero", k, f, t, "rest", 4, z=3.34 + 0.42 * ease(t))
        else:
            acting.draw(c, 485 + int(50 * (t - 0.56) / 0.44))
            c.drawColor(0x36EB9433)
        return
    if k == "promise" and t > 0.53:
        two(c, k, f, t, m, 4, False)
        return
    if k == "desk" and t < 0.35:
        portrait(c, "hero", "face", f, t, "rest", 5, z=2.95)
        return
    if k == "food" and t > 0.42:
        two(c, k, f, t, m, 5, False)
        return
    if k == "deal" and t < 0.44:
        two(c, k, f, t, m)
        return
    if k == "echo":
        setting(c, 0, t)
        debt(c, 0.6)
        with joint(c, 489, 1118, -3, 1.44):
            signature(c, 0, 0, ease(t * 2))
        c.drawColor(0x55452D46)
        badge(c, "2026 год")
        return
    if k in ("snap", "startle", "stay", "joke", "note"):
        left = k in ("snap", "stay", "note")
        if (
            (k == "snap" and t > 0.63)
            or (k == "stay" and 0.39 < t < 0.7)
            or (k == "joke" and t < 0.55)
            or (k == "note" and t > 0.61)
        ):
            two(c, k, f, t, "rest" if k == "note" else m, 5, left)
        elif k == "joke" and t > 0.81:
            direct.cabin(c, 0.52)
            direct.prop_shot(c, "lights", 0.48 + 0.2 * (t - 0.81) / 0.19)
        elif k == "note" and t < 0.32:
            portrait(c, "friend", "joke", f, t, "rest", 5, z=2.88)
        else:
            z = 3.31 - 0.53 * t if k in ("snap", "startle") else 2.55 + 0.45 * t
            portrait(
                c,
                "hero" if left else "friend",
                k,
                f,
                t,
                "rest" if k == "note" else m,
                5,
                {
                    "snap": "hand",
                    "startle": "offer",
                    "stay": "hand",
                    "joke": "point",
                }.get(k, ""),
                z,
            )
        return
    if k == "mirror":
        if t < 0.38:
            setting(c, 3, t)
            c.drawColor(0x99142245)
            badge(c, "Вечер  •  12 ноября")
        elif t < 0.76:
            portrait(c, "father", "home", f, t, "rest", 7, "sheet", 2.36)
        else:
            portrait(c, "father", "mirror", f, t, "rest", 7, z=3.43)
        return
    if k == "paper" and 0.18 < t < 0.47:
        setting(c, 6, t)
        return
    if k == "fuel" and t > 0.69:
        portrait(c, "hero", "same", f, t, "rest", 7, z=3.18)
        return
    if k == "same" and t < 0.6:
        portrait(c, "hero", k, f, t, m, 7, z=3.1)
        return
    if k == "reveal":
        slips(c, k, t)
        text(c, "СЕГОДНЯ 12 НОЯБРЯ", 540, 292, 52, GOLD, 12)
        return
    if k == "window2":
        if t < 0.62:
            exterior(c, t / 0.62, f)
        else:
            with joint(c, 540 + 6 * sin(2 * f), 938, 0, 1.04, pivot=(540, 930)):
                phone(c, 0, True)
                c.drawColor(0x45392448)
        return
    if k in ("hello", "caller", "lie", "threat"):
        if k == "threat" and t > 0.43:
            exterior(c, (t - 0.43) / 0.57, f, True)

        elif k == "caller" and 0.44 < t < 0.76:
            slips(c, "end", t)
        else:
            z = {"hello": 2.53, "caller": 2.68, "lie": 2.79, "threat": 3.38}[k]
            portrait(
                c,
                "hero",
                k,
                f,
                t,
                "rest" if k in ("caller", "threat") else m,
                7,
                "phone",
                z + 0.17 * t,
                401,
            )
        return
    compose(c, k, f, t, m)


def draw(c, n):
    shot = scenes[bisect_right(starts, n) - 1]
    f = n - shot["start"]
    t = f / (shot["end"] - shot["start"] - 1)
    shape = shot["mouth"][f] if f < len(shot["mouth"]) else "rest"
    recut(c, shot["id"], f, t, shape)
    split = (shot["id"] == "radio" and t > 0.57) or (
        shot["id"] == "silence" and t < 0.56
    )
    for a, b, sub in subtitles():
        if a <= n < b:
            lines = sub.splitlines()
            size = min(
                63, int(900 * 60 / max(font(60).measureText(line) for line in lines))
            )
            for j, line in enumerate(lines):
                text(
                    c,
                    line,
                    513,
                    (948 + 38 * (len(lines) - 1) if split else 1482)
                    - 76 * (len(lines) - 1 - j),
                    size,
                    IVORY if j == 0 else GOLD,
                    13,
                )
            break


starts = [s["start"] for s in scenes]
N = scenes[-1]["end"]


def sheet(fraction=0.55):
    from PIL import Image

    out = Image.new("RGB", (1800, 320 * ((len(scenes) + 9) // 10)))
    for j, s in enumerate(scenes):
        frame = skia.Surface(180, 320)
        c = frame.getCanvas()
        c.scale(1 / 6, 1 / 6)
        draw(c, s["start"] + int(fraction * (s["end"] - s["start"])))
        out.paste(
            Image.fromarray(
                frame.makeImageSnapshot().toarray(
                    colorType=skia.ColorType.kRGBA_8888_ColorType
                )
            ),
            (j % 10 * 180, j // 10 * 320),
        )
    out.save("work/e2/check.jpg", quality=92)


if __name__ == "__main__":
    sheet()
