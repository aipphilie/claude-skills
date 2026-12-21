"""Сотка. Coordinates in final output pixels, animation clocks in frames."""

from math import sin, cos, pi
from functools import lru_cache
from bisect import bisect_right
from pathlib import Path
import json, skia
import stage as st, heads, faces
from heads import H, F, D
from studio import joint, blink
from actors import torso, arm, palm
from props import box, text, font, disc, badge, SKIN, NAVY, GOLD, IVORY, grip
from drawing import Pen, INK
from direct import ease
from acting import table

root = Path("episodes/S01E04")
w = Path("work/e4")
pub = "S01E04_PUBLISH_1080x1920.mp4"


@lru_cache(None)
def edit(version):
    shots, subs = json.loads((w / (version + ".json")).read_text())
    return shots, [s["start"] for s in shots], subs


def start(k, v="A"):
    return next(s["start"] for s in edit(v)[0] if s["id"] == k)


def shade(c, y, h, a, b):
    c.drawRect(
        skia.Rect.MakeXYWH(0, y, 1080, h),
        skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y), (0, y + h)], [a, b])),
    )


def market(c):
    c.clear(0xFF95ACB7)
    p = Pen(c)
    shade(c, 0, 1240, 0xFF557486, 0xFFEBCE91)
    for x in [0, 763]:
        box(c, x, 284, 327, 1451, "566974", 12, 10, NAVY)
        for j in range(5):
            for i in range(9):
                with joint(c, x + 22 + i * 36, 452 + j * 231, -4 if i < 2 else 0):
                    box(
                        c,
                        -16,
                        -115,
                        32,
                        220,
                        ["8c5246", "bea86b", "396075", "97696b", "456b63"][
                            (i * 7 + j) % 5
                        ],
                        4,
                        4,
                        NAVY,
                    )
                    box(c, -11, -90, 23, 16, "edd5a1")
                    for z in range(3):
                        box(c, -7, 42 + z * 13, 14, 5, "ceb78b")
            box(c, x - 4, 559 + j * 231, 336, 19, "8198a5", 4, 6, NAVY)
    for x in (318, 736):
        box(c, x, 250, 42, 1300, "61858d", 6, 7, NAVY)
    for i in range(10):
        x = 120 * i - 60
        p.shape(
            f"M{x + 24} -10 L{x + 120} -10 L{x + 120} 258 Q{x + 60} 342 {x} 258Z",
            "bd4e39" if i % 2 else "f5d6a1",
            5,
            "583a36",
        )
    shade(c, 0, 1610, 0x15152738, 0x99162232)


@lru_cache(None)
def plate(loc, scale):
    a = skia.Surface(1080 * scale, 1920 * scale)
    c = a.getCanvas()
    c.scale(scale, scale)
    if loc == "market":
        market(c)
    elif loc == "wood":
        st.wood(c)
        shade(c, 0, 1920, 0x90372A26, 0x00221019)
    elif loc == "room":
        room(c)
    else:
        yard(c, loc == "day")
    return a.makeImageSnapshot()


def bg(c, loc="market"):
    z = 2 if c.getTotalMatrix().getScaleX() > 1.5 else 1
    with joint(c, 0, 0, 0, 1 / z):
        c.drawImage(plate(loc, z), 0, 0)


def act(
    c,
    n,
    f,
    t,
    m="rest",
    mood="alert",
    prop="",
    z=2.92,
    x=509,
    y=748,
    old=False,
    side=None,
):
    side = (1 if n == H else -1) if side is None else side
    happy = mood in ("joy", "kind")
    sad = mood in ("hurt", "kind", "guilt")
    down = mood in ("see", "hurt", "guilt", "joy")
    u = ease((t - 0.05) * 4)
    v = ease((t - 0.46) * 4)
    nod = u - v
    change = ease((t - 0.48) * 13)
    gaze = 1 - change if down else change if mood == "alert" else 0
    turn = side * (0.21 + 0.53 * u + 0.13 * v)
    if mood == "window":
        turn = side * (0.12 + 0.89 * ease((t - 0.16) * 3))
    lid = blink(f, [9 if sad else 19, 62 if down else 76, 113])
    if mood == "hurt":
        lid = max(lid, 0.42 * nod)
    up = (-13 if mood in ("firm", "alert") else 8) * nod
    lean = side * (15 * nod - 4 * v)
    with joint(c, x, y, 0, z):
        with joint(c, lean * 0.41, up):
            if n == F:
                st.jacket(c)
            else:
                torso(c, n)
            arm(c, n, (-133, 205), (-181 + 13 * nod, 307), (-159, 446))
        with joint(
            c,
            lean,
            up + 7 * gaze + 2 * sin(f * 0.092),
            side * ((8 if sad else -6) * u + 4 * v + 3 * nod),
        ):
            (faces.face if old else heads.face)(
                c,
                n,
                turn,
                (
                    side * (14 - 12 * gaze)
                    if mood != "window"
                    else side * (2 + 16 * ease(t * 9)),
                    15 * gaze - 5 if mood != "window" else -6,
                ),
                lid,
                3 + nod * (10 if mood == "alert" else 4),
                11 if sad else -10 * nod if mood == "firm" else 0,
                m,
                12
                if happy
                else -10
                if sad or mood in ("firm", "window", "alert", "see")
                else 0,
                0.42 * u if mood == "hurt" else 0,
                3 * nod,
            )
        lift = ease((t - 0.07) * 3.2)
        if prop == "phone":
            lift = 1
        if prop == "answer":
            lift = ease(t * 2.7)
        tx, ty = {
            "phone": (148, 39),
            "answer": (148, 39),
            "reach": (-67, 232),
            "heart": (29, 217),
            "stop": (57, 206),
            "ask": (65, 236),
            "hold": (51, 228),
        }.get(prop, (145, 427))
        rx = 146 + (tx - 146) * lift
        ry = 421 + (ty - 421) * lift + up * 0.7
        arm(
            c,
            n,
            (131 + lean * 0.4, 207 + up),
            (
                179 - 29 * lift,
                323 - lift * (107 if prop in ("answer", "phone") else 37),
            ),
            (rx, ry),
        )
        with joint(c, rx, ry, 4 * nod):
            if prop in ("phone", "answer"):
                with joint(c, 0, 0, -8, 0.81):
                    st.handset(c)
                grip(c, 0, 10, 0, lambda: None)
            elif prop == "hold":
                grip(c, 0, 7, 0, lambda: st.money(c))
            elif prop:
                palm(
                    c,
                    0,
                    0,
                    (-13 if prop == "stop" else -66 if prop == "reach" else -30)
                    - 14 * nod,
                    SKIN,
                    0.46,
                )


def both(c, f, t, old=False, night=False):
    bg(c, "room" if night else "market")
    for n, x, side in [(F, 800, -1), (H, 250, 1)]:
        act(
            c,
            n,
            f,
            t,
            mood="window" if night else "joy",
            prop="" if night else "ask",
            x=x,
            y=769 + (n == H) * 48,
            z=1.84,
            old=old,
            side=1 if night else side,
        )
    table(c, 1491)


def pack(c, x, y, a=0, z=1):
    with joint(c, x, y, a, z):
        disc(c)


def note(c, reverse=True, writing=1):
    if not reverse:
        st.money(c)
        return
    box(c, -134, -61, 268, 122, "ecd2a2", 5, 5)
    box(c, -125, -51, 250, 102, "f2d8ab", 4, 2, "a66748")
    for i in range(18):
        Pen(c).oval(-103 + i * 12, 0, 13, 44, None, 0.62, "dfb887")
    text(c, "100", -97, 43, 17, "9a543b")
    with joint(c, -45, -6, -5):
        text(c, "117", 124, 30, 39, "302938")
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(-73, -50, 154 * writing, 102))
        text(c, "25-78-", -8, 6, 36, "253d6a")
        c.restore()
    Pen(c).shape("M16 -50 L33 48 L19 50 L6 -50Z", "d49c66", 1.2, "b47756")


def finger(c, x, y, a=0, z=1):
    with joint(c, x, y, a, z):
        Pen(c).shape(
            "M-55 244 L-38 112 L-32 31 Q-31 1 -7 1 Q16 -1 18 26 L21 98 Q34 82 56 105 Q81 98 92 126 Q115 131 111 164 L94 260Z",
            SKIN,
            6,
        )
        Pen(c).shape("M-60 219 L103 218 L152 1000 L-92 1000Z", "4b596a", 7)
        box(c, -62, 204, 169, 44, "698499", 9, 6)
        Pen(c).shape("M21 98 L20 139 M56 105 L54 150 M92 126 L88 157", None, 4)
        Pen(c).shape("M-20 24 Q-10 11 5 20 L9 42 Q-5 50 -20 42Z", "ffd5ac", 2, "b46542")


def cuff(c, x, y, side, color, front=False, tilt=0):
    with joint(c, x, y, tilt, side, 1):
        p = Pen(c)
        if front:
            p.shape(
                "M73 -40 Q48 -49 22 -33 C-27 -25 -15 34 29 24 L88 17 Q109 8 108 -17",
                SKIN,
                6,
            )
            p.shape("M16 -20 Q37 -27 43 -12 L42 7 Q24 17 10 5Z", "ffdab7", 2, "b47051")
        else:
            box(c, 36, -69, 1200, 153, color, 18, 8)
            box(c, 42, -55, 1192, 21, "f4dab0", 5)
            p.shape("M69 -46 Q36 -83 -37 -65 Q-99 -53 -74 40 Q-63 87 70 52Z", SKIN, 7)
            for i in range(3):
                box(c, -99, -62 + 42 * i, 95, 43, SKIN, 18, 5)


def exchange(c, t, mode):
    bg(c, "wood")
    u = ease((t - 0.08) * 1.6)
    v = ease((t - 0.45) * 2)
    if mode == "pay":
        pack(c, 230 + 650 * u, 557, -8, 1.29)
        cuff(c, 80 + 650 * u - 650 * v, 581, -1, "3b5040")
        cuff(c, 80 + 650 * u - 650 * v, 581, -1, "3b5040", True)
    if mode in ("return", "tell"):
        for j in range(2):
            pack(
                c,
                274 + j * 425 + (1020 * u if mode == "tell" else 0),
                507,
                -8 + j * 14,
                1.36,
            )
    if mode == "return":
        cuff(c, 145 - 410 * ease(t * 3), 652, -1, "3b5040")
        cuff(c, 145 - 410 * ease(t * 3), 652, -1, "3b5040", True)
    reverse = mode != "pay"
    x = 691 - 322 * u
    y = 939 + 87 * u
    for front in (False, True):
        if front:
            with joint(c, x, y, 7 - 14 * u, 2.4):
                note(c, reverse)
        cuff(
            c,
            x + 290 + 860 * v,
            y - 20,
            1,
            "95332d" if not reverse else "475967",
            front,
        )
        cuff(c, x - 291 - 720 * (1 - ease(t * 3)), y + 38, -1, "3b5040", front)


def flip(c, t):
    bg(c, "wood")
    a = pi * ease((t - 0.03) * 2.15)
    z = cos(a)
    with joint(c, 510, 860 - 82 * sin(a), -5 + 4 * ease(t * 3), 3.12):
        with joint(c, 0, 0, 0, 1, max(0.014, abs(z))):
            note(c, z < 0)
        with joint(c, 8, 15 * abs(z) - 32, 0, 0.49):
            finger(c, 0, 0, 5)


def close(c, n, f, t, m, mood, prop="", old=False, z=2.94, loc="market", x=509):
    bg(c, loc)
    act(c, n, f, t, m, mood, prop, z, x, 793, old)
    if z < 2.95:
        table(c, int(793 + z * 383))


def trial(c, k, f, t, m, old):
    if k == "profit":
        if t < 0.69:
            close(c, H, f, t, "rest", "joy", "ask", old, 2.77)
        else:
            bg(c, "wood")
            for j in range(2):
                pack(c, 270 + 444 * j, 680, -7 + j * 11, 1.56)
            with joint(c, 522, 1140 + 630 * (1 - ease((t - 0.69) * 4)), 5, 2.55):
                note(c, False)
    elif k == "turn":
        flip(c, t)
    elif k == "seller":
        if t < 0.45:
            flip(c, 1)
        else:
            close(c, F, f, t, "rest", "see", "", old, 3.38)
    elif k == "number":
        if t < 0.32:
            flip(c, 1)
            cuff(c, 24 + 116 * ease(t * 4), 1007, -1, "3b5040")
            cuff(c, 24 + 116 * ease(t * 4), 1007, -1, "3b5040", True)
        else:
            close(c, H, f, t, m, "alert", "", old, 3.26)
    elif k == "mine":
        close(c, F, f, t, m, "guilt", "heart", old, 3.03)
    elif k == "return":
        if t < 0.5:
            close(c, H, f, t, m, "firm", "stop", old, 2.87)
        else:
            exchange(c, (t - 0.5) * 2, "return")
    else:
        close(c, F, f, t, m, "hurt", "ask", old)


def draw(c, n, old=False, version="A"):
    shots, starts, subs = edit(version)
    shot = shots[bisect_right(starts, n) - 1]
    k = shot["id"]
    f = n - shot["start"]
    t = f / (shot["end"] - shot["start"] - 1)
    m = shot["mouth"][f]
    if k in "profit turn seller number mine return boys".split():
        trial(c, k, f, t, m, old)
    else:
        story(c, k, f, t, m, version)
    if n < start("call", version):
        badge(c, "В ПРОШЛЫХ СЕРИЯХ")
    for a, b, sub in subs:
        if a <= n < b:
            lines = sub.splitlines()
            size = min(62, int(848 * 60 / max(font(60).measureText(s) for s in lines)))
            for j, line in enumerate(lines):
                text(
                    c,
                    line,
                    495,
                    1455 - 74 * (len(lines) - 1 - j),
                    size,
                    GOLD if j else IVORY,
                    13,
                )
            break


from props import truck
# Reuse the S03 illustration without importing its transient subtitle cache.
from drawing import paint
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





def yard(c, day):
    c.clear(0xFF9EC6D6 if day else 0xFF172441)
    shade(c, 0, 1100, 0x15162547, 0x90FFDCB2 if day else 0x90477493)
    for j in range(3):
        x = -235 + j * 572
        y = 162 + 135 * (j % 2)
        box(c, x, y, 569, 1140, "b29e8b" if day else "34465b", 0, 8, NAVY)
        box(c, x - 8, y - 22, 586, 32, "e7e4dc", 8, 6, NAVY)
        for i in range(6):
            for k in range(4):
                a = x + 28 + 139 * k
                b = y + 42 + 160 * i
                box(
                    c,
                    a,
                    b,
                    98,
                    118,
                    "f8cb84"
                    if (i * 3 + j + k * 2) % 7 == 1
                    else ("738e9b" if day else "19253c"),
                    0,
                    8,
                    NAVY,
                )
                box(c, a + 57, b, 6, 118, "9c9687")
                box(c, a - 9, b + 117, 114, 10, "a8b7c0")
            box(c, x, y + 171 + 160 * i, 568, 5, "746d69" if day else "26394a")
    box(c, 0, 1192, 1080, 728, "8997a2" if day else "253344")
    for i in range(4):
        with joint(c, -48 + i * 373, 1190, 0, 0.94):
            Pen(c).shape(
                "M-159 30 L-158 -36 L-98 -54 L-43 -119 L79 -119 L122 -57 L165 -42 L165 32Z",
                ["815044", "485774", "c9b888", "45716e"][i],
                7,
            )
            Pen(c).shape(
                "M-77 -55 L-36 -103 L4 -103 L4 -55Z M17 -103 L72 -103 L102 -55 L17 -55Z",
                NAVY,
            )
            for x in [-94, 103]:
                Pen(c).oval(x, 23, 31, 34, INK)
    for i in range(6):
        box(c, 190 * i, 1590, 113, 11, "c3c2b9")


def room(c):
    yard(c, False)
    for x, wid in [(0, 380), (985, 95)]:
        box(c, x, 0, wid, 1920, "ab735b")
    for x in [364, 692, 952]:
        box(c, x, 0, 50, 1233, "e2ad79", 0, 8, "694436")
    box(c, 296, 1143, 794, 777, "93624e", 0, 10)
    box(c, 285, 1128, 795, 39, "efc690", 4, 8)
    for i in range(4):
        x = i * 102 - 33
        Pen(c).shape(
            f"M{x} 0 Q{x + 54} 488 {x - 16} 954 L{x + 115} 1010 Q{x + 177} 428 {x + 124} 0Z",
            "b78871",
            5,
            "885345",
        )
    shade(c, 0, 1920, 0x781D1E39, 0x28251B29)


def view(c, t, day=False, moving=False):
    bg(c, "day" if day else "night")
    if moving:
        with joint(c, -624 + 2410 * t, 1182 + 3 * sin(t * 46), 0, 1.09):
            truck(c, t * 1575)
    for j in range(44):
        Pen(c).oval(
            (j * 193 - 103 * t) % 1080, (j * 353 + 233 * t) % 1830, 4, 5, "fff8dc"
        )
    box(c, 0, 1670, 1080, 250, "ad785d", 0, 12)
    for x in [0, 1007]:
        box(c, x, 0, 73, 1702, "a7684b", 2, 9)


def wheel(c, spin):
    p = Pen(c)
    for r, col in [(267, NAVY), (232, "e2ded1"), (214, "50535d")]:
        p.oval(0, 0, r, r, col, 6)
    with joint(c, 0, 0, spin):
        for i in range(12):
            with joint(c, 0, 0, 30 * i):
                p.shape("M-4 0 L6 210", None, 5, "e4cfaf")
    p.oval(0, 0, 37, 37, "bc9671", 8)


def orders(c, t, cancel=False):
    bg(c, "wood")
    with joint(c, 508, 850, -6 + 4 * ease(t)):
        box(c, -427, -434, 861, 880, "f6e5bb", 6, 8)
        for i in range(16):
            box(c, -420, -380 + i * 52, 836, 3, "b3baba")
        text(c, "ИГРЫ   /   8 «Б»", -12, -217, 68, NAVY)
        for i, s in enumerate(["ПАШКА     80", "САНЯ         80"]):
            text(c, s, -13, -35 + i * 153, 78, "30497a")
        if cancel:
            x = -347 + 681 * ease((t - 0.3) * 2.8)
            Pen(c).shape(f"M-347 -53 L{x} -87", None, 17, "983831")
            with joint(c, x, -86, 32):
                Pen(c).shape("M0 0 L-26 99 L-32 647 L26 647 L27 99Z", "324d76")
                finger(c, -59, 166, -18, 1.69)
        else:
            text(c, "160", 167, 321, 104, "30497a")


def coins(c, t, save=False):
    bg(c, "wood")
    if save:
        with joint(c, 468, 1206, 20, 5.25):
            palm(c, 0, 0, 0, SKIN)
            box(c, -35, -5, 70, 260, "3b5040", 9, 5)
        with joint(c, 825, 456 - 830 * ease((t - 0.29) * 1.6), -15, 1.88):
            cuff(c, 117, 15, 1, "3b5040")
            note(c, True)
            cuff(c, 117, 15, 1, "3b5040", True)
    else:
        with joint(c, 510, 661 - 912 * (1 - ease((t - 0.43) * 3)), 6, 2.77):
            note(c, False)
    for j, v in enumerate([10, 5, 2, 1]):
        x, y = (
            [(431, 974), (573, 986), (536, 1132), (688, 1107)][j]
            if save
            else (210 + 188 * j, 1060 - 1720 * (1 - ease((t - j * 0.07) * 4)))
        )
        p = Pen(c)
        r = 77 - j * 6
        p.oval(x, y, r, r, GOLD if not j else "b2bab8", 6)
        p.oval(x, y, r - 14, r - 14, "deddd2", 3, "726c61")
        text(c, str(v), x, y + 20, 58, NAVY)
    if not save and t > 0.72:
        text(c, "118 ₽", 501, 386, 102, GOLD, 12)


def dial(c, t):
    bg(c, "wood")
    with joint(c, 474, 434, -5, 2.46):
        note(c)
    box(c, 117, 675, 803, 1022, "872f23", 101, 12)
    box(c, 142, 700, 745, 942, "bb4835", 89, 7)
    for j, d in enumerate("123456789*0#"):
        x = 303 + j % 3 * 214
        y = 815 + 177 * (j // 3)
        box(c, x - 87, y - 59, 174, 128, "522c30", 25, 6)
        box(c, x - 85, y - 69, 169, 120, "ffe9c3", 22, 6)
        text(c, d, x, y + 24, 82, NAVY)
    u = (t - 0.12) / 0.132
    i = min(4, max(0, int(u + 0.5)))
    d = [1, 4, 6, 7, 10][i]
    x = 303 + d % 3 * 214
    y = 815 + 177 * (d // 3)
    if i == 4:
        x += 15
        y -= 42
    if i:
        prev = [1, 4, 6, 7][i - 1]
        a = ease((u - i + 0.5) * 3.2)
        x = (303 + prev % 3 * 214) * (1 - a) + x * a
        y = (815 + 177 * (prev // 3)) * (1 - a) + y * a
    finger(
        c,
        x + 37,
        y + 18 - min(1, abs(u - i) * 3) * 39 + 980 * ease((t - 0.69) * 7),
        -24,
        2.36,
    )


def story(c, k, f, t, m, v):
    if k == "hundred":
        exchange(c, t, "pay")
    elif k == "voice":
        listshot(c, t, True)
        if v == "B" and t > 0.81:
            with joint(c, 1210 - 365 * ease((t - 0.81) * 5.3), 285, 15, 2.64):
                st.handset(c)
    elif k == "call":
        if t < 0.34:
            bg(c, "room")
            with joint(c, 726 - 331 * ease(t * 3), 819, 9 - t * 51, 3.55):
                st.handset(c)
                arm(c, D, (369, -40), (218, 99), (11, 4))
                grip(c, 0, 3, 0, lambda: None)
                arm(c, F, (-317, 182), (-182, 282), (-34, 108))
                grip(c, -38, 101, 0, lambda: None)
        else:
            close(c, D, f, t, m, "kind", "reach", loc="room")
    elif k in ("mom", "yday", "windows", "lot"):
        if k == "windows" and t > 0.57:
            view(c, t)
        else:
            close(
                c,
                F,
                f,
                t,
                m,
                "window" if k in ("windows", "lot") else "guilt",
                "phone" if k != "lot" else "",
                z=3.23 if k == "yday" else 2.56,
                loc="room",
                x=414 if k != "lot" else 510,
            )
    elif k == "you":
        close(c, D, f, t, m, "alert", z=3.1, loc="room")
    elif k == "home":
        bg(c, "room")
        act(c, F, f, t, mood="hurt", z=1.96, x=277 - 566 * ease(t), y=820)
        act(
            c,
            D,
            f,
            t,
            m,
            "kind",
            "reach",
            2.24,
            826 - 521 * ease((t - 0.26) * 1.65),
            663,
        )
        table(c, 1476)
    elif k == "age":
        if t < 0.32:
            view(c, t, True)
        elif t < 0.72:
            close(c, H, f, t, "rest", "see", "heart", loc="day")
        else:
            bg(c, "day")
            act(c, D, f, t, mood="joy", z=2.3, x=487, y=642)
            table(c, 1491)
            with joint(c, 516, 1393 - 523 * ease((t - 0.78) * 5), 0, 1.58):
                wheel(c, f * 5)
        badge(c, "13 НОЯБРЯ 2007   •   ВТ")
    elif k == "job":
        if t < 0.38:
            bg(c)
            with joint(c, 516, 870, 82 * t):
                p = Pen(c)
                for r, col in [
                    (419, NAVY),
                    (411, "aea8cb"),
                    (385, "b6dce1"),
                    (160, "93a0bd"),
                    (86, IVORY),
                    (48, NAVY),
                ]:
                    p.oval(0, 0, r, r, col, 4)
                for i in [0, 180]:
                    with joint(c, 0, 0, i):
                        p.shape("M-28 160 L-84 392 L112 384 L41 157Z", "fff4d2", 0)
            badge(c, "РЫНОК   •   ПОСЛЕ ШКОЛЫ")
        else:
            both(c, f, t)
            for j in range(2):
                pack(c, 298 + 384 * j, 1622, -6 + 10 * j, 1.1)
    elif k == "cash":
        coins(c, t)
    elif k == "orders":
        orders(c, t)
    elif k == "price":
        bg(c)
        table(c, 1060)
        pack(c, 380, 850, -9, 2.06)
        text(c, "60 ₽", 443, 1266, 116, GOLD, 14)
        with joint(c, 972, 1084, -14, 2.83):
            st.jacket(c)
        Pen(c).shape(
            "M864 705 Q1142 599 1266 799 L1183 1433 Q867 1408 819 1054 L747 1120 Q732 810 864 705Z",
            "ac552e",
            16,
        )
    elif k == "two":
        close(c, F, f, t, m, "joy", "ask", z=2.47, x=651)
        with joint(c, -118, 810, -12, 2.9):
            torso(c, H)
    elif k == "deal":
        bg(c, "wood")
        for j in range(2):
            pack(
                c,
                284 + 430 * j,
                914 - 1154 * (1 - ease((t - 0.06 * j) * 2.1)),
                -4 + j * 9,
                1.58,
            )
    elif k == "tell":
        if t < 0.57:
            close(c, H, f, t, m, "firm", "heart")
        else:
            bg(c, "wood")
            u = ease((t - 0.58) * 2.5)
            for j in range(2):
                pack(c, 274 + j * 425 + 1060 * u, 637, -8 + j * 14, 1.36)
            cuff(c, 899 + 1060 * u, 704, 1, "846048")
            cuff(c, 899 + 1060 * u, 704, 1, "846048", True)
            with joint(c, 420 - 260 * u, 1073, 0, 2.05):
                arm(c, H, (-390, 147), (-235, 160), (0, 0))
                palm(c, 0, 0, 30 - 69 * u, SKIN, 0.65 * u)
    elif k == "empty":
        coins(c, t, True)
    elif k == "sun":
        if t < 0.68:
            close(c, F, f, t, m, "guilt", "heart", z=2.7)
        else:
            view(c, t, True)
            badge(c, "ВОСКРЕСЕНЬЕ   •   11 НОЯБРЯ")
    elif k in ("paid", "write"):
        if k == "write" and t > 0.48:
            view(c, (t - 0.48) * 1.92, True, True)
        else:
            bg(c, "day")
            with joint(
                c,
                514,
                910 + (0 if k == "write" else 910 * (1 - ease(t * 2.7))),
                -6,
                2.89,
            ):
                note(c, True, ease(t * 2.45) if k == "write" else 0)
                if k == "write":
                    with joint(
                        c, -119 + 144 * ease(t * 2.45), 3 + 6 * sin(37 * t), 28, 0.6
                    ):
                        Pen(c).shape("M0 0 L-16 60 L-16 320 L20 320 L16 60Z", "3d5067")
                        finger(c, -30, 65, -21, 0.89)
                else:
                    cuff(c, -124, 12, -1, "95332d")
                    cuff(c, -124, 12, -1, "95332d", True)
    elif k == "did":
        close(c, H, f, t, m, "alert", z=3.15)
    elif k == "truck":
        if t < 0.51:
            close(c, F, f, t, m, "alert", "phone", z=2.62, x=406, loc="room")
        else:
            close(c, F, f, t, m, "firm", "stop", z=3.11)
    elif k == "why":
        close(c, H, f, t, m, "see", z=3.46)
    elif k == "bike":
        bg(c, "day")
        act(c, D, f, t, mood="joy", prop="reach", z=1.97, x=725, y=691)
        act(c, H, f, t, mood="joy", z=1.69, x=218, y=853)
        table(c, 1400)
        with joint(c, 512, 1170, 0, 1.24):
            wheel(c, f * 2.7)
        with joint(c, 754, 1283, 15, 2.52):
            arm(c, D, (180, -50), (92, 80), (0, 0))
            palm(c, 0, 0, -38, SKIN, 0.74)
            Pen(c).shape("M26 10 L42 21 L48 8 L61 32 L47 36 L54 49 L31 33Z", INK, 2)
    elif k == "doubt":
        close(c, F, f, t, m, "hurt", z=2.73, x=642)
        with joint(c, -263 + 545 * ease(t * 2), 1349, -5, 2.55):
            arm(c, H, (-238, 85), (-123, 58), (0, 0))
            palm(c, 0, 0, 56, SKIN, 0.91)
    elif k == "trust":
        if 0.24 < t < 0.7:
            close(c, H, f, t, m, "kind", "heart", z=3.1)
        else:
            bg(c)
            a = ease((t - 0.07) * 5)
            with joint(
                c,
                313 + 151 * a + 177 * ease((t - 0.7) * 3),
                986 - 94 * ease((t - 0.7) * 3),
                38 - 22 * a,
                3.3,
            ):
                arm(c, H, (-287, 441), (-103, 209), (0, 0))
                palm(c, 0, 0, 11, SKIN, 1 - a)
                if t > 0.68:
                    with joint(c, 15, -58, -13, 0.86):
                        note(c, True)
    elif k == "point":
        bg(c)
        with joint(c, 505, 857, -4, 3.13):
            note(c)
            finger(c, -84 + 73 * ease(t * 1.35), 10, -16, 0.6)
    elif k == "cross":
        orders(c, t, True)
    elif k == "dad":
        if t < 0.61:
            close(c, H, f, t, m, "firm", "reach", loc="room")
        else:
            bg(c, "wood")
            with joint(c, 436, 773, -10, 1.36):
                st.waybill(c, False)
            with joint(c, 512, 1010, 7, 2.49):
                note(c)
            cuff(c, 981 - 170 * ease(t), 989, 1, "39394b")
            cuff(c, 981 - 170 * ease(t), 989, 1, "39394b", True)
    elif k == "help":
        close(c, F, f, t, m, "hurt", "heart", loc="room")
    elif k == "sit":
        close(c, D, f, t, m, "kind", "reach", loc="room", x=689, z=2.47)
        with joint(c, -305 + 518 * ease(t * 1.42), 1147):
            for x in [-175, 152]:
                box(c, x, 0, 54, 886, "8d5134", 13, 8)
            box(c, -193, 0, 423, 164, "b97852", 28, 10)
    elif k == "dial":
        if t < 0.58:
            dial(c, t)
        else:
            close(c, D, f, t, "rest", "see", "answer", z=2.71, x=399, loc="room")
    elif k in ("line", "boy", "which"):
        if k == "line" and t > 0.53:
            close(c, H, f, t, "rest", "alert", loc="room", z=3.38)
        elif k == "which" and t > 0.36:
            if t < 0.82:
                both(c, f - 36, (t - 0.36) / 0.46, night=True)
            else:
                view(c, t)
        else:
            close(
                c,
                D,
                f,
                t,
                m if k == "boy" else "rest",
                "firm" if k == "boy" else "see",
                "phone",
                z=2.71,
                x=399,
                loc="room",
            )
    else:
        raise KeyError(k)
