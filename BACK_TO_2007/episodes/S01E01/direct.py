"""Episode-specific animation. Local frame clocks are driven by the dialogue edit."""

import json
from functools import lru_cache
from bisect import bisect_right
from math import sin, pi
from pathlib import Path
import skia
import acting
from actors import torso, arm, palm
from art.driver import hand
from drawing import Pen, paint
from faces import face, models, P
from layers import Model
from studio import blink, joint
from props import (
    box,
    text,
    badge,
    notebook,
    salt,
    truck,
    disc,
    print_photo,
    watch,
    keyring,
    grip,
    font,
    NAVY,
    IVORY,
    GOLD,
    SKIN,
)

ROOT = Path("episodes/S01E01")
scenes = json.loads((ROOT / "timeline.json").read_text())


@lru_cache(None)
def subtitles():
    return json.loads(Path("work/ep/subs.json").read_text())


rooms = skia.Image.open(str(ROOT / "art/rooms.png"))
linear = skia.SamplingOptions(skia.FilterMode.kLinear)
for who, coat in [("adult", "34384e"), ("godfather", "8b4e30")]:
    P[who] = {"jacket": coat, "skin": SKIN}
    models[who] = Model(who, SKIN)


def ease(u):
    v = max(0, min(1, u))
    return v * v * (3 - 2 * v)


def bg(c, index, pan=0):
    if index == 4:
        c.drawImageRect(
            acting.bg, skia.Rect.MakeLTRB(-132 + pan, -26, 1232 + pan, 2000), linear
        )
    else:
        left = rooms.width() / 4 * index
        c.drawImageRect(
            rooms,
            skia.Rect.MakeXYWH(left + 3, 4, 436, 875),
            skia.Rect.MakeLTRB(-73 + pan, -160, 1153 + pan, 2110),
            linear,
        )


def clothes(c, name):
    if name in ("father", "hero"):
        torso(c, name)
        return
    s = Pen(c).shape
    suit = P[name]["jacket"]
    s(
        "M-196 540 L-191 241 Q-193 167 -67 130 L68 130 Q180 166 190 242 L196 540Z",
        suit,
        8,
    )
    s("M-73 115 L72 115 L67 203 L-76 203Z", SKIN, 7)
    if name == "adult":
        s("M-60 167 Q-4 197 61 167 L18 318 L-15 318Z", "453a41", 6)
        for side in (-1, 1):
            with joint(c, 0, 0, 0, side, 1):
                s("M18 224 L76 146 Q146 159 175 194 L159 224Z", "f08139", 6)
                s("M50 143 L80 124 L112 188 L67 187 L25 238Z", suit, 6)
                s("M50 249 L133 249", w=14, ink="e5dbc6")
        s("M0 311 L0 529", w=6)
    else:
        s("M-83 128 L0 223 L82 130 L4 397Z", "c5c6cd", 7)
        for side in [-1, 1]:
            with joint(c, 0, 0, 0, side, 1):
                s("M0 388 Q40 189 80 136 L110 156 Q77 265 0 388Z", "ac6841", 6)
                s("M7 222 L35 199 L59 224", w=5)
        s("M0 390 L0 530", w=6)


def pose(c, name, key, f, t, shape, prop="", scale=2.38, x=520, y=713):
    """Body follows a glance. A prop is attached to one moving wrist."""
    dad = name in ("father", "godfather")
    d = -1 if dad else 1
    startled = key in (
        "freeze",
        "keys",
        "lights",
        "rumble",
        "pass",
        "loss",
        "wake",
        "voice",
        "number",
    )
    sad = key in (
        "loss",
        "stop",
        "deadline",
        "evicted",
        "take",
        "debt",
        "days",
        "missing",
    )
    smile = (
        11 if key in ["salt", "bills", "game", "salt2", "leave"] else (-7 if sad else 0)
    )
    beat = ease((t - 0.05) / 0.12) - 0.55 * ease((t - 0.46) / 0.35)
    gaze = ease((f - 4) / 3)
    tilt = ease((f - 7) / 10)
    lift = ease((f - 10) / 15)
    lid = (
        blink(f, [int(32 + len(key) * 2), 86, 146])
        if not startled
        else blink(f, [6, 70])
    )
    if key == "wake":
        lid = max(lid, 1 - ease((f - 10) / 16))
    if key == "loss":
        lid = max(lid, 0.55 * ease(t))
    glance = -9 if startled else 5
    look = (d * (11 * gaze - 2 + 3 * sin(f * 0.064)), 8 + (glance - 8) * gaze)
    if prop in ("book", "keys", "phone", "disc", "salt") and t > 0.42:
        down = ease((t - 0.42) / 0.07) - ease((t - 0.79) / 0.04)
        look = (look[0] * (1 - down) + 6 * down, look[1] * (1 - down) + 14 * down)
    with joint(c, x, y, 0, scale):
        breathe = sin(f * 0.075) * 2
        by = breathe + lift * (6 if sad else -4)
        hx = 8 * d * tilt - 3 * d * beat
        hy = by + 4 * sin(f * 0.11) + (-10 if startled else 7) * beat
        with joint(c, 0, by):
            clothes(c, name)
        arm(c, name, (-130, 197 + by), (-172, 310 + by), (-158, 430 + by))
        with joint(c, hx, hy, (-5 if startled else 6) * d * tilt + sin(7 * t) * 3):
            face(
                c,
                name,
                d * (0.15 + 0.45 * tilt),
                look,
                lid,
                (10 if startled else 4) * beat,
                (12 if sad else -5 if key == "ask" else 4) * beat,
                shape,
                smile,
                0.9 * ease(t) if key in ("loss", "deadline") else 0,
                1.3 * sin(7 * t),
            )
        rise = ease((t - 0.03) / 0.41)
        if prop == "phone":
            rx = 169 - 20 * rise
            ry = 269 - 216 * rise
        elif prop in ("book", "disc"):
            rx = 87 - 27 * rise
            ry = 364 - 129 * rise
        elif prop in ("keys", "salt"):
            rx = 90 - 43 * rise
            ry = 277 - 101 * rise
            if prop == "keys":
                rx += 43
                ry -= 58 * rise
            if key == "freeze":
                ry += 33 * sin(pi * ease((t - 0.37) / 0.26))
        elif prop == "reach":
            rx = 128 - 32 * rise
            ry = 319 - 106 * rise + 14 * sin(6 * t)
        else:
            rx = 140 + 12 * sin(6 * t)
            ry = 409 + by
        arm(c, name, (134, 196 + by), (181 - 26 * rise, 325 - 74 * rise), (rx, ry))
        if prop == "reach":
            palm(c, rx, ry, -44 + 31 * beat, SKIN, 0.2)
        elif prop == "phone":
            with joint(c, rx, ry, -8):
                box(c, -36, -89, 66, 136, "212633", 10, 5)
                Pen(c).oval(-18, -70, 8, 8, "7c8ea0")
                palm(c, 5, 45, 2, SKIN, 0.92)
        elif prop in ("book", "disc"):
            with joint(c, rx - 53, ry - 8, 8 * sin(4 * t), 0.55):
                (notebook if prop == "book" else disc)(c)
            palm(c, rx, ry + 38, 12, SKIN, 0.9)
        elif prop in ("keys", "salt"):
            with joint(c, rx, ry, -9 + sin(t * 5) * 7, 0.87):
                grip(
                    c,
                    0,
                    0,
                    0,
                    lambda: (
                        keyring(c, 23 * sin(15 * t) * (1 - t))
                        if prop == "keys"
                        else salt(c)
                    ),
                )


def debt(c, t):
    with joint(c, 540, 1210 - 280 * ease(t * 3), -6 + 8 * t, 1):
        box(c, -385, -200, 770, 400, "f7edcf", 15, 9)
        text(c, "ДОГОВОР ПОРУЧИТЕЛЬСТВА", 0, -108, 38, NAVY)
        for j in range(3):
            box(c, -305, -76 + 28 * j, 585 - j * 30, 8, "b8b2a1")
        with joint(c, 0, 78, -3, 1 + 0.33 * (1 - ease((t - 0.14) / 0.21))):
            text(c, "5 000 000 ₽", 0, 34, 88, "b33930")


def cabin(c, t):
    c.clear(0xFF263048)
    for i in range(8):
        x = i * 188 - 100
        box(c, x, 260 + 87 * (i % 3), 172, 850, "404c67")
        for j in range(3):
            for k in range(5):
                box(
                    c,
                    x + 10 + 53 * j,
                    293 + 87 * (i % 3) + 110 * k,
                    30,
                    61,
                    "d09f64" if (i + j + k) % 4 == 0 else "303f5a",
                )
    s = Pen(c).shape
    s("M0 0 L1080 0 L1080 271 L884 212 L104 281 L0 882Z", NAVY, 12)
    s("M0 1090 Q460 883 1080 1020 L1080 2000 L0 2000Z", "252637", 10)
    for j in range(30):
        x = (j * 117 + 11) % 1120
        y = (j * 223 + t * 530) % 780 + 220
        s(f"M{x} {y} l".replace(" l", "") + f" L{x - 12} {y + 65}", w=3, ink="637187")
    for x in [220, 650]:
        Pen(c).oval(x, 1370, 190, 190, NAVY, 7, "e1a355")
        with joint(c, x, 1370, 26 * sin(t * 4)):
            s("M0 0 L-90 -91", w=10, ink="e6643c")


def prop_shot(c, key, t):
    s, o = Pen(c).shape, Pen(c).oval
    if key in ("mileage", "sunday"):
        c.clear(0xFF9F6545)
        for j in range(8):
            box(c, 0, j * 251, 1080, 5, "855139")
        with joint(c, 530, 880, -6 + 7 * t, 1.7 + 0.23 * t):
            notebook(c, True, t if key == "sunday" else 0)
            yy = -55 + 214 * ease(t)
            with joint(c, 202, yy + 59, -45):
                from actors import cheek

                cheek(c, 0, 0, 11)
    elif key in ("photo", "mirror", "reflect"):
        with joint(c, 510, 1182, 8, 1.86):
            notebook(c)
        move = ease(t * 1.6) if key == "photo" else 1
        z = (
            0.78 + 0.38 * move
            if key == "photo"
            else 1.17 + 0.27 * t
            if key == "mirror"
            else 1.65 + 0.84 * t
        )
        x = 530 - (370 + 156 * t if key == "reflect" else 0)
        with joint(c, x, 1325 - 467 * move, 8 - 13 * move + 3 * t, z):
            print_photo(c)
            with joint(c, 337, 256, -16):
                box(c, -28, 2, 57, 185, SKIN, 14, 5)
                box(c, -53, 71, 107, 820, "34384e", 12, 6)
                palm(c, 0, 0, 0, SKIN, 0.66)
    elif key == "lights":
        o(540, 1120, 634, 634, None, 87, "151925")
        v = ease(t / 0.63)
        for side in [-1, 1]:
            x = 540 + side * (85 + 261 * v)
            for r, color in [(120, "c7a670"), (90, "ffe399"), (64, "fffae1")]:
                o(x, 638 + 60 * v, r * (0.3 + 2 * v), r * (0.3 + 2 * v), color)
        if t > 0.55:
            a = max(0, min(1, (t - 0.55) * 13, 1 - (t - 0.64) * 5))
            c.drawColor((int(a * 255) << 24) | 0xFFF9D1)
        if t > 0.65:
            for i in range(11):
                with joint(c, 580, 756, 33 * i):
                    s(
                        "M0 0 L35 177 L-15 207 L27 480 L-14 799 M-15 207 L-126 295",
                        w=5,
                        ink="e2edf9",
                    )
        if t > 0.79:
            c.drawColor((int(255 * ease((t - 0.79) / 0.21)) << 24) | 0x101324)
    elif key == "missing":
        c.clear(0xFF353542)
        for j in range(8):
            with joint(c, 0, 300 + j * 220, 16):
                box(c, -400, 0, 2000, 14, "434653")
        lift = ease((t - 0.57) / 0.38)
        with joint(c, 600 + 700 * lift, 856 - 480 * lift, 12 + 29 * lift, 2.0):
            notebook(c)
            e = ease(t / 0.5)
            with joint(c, -45 - 290 * (1 - e), 90 + 393 * (1 - e), 25, 0.94):
                hand(c, False)
        if t > 0.86:
            c.drawColor((int(255 * ease((t - 0.86) / 0.14)) << 24) | 0x111425)
    elif key in ("date", "deadline", "days"):
        with joint(c, 519, 808, -6 + 5 * t, 1.04 + 0.09 * sin(pi * t)):
            box(c, -383, -410, 780, 879, "715241", 22, 9)
            box(c, -365, -400, 746, 826, "ffefc9", 11, 8)
            box(c, -365, -400, 746, 169, "b44736", 9, 7)
            for x in (-252, 261):
                box(c, x, -454, 39, 105, "afaba3", 15, 6)
            text(c, "НОЯБРЬ  2007" if key == "date" else "ФЕВРАЛЬ  2008", 4, -282, 76)
            text(c, "12" if key == "date" else "13", 0, 110, 374, NAVY)
            text(c, "ПОНЕДЕЛЬНИК" if key == "date" else "СРЕДА", 8, 228, 60, NAVY)
            if key != "date":
                c.drawArc(
                    skia.Rect.MakeXYWH(-290, -191, 583, 384),
                    -140,
                    350 * ease(t * 2),
                    False,
                    paint("be4536", 14),
                )
        if key == "days":
            c.drawColor(0xBB161B30)
            with joint(c, 540, 877, -4, 1 + 0.25 * (1 - ease(t * 4))):
                text(c, "93", 0, 18, 454, GOLD, 24)
                text(c, "ДНЯ", 0, 230, 202, IVORY, 17)
    elif key in ("coins", "scar"):
        with joint(c, 502, 948 - 93 * ease(t * 2), -7 + 10 * t, 3.54):
            box(c, -57, 35, 121, 220, SKIN, 21, 6)
            box(c, -76, 126, 164, 258, "3b5040", 14, 7)
            with joint(c, 0, 63, 0, 2.43):
                palm(c, 0, 0, 0, SKIN, 0.26)
            s(
                "M-33 -40 Q-8 -14 24 -19 M-17 -34 L-7 -44 M4 -20 L6 -32",
                w=4,
                ink="b35847",
            )
            if key == "scar":
                with joint(c, 4, 103, 3, 0.78):
                    watch(c)
            else:
                for i, (x, y, n) in enumerate(
                    [(-38, -51, 10), (19, -52, 5), (-13, -3, 2), (39, 7, 1)]
                ):
                    v = ease((t - i * 0.11) * 6)
                    o(x, y - 410 * (1 - v), 26, 26, GOLD if n == 10 else "ced1c2", 3)
                    text(c, str(n), x, y + 8 - 410 * (1 - v), 22, NAVY)


def road(c, t, close=False):
    bg(c, 3, 44 - 88 * t)
    z = 1.65 if close else 0.91
    with joint(
        c,
        (431 + 394 * t if close else -496 + 2150 * t),
        1286 - 188 * close + 4 * sin(39 * t),
        0,
        z,
    ):
        truck(c, t * (156 if close else 1480), True)
    for i in range(75):
        Pen(c).oval(
            (i * 177 - 135 * t) % 1080, (i * 323 + 355 * t) % 1920, 4, 5, "fff7e2"
        )


def compose(c, key, f, t, shape):
    if key == "kitchen":
        acting.draw(c, f)
        return
    if (
        key == "truck"
        or (key == "pass" and t > 0.46)
        or (key == "mileage" and t < 0.29)
    ):
        road(
            c,
            t
            if key == "truck"
            else ((t - 0.46) / 0.54 * 0.4 + 0.6 if key == "pass" else t / 0.29),
            key == "truck",
        )
        return
    if key in ["call", "lights", "photo", "mirror", "reflect"]:
        cabin(c, t)
    elif key not in ["mileage", "sunday", "missing"]:
        loc = (
            0
            if key in ["evicted", "debt", "box", "found"]
            else 1
            if key in ["visit", "ask", "reply", "leave", "take"]
            else 2
            if key
            in [
                "wake",
                "room",
                "voice",
                "date",
                "scar",
                "game",
                "rumble",
                "window",
                "pass",
            ]
            else 4
        )
        bg(c, loc, 57 - 114 * t)
    if key in ["box", "room"]:
        if key == "box":
            with joint(c, 538, 1380, 0, 1.05 + 0.22 * t, pivot=(538, 1380)):
                bg(c, 0, 30 - 60 * t)
        elif t > 0.23:
            a = ease((t - 0.53) / 0.34)
            with joint(
                c, 543, 849, 0, 1.88 + 0.3 * t, pivot=(304 + 283 * a, 1010 - 553 * a)
            ):
                bg(c, 2, 0)
        return
    if (
        key
        in "photo mirror reflect lights missing date scar days coins mileage sunday".split()
        or (key == "deadline" and t < 0.57)
    ):
        prop_shot(c, key, t)
        return
    name = (
        "adult"
        if key in ["evicted", "debt", "found", "ask", "take", "call"]
        else "godfather"
        if key in ["visit", "reply", "leave"]
        else "father"
        if key in ["salt", "salt2", "bus", "number", "keys", "bills"]
        else "hero"
    )
    if (
        key
        not in "ask take call reply leave salt salt2 voice stop bills window bus number pass keys".split()
    ):
        shape = "rest"
    prop = dict(
        salt="reach",
        salt2="reach",
        freeze="salt",
        evicted="keys",
        found="book",
        ask="book",
        reply="book",
        take="book",
        call="phone",
        game="disc",
        keys="keys",
        leave="reach",
        bills="reach",
        voice="reach",
    ).get(key, "")
    z = 2.38 + 0.23 * ease(t)
    if key in ["loss", "deadline", "pass", "bus", "take", "number", "voice", "rumble"]:
        z = 3.33 + 0.52 * ease(t)
    if key == "debt" and t > 0.4:
        debt(c, (t - 0.4) / 0.6)
        return
    if key == "reply" and 0.27 < t < 0.56:
        prop_shot(c, "sunday", (t - 0.27) / 0.29)
        return
    y = 718
    if key == "call":
        z = 2.91
    if key == "wake":
        y += 498 * (1 - ease(t * 1.6))
    pose(
        c,
        name,
        key,
        f,
        t,
        shape,
        prop,
        z,
        566 if name in ["father", "godfather"] else 487,
        y,
    )
    if key == "evicted":
        badge(c, "Вчера  /  2026 год")
    if key == "wake":
        Pen(c).shape(
            "M-25 1330 Q220 1470 578 1360 Q860 1260 1110 1390 L1110 2000 L-25 2000Z",
            "5b7885",
            10,
        )
    elif key == "call":
        Pen(c).oval(249, 1837, 496, 497, None, 85, "1c2231")
        badge(c, "20:17")
    elif key == "found":
        box(c, -80, 1490, 1360, 520, "b78051", 0, 10)
        box(c, 407, 1490, 147, 515, "e9ba7e", 0, 6)
    elif z < 3:
        acting.table(c, 1585)
    if key == "keys" and t > 0.61:
        zoom = ease((t - 0.61) / 0.18)
        with joint(
            c, 540, 900, 0, 1 + zoom, pivot=(540 + 225 * zoom, 900 + 214 * zoom)
        ):
            bg(c, 4)
            pose(c, name, key, f, t, shape, prop, z, 566, y)
            acting.table(c, 1585)
    if key == "keys" and t > 0.76:
        c.drawColor((int(255 * ease((t - 0.85) / 0.15)) << 24) | 0x101324)


def draw(c, n):
    shot = scenes[bisect_right(starts, n) - 1]
    f = n - shot["start"]
    t = f / (shot["end"] - shot["start"] - 1)
    shape = shot["mouth"][f] if f < len(shot["mouth"]) else "rest"
    compose(c, shot["id"], f, t, shape)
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
                    1482 - 76 * (len(lines) - 1 - j),
                    size,
                    IVORY if j == 0 else GOLD,
                    13,
                )
            break


starts = [s["start"] for s in scenes]
N = scenes[-1]["end"]


def sheet(fraction=0.55):
    from PIL import Image

    out = Image.new("RGB", (1800, 1280))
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
    out.save("work/ep/check.jpg", quality=92)


if __name__ == "__main__":
    sheet()
