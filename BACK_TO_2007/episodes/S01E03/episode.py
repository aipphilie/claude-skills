"""Галочка. All timings refer to the dialogue edit at 30 fps."""

from pathlib import Path
from bisect import bisect_right
from math import sin, cos, pi
import json
import skia
import acting, direct, stage as st
from stage import actor, setting, table
from actors import arm, palm
from studio import joint
from drawing import Pen, paint
from props import text, box, font, GOLD, IVORY, SKIN, NAVY, badge
from direct import ease, linear

ROOT = Path("episodes/S01E03")
scenes = json.loads((ROOT / "timeline.json").read_text())
subs = json.loads(Path("work/e3/subs.json").read_text())
atlas = skia.Image.open(str(ROOT / "art/stairs.png"))
H, F, D = "hero", "friend", "father"


def landing(c, t, below=False):
    w = atlas.width() / 2
    u = 53 - 106 * t
    c.drawImageRect(
        atlas,
        skia.Rect.MakeXYWH(w * below + 5, 6, w - 10, atlas.height() - 12),
        skia.Rect.MakeLTRB(-65 + u, -240, 1145 + u, 2180),
        linear,
    )


def door(c, u=0):
    c.drawImageRect(
        st.hall, skia.Rect.MakeLTRB(-160 - 1250 * u, -30, 1240 - 1250 * u, 1950), linear
    )


def gleam(c, x, y, u):
    with joint(c, x, y, 39 * u, 0.01 + sin(pi * ease(u))):
        Pen(c).shape(
            "M0 -148 Q4 -8 93 0 Q4 8 0 148 Q-4 8 -93 0 Q-4 -8 0 -148Z", "fffce5", 0
        )


def carton(c, t, close=False):
    landing(c, t, True)
    p = Pen(c)
    with joint(
        c,
        540,
        970,
        -6,
        2.4 + 0.62 * t if close else 0.95 + 0.24 * t,
        pivot=(185, 85) if close else (0, 0),
    ):
        p.oval(0, 272, 498, 97, "24212a")
        p.shape("M-339 -206 L-103 -332 L383 -254 L292 -133Z", "674334", 9)
        p.shape("M-339 -206 L-400 -366 L-183 -482 L-103 -332Z", "be8650", 8)
        p.shape("M-103 -332 L-103 -98 L-335 -24 L-339 -206Z", "533833")
        p.shape("M-339 -206 L292 -133 L302 313 L-337 212Z", "b07b4d", 10)
        p.shape("M292 -133 L383 -254 L402 152 L302 313Z", "6c4537", 9)
        p.shape("M383 -254 L471 -184 L421 -72 L292 -133Z", "cc915a")
        p.shape("M-339 -206 L292 -133 L222 -25 L-456 -106Z", "dfab70", 8)
        p.shape("M-327 -77 L222 -25 L292 -133 L294 -95 L244 2 L-327 -46Z", "895338", 0)
        p.shape("M-79 -177 L-9 -168 L-89 -65 L-168 -76Z", "ecc185", 0)
        p.shape("M-292 176 L-292 -17 L33 19 L33 215Z", None, 8, "663d2e")
        p.shape("M-252 129 L-252 13 L-51 38 L-51 152Z", None, 9, "663d2e")
        for i in range(3):
            p.oval(-12, 63 + i * 34, 9, 10, "663d2e")
        p.shape(
            "M141 53 L165 37 L213 44 L234 87 L209 126 L175 137 L135 105Z",
            "271e28",
            6,
            "dfad77",
        )
        p.shape("M126 6 L242 25 L238 54 L120 39Z", "24202a")
        if close:
            gleam(c, 211, 65, t)
        else:
            with joint(c, 70, 452, -16, 0.54):
                shard(c, t)


def shard(c, t):
    p = Pen(c)
    p.shape("M-140 43 L-99 -41 L-9 -78 L118 -49 L52 21 L-12 54Z", "6391aa", 7)
    p.shape("M-84 -32 L-4 -64 L47 -54 L-51 3Z", "e3fffc", 0)
    p.shape("M-137 19 L-54 4 L68 -35 L48 37 L-103 70 L-149 53Z", "221e29", 6)
    p.shape("M-94 36 L42 -6", None, 5, "615467")
    gleam(c, 42, -52, t)


def car(c, spin):
    p = Pen(c)
    p.shape(
        "M-158 38 L-163 -19 L-130 -29 L-91 -83 Q-34 -107 30 -83 L88 -30 Q155 -30 166 4 L162 39Z",
        "cd2a2a",
        9,
    )
    p.shape(
        "M-110 -28 L-81 -70 L-37 -77 L-35 -28Z M-20 -77 Q26 -77 66 -29 L-19 -29Z",
        "91cbda",
        6,
    )
    p.shape("M-151 -8 L157 -6 L161 9 L-151 10Z", GOLD, 0)
    p.shape("M131 -15 L154 -12 L161 1 L143 3Z", IVORY, 3)
    p.oval(-6, 9, 34, 32, IVORY, 4)
    text(c, "7", -6, 27, 51, NAVY)
    for x in (-97, 103):
        p.oval(x, 40, 41, 41, "302635", 5)
        p.oval(x, 40, 22, 22, "a5b7bc", 4)
        with joint(c, x, 40, spin):
            p.shape("M-16 0 L16 0 M0 -16 L0 16", None, 6, "544652")


def gift(c, t, closed=False):
    p = Pen(c)
    a = 0 if closed else ease((t - 0.1) * 2.5)
    with joint(c, 508, 925 - 65 * a, 9 - 17 * a, 1.93 + 0.26 * a):
        p.shape(
            "M454 64 L224 39 Q126 -102 24 -85 L-141 -75 Q-226 -59 -211 56 Q-187 157 19 161 L210 144 L454 221Z",
            SKIN,
            7,
        )
        p.shape("M261 20 L434 13 L434 285 L215 190Z", "9e2f2c", 8)
        p.shape("M254 11 L304 14 L262 202 L207 189Z", "592330", 6)
        if a > 0.08:
            with joint(c, -9, 16 - 45 * a, 0, 0.92 * a):
                car(c, a * 110)
        for i in range(4):
            with joint(c, -172 + i * 77, 74 + 9 * sin(i), -16 + 8 * i, 1, 1 - 0.67 * a):
                p.shape(
                    "M-39 16 L-39 -136 C-36 -179 33 -179 38 -131 L41 19 Q8 64 -39 16Z",
                    SKIN,
                    6,
                )
                p.shape("M-22 -83 Q0 -78 19 -87", None, 3, "c47b58")
        with joint(c, 180, 28, 60 * (1 - a)):
            p.shape("M40 43 Q74 1 32 -80 C-1 -145 -59 -106 -41 -54 L-20 1", SKIN, 7)


def race(c, t, f):
    c.clear(0xFF171933)
    p = Pen(c)
    box(c, 25, 350, 1030, 1040, "394354", 87, 15)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(70, 405, 940, 881))
    box(c, 65, 400, 960, 891, "ef8271")
    p.oval(570, 661, 146, 146, "ffdd84")
    for j in range(20):
        x = 54 * j
        box(c, x, 730 - 136 * abs(sin(j * 2.7)), 55, 230, "563e69")
    box(c, 66, 761, 950, 593, "397695")
    p.shape("M444 760 L638 760 L1240 1308 L-146 1308Z", "36334d", 9)
    for j in range(10):
        v = ((j + f * 0.41) % 10 / 10) ** 2
        y = 770 + 530 * v
        for s in [-1, 0, 1]:
            x = 540 + s * (100 + 556 * v)
            box(c, x - 6 - 16 * v, y, 13 + 30 * v, 8 + 60 * v, IVORY if not s else GOLD)
    with joint(
        c,
        526 + 93 * sin(13 * t) + 692 * ease((t - 0.56) * 3),
        1081 - 196 * sin(pi * ease((t - 0.6) * 3)),
        338 * ease((t - 0.61) * 3),
        0.91,
    ):
        car(c, 33 * f)
    text(c, "07     /     07", 278, 523, 56, IVORY, 7)
    for y in range(410, 1290, 8):
        box(c, 64, y, 950, 2, "41304d")
    c.restore()


def listshot(c, t, mark=False):
    st.wood(c)
    with joint(c, 549, 884, -6, 1 + 0.11 * t):
        box(c, -493, -813, 986, 1610, "f4e3ba", 7, 7)
        for i in range(-7, 8):
            box(c, -482, i * 104, 961, 3, "b6b59e")
        for y, s in [(-240, "САДОВАЯ,  14"), (-44, "кв. 38"), (163, "кв. 41    ЛЁХА")]:
            if y > 0 and not mark:
                continue
            text(c, s, -53, y, 69, "353852")
        if mark:
            path = skia.Path().moveTo(255, 111).lineTo(301, 171).lineTo(425, -13)
            measure = skia.PathMeasure(path, False)
            dst = skia.Path()
            if measure.getSegment(
                0, measure.getLength() * ease((t - 0.15) * 3), dst, True
            ):
                c.drawPath(dst, paint("b21820", 21))


def pair(c, f, t, hug=False):
    setting(c, 7 if hug else 2, t)
    a = ease(t * 2) if hug else 0
    for n, x, y in [(F, 848 - 103 * a, 798), (H, 225 + 119 * a, 837)]:
        actor(
            c,
            n,
            "again" if hug else "race",
            f,
            t,
            "rest" if hug else "A",
            "",
            1.72,
            x,
            y + 11 * sin(f * 0.3),
        )
    if hug:
        with joint(c, 749, 819, 0, 1.71):
            arm(
                c, F, (-122, 207), (-150 - 45 * a, 312), (-134 - 154 * a, 375 - 109 * a)
            )
            palm(c, -134 - 154 * a, 375 - 109 * a, -48 * a, SKIN, 0.47)
        with joint(c, 317, 850, 0, 1.75):
            arm(
                c,
                H,
                (105, 204),
                (151 + 46 * a, 312 - 62 * a),
                (103 + 216 * a, 346 - 143 * a),
            )
            palm(c, 103 + 216 * a, 346 - 143 * a, 51 * a, SKIN, 0.47)
    table(c, 1448)


def offer_wrist(f, t, z):
    # Local wrist coordinates from the shared offer gesture in stage.actor.
    lift = ease((t - 0.02) / 0.37)
    z += 0.16 * t
    return (
        506 + z * (153 - 125 * lift - 91 * ease(1.6 * t)),
        739 + z * (393 - 144 * lift + 3 * sin(0.13 * f)),
    )


def recut(c, k, f, t, m):
    p = Pen(c)
    if k.startswith("prev_") or k == "bell":
        if k == "prev_loss":
            if f < 33:
                direct.compose(c, "loss", f, t, "rest")
            else:
                acting.draw(c, 462 + f - 33)
        else:
            st.recut(c, k.removeprefix("prev_"), f, t, m)
        badge(c, "В ПРОШЛЫХ СЕРИЯХ")
        return

    def close(n, mood, prop="", z=2.76, x=506, voice=m, y=739):
        if (
            k
            in "hush hole who alone name scold man carry box glass find missing panic".split()
        ):
            z = max(3.21, z)
            y = 783
        actor(c, n, mood, f, t, voice, prop, z + 0.16 * t, x, y)
        if y + z * 381 < 1920:
            table(c, int(y + z * 381))

    if k in "hush hole who alone name lock crash".split():
        door(c)
    elif (
        k
        in "outside scold man carry box stairs empty glass find missing panic back".split()
    ):
        landing(c, t, k in ("empty", "glass", "find", "missing"))
    elif k in "game bridge hit stop where hint".split():
        setting(c, 2, t)
        c.drawColor(0x5309274A)
    else:
        setting(c, 7, t)
    if k == "hush":
        close(D, "silence", "point")
        c.drawColor(int(111 * ease((t - 0.65) * 8)) << 24 | 0x001431)
    elif k == "hole":
        if t < 0.51:
            with joint(c, 540, 913, 0, 2 + 6 * ease(t * 2), pivot=(536, 448)):
                c.drawImage(st.hall, 0, 0, linear)
        else:
            close(D, "flinch", z=4.5 - 2 * t, x=566)
    elif k == "who":
        close(H, "threat", "phone", 2.67, 417)
    elif k == "alone":
        close(D, "radio", z=3.36)
    elif k == "outside":
        actor(c, F, "joke", f, t, m, "hand", 2.3, 539, 817)
        c.drawCircle(540, 916, 892, paint("100f18", 802))
        c.drawCircle(540, 916, 495, paint("584741", 11))
    elif k == "name":
        close(H, "relief", "", 2.7)
        badge(c, "СЕРИЯ 3   •   ГАЛОЧКА")
    elif k == "lock":
        landing(c, t)
        actor(c, F, "test", f, t, "rest", "", 2.77, 771, 796)

        door(c, ease(t * 2))
        actor(c, D, "snap", f, t, m, "hand", 2.95, -290 + 475 * ease(t * 2), 827)
    elif k == "scold":
        close(H, "snap", "point")
    elif k == "man":
        if 0.34 < t < 0.7:
            st.entrance(c, 65 + int((t - 0.34) * 160), True)
        else:
            close(F, "test", "hand", 2.62 if t < 0.4 else 3.28)
    elif k == "carry":
        close(D, "snap", z=3.47)
    elif k == "box":
        close(F, "proof", "offer")
    elif k in ("stairs", "back"):
        if k == "back" and t > 0.51:
            st.slips(c, "same", t)
            return
        phase = pi * 10 * t
        with joint(
            c, 540, 950, 6 * sin(phase / 3), 1.22, pivot=(540, 950 + 88 * cos(phase))
        ):
            landing(c, t)
            n = D if t < 0.45 and k == "stairs" else H
            actor(
                c,
                n,
                "snap",
                f,
                t,
                "rest",
                "",
                2.49,
                531 + 97 * sin(phase),
                671 + 62 * abs(sin(phase)),
            )
            with joint(c, 521, 689, 0, 2.5):
                arm(
                    c,
                    n,
                    (131, 210),
                    (171, 283),
                    (92 + 76 * sin(phase), 237 + 112 * cos(phase)),
                )
                palm(c, 92 + 76 * sin(phase), 237 + 112 * cos(phase), 31, SKIN, 1)
        for i in range(6):
            x = 320 * i - int(t * 2900) % 320
            box(c, x, 1230 + x * 0.3, 50, 960, "233b43", 9, 7)
        p.shape("M-130 1108 L1220 1513 L1220 1616 L-130 1211Z", "754233", 10)
    elif k == "empty":
        carton(c, t)
    elif k == "glass":
        close(D, "snap", "hand", 3.04)
    elif k == "find":
        if t < 0.69:
            with joint(c, 541, 949, -10, 2.5 + t):
                shard(c, t / 0.69)
        else:
            close(H, "same", z=3.48)
    elif k == "missing":
        close(D, "threat", z=3.2)
    elif k == "crash":
        landing(c, t)
        door(c, 1 - ease(t * 2.8))
        c.drawColor(int(200 * ease(t)) << 24 | 0x101324)
    elif k == "panic":
        close(H, "snap", z=3.64)
    elif k == "gone":
        st.wood(c)
        c.drawColor(0x660D1228)
        with joint(
            c, 829 - 410 * ease(t * 2), 1512 - 418 * ease(t * 2), -32 + 46 * t, 4
        ):
            arm(c, H, (40, 490), (20, 250), (0, 0))
            palm(c, 0, 0, 0, SKIN, t)
    elif k == "fist":
        close(H, "snap", "point", 3.19, 458)
    elif k == "what":
        close(F, "face", "fist", 2.76)
        x, y = offer_wrist(f, t, 2.76)
        with joint(c, x - 18, y + 42, 0, 2.16):
            arm(c, H, (-479, 21), (-156, 80), (0, 0))
            palm(c, 0, 0, 57, SKIN, 0.98)
    elif k == "show":
        if t < 0.64:
            close(H, "snap", z=3.71)
        else:
            gift(c, t, True)
    elif k == "open":
        gift(c, t)
    elif k == "toy":
        if t < 0.68:
            close(F, "again", "offer")
        else:
            gift(c, 1)
    elif k == "father":
        close(D, "concern", "sheet", 2.47)
    elif k == "blame":
        if 0.31 < t < 0.66:
            st.compose(c, "echo", f, t, "rest")
        else:
            close(H, "pocket" if t < 0.31 else "again", z=3.28)
    elif k == "sorry":
        close(H, "home", "hand")
    elif k == "reply":
        close(F, "end", z=3.02)
    elif k == "keep":
        close(F, "promise", "offer", 2.43)
        x, y = offer_wrist(f, t, 2.43)
        with joint(c, x - 104, y - 171, -9, 0.74):
            car(c, 0)
    elif k == "give":
        pair(c, f, t, True)
    elif k == "game":
        close(F, "joke", "hand")
    elif k == "bridge":
        if t < 0.29:
            pair(c, f, t)
        else:
            race(c, (t - 0.29) / 0.71, f)
    elif k == "hit":
        close(H, "race", "point")
    elif k == "stop":
        if 0.27 < t < 0.63:
            table(c, 1020)
            with joint(c, 511, 918, 0, 2.53):
                car(c, 0)
                gleam(c, 148, -11, (t - 0.27) / 0.36)
        else:
            close(F, "flinch", z=2.76 if t < 0.4 else 3.62)
    elif k == "where":
        close(H, "same")
    elif k == "hint":
        if 0.31 < t < 0.59:
            carton(c, (t - 0.31) / 0.28, True)
        else:
            close(F, "threat", "point" if t < 0.3 else "", 3.09)
    elif k == "cut":
        if t < 0.47:
            landing(c, t, True)
            with joint(c, 541, 940, -10, 3):
                shard(c, t * 2)
        else:
            carton(c, (t - 0.47) * 2, True)
    elif k == "reason":
        close(H, "silence", "point")
    elif k == "pull":
        close(D, "concern", "hand")
    elif k == "wrong":
        close(F, "face", z=2.8 + 0.6 * t)
    elif k == "ask":
        close(D, "flinch", z=3.64)
    elif k == "answer":
        if 0.18 < t < 0.77:
            listshot(c, t)
        else:
            close(F, "home", z=3.31)
    elif k == "last":
        close(H, "threat", z=3.81)
    elif k == "voice":
        if t < 0.32:
            close(F, "again", z=3.4)
        else:
            listshot(c, (t - 0.32) / 0.68, True)
        c.drawColor((int(255 * ease((t - 0.9) * 10)) << 24) | 0x070B16)
    else:
        raise KeyError(k)


def draw(c, n):
    shot = scenes[bisect_right(starts, n) - 1]
    f = n - shot["start"]
    t = f / (shot["end"] - shot["start"] - 1)
    shape = shot["mouth"][f] if f < len(shot["mouth"]) else "rest"
    recut(c, shot["id"], f, t, shape)
    if shot["id"] in ("hole", "who", "alone", "name", "lock"):
        c.drawColor(0x43001431)
    if (
        shot["id"]
        in ("glass", "back", "panic", "gone", "stop", "where", "cut", "last", "game")
        and f < 6
    ):
        c.drawColor((int((6 - f) * 14) << 24) | 0xD1EBFF)
    split = (shot["id"] == "radio" and t > 0.57) or (
        shot["id"] == "silence" and t < 0.56
    )
    for a, b, sub in subs:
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
    out.thumbnail((1100, 1100))
    out.save("work/e3/check.jpg", quality=92)


if __name__ == "__main__":
    sheet()
