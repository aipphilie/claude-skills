"""Frame-directed performance. Positive X points to the father."""

import json
from math import sin
from pathlib import Path

import skia

from actors import arm, cheek, mug, palm, spoon, torso
from drawing import Pen
from faces import P, face
from studio import Dialogue, animate, blink, joint

scene = json.loads(Path("test/scene.json").read_text())
lines = {
    line["wav"]: Dialogue(Path("audio") / line["wav"], line["start"])
    for line in scene["lines"]
    if line["visible_mouth"]
}
bg = skia.Image.open("art/kitchen.png")


def speech(f):
    # Hold both bilabial closures across output frame boundaries.
    if 304 <= f < 308 or 312 <= f < 317:
        return "MBP"
    if 308 <= f < 312:
        return "A"
    for d in lines.values():
        shape = d.mouth(f + 0.5)
        if shape != "rest":
            return shape
    return "rest"


def table(c, y):
    with joint(c, 0, y):
        s = Pen(c).shape
        s("M-100 0 L1200 0 L1200 600 L-100 600Z", "dda46d", 11, "73412d")
        s("M-90 244 L1180 244 L1180 639 L-90 639Z", "bb7549", 11, "73412d")
        s("M-90 263 L1170 263", w=6, ink="e59f65")
        for x in (20, 710, 290):
            s(f"M{x} 180 Q{x + 69} 175 {x + 180} 182", w=5, ink="c88b54")


def boy(c, f):
    def k(*pairs):
        return animate(f, pairs)

    # From the spoon to the father's eyes. Eyes lead head by three frames.
    look = (
        k(
            (0, 12),
            (15, 12),
            (18, 15),
            (199, 15),
            (203, 7),
            (237, 6),
            (240, 13),
            (319, 13),
            (322, 3),
            (332, 4),
            (335, 14),
            (400, 14),
            (404, 11),
        ),
        k(
            (0, 16),
            (15, 16),
            (18, -6),
            (195, -6),
            (201, 7),
            (238, 7),
            (241, -6),
            (319, -6),
            (322, 10),
            (332, 10),
            (335, -6),
        ),
    )
    turn = k(
        (0, 0.06),
        (18, 0.06),
        (34, 0.68),
        (195, 0.68),
        (222, 0.36),
        (241, 0.36),
        (260, 0.67),
        (315, 0.67),
        (325, 0.4),
        (343, 0.7),
        (407, 0.78),
    )
    angle = k(
        (0, 7),
        (18, 7),
        (34, -4),
        (47, -2),
        (189, -2),
        (222, 7),
        (244, 7),
        (269, -4),
        (289, -2),
        (316, -2),
        (328, 3),
        (348, -5),
        (396, -3),
        (419, 1),
    )
    hx = k(
        (0, 0),
        (18, 0),
        (37, 9),
        (194, 9),
        (232, -2),
        (254, 6),
        (303, 9),
        (314, 17),
        (327, 11),
        (350, 15),
        (388, 19),
        (405, 19),
        (419, 32),
    )
    hy = k(
        (0, 7),
        (18, 7),
        (34, -8),
        (48, -5),
        (195, -5),
        (224, 13),
        (244, 13),
        (266, -8),
        (286, 2),
        (303, 0),
        (310, -4),
        (326, 6),
        (345, -6),
        (367, 0),
        (382, -6),
        (402, 0),
        (419, 9),
    )
    by = k(
        (0, 0),
        (22, 0),
        (43, -4),
        (197, -4),
        (230, 3),
        (253, -4),
        (282, 8),
        (302, 0),
        (323, 2),
        (349, -4),
        (380, 0),
        (398, 7),
        (419, 1),
    )
    lid = max(
        blink(f, [53, 194, 327, 398]),
        k(
            (0, 0.12),
            (18, 0.12),
            (22, 0),
            (187, 0),
            (211, 0.17),
            (219, 1),
            (226, 1),
            (233, 0.2),
            (268, 0.06),
            (285, 0.15),
            (313, 0.02),
            (364, 0.02),
            (396, 0.15),
            (419, 0.05),
        ),
    )
    brow = k(
        (0, -2),
        (17, -2),
        (24, 9),
        (53, 5),
        (185, 5),
        (208, 1),
        (221, -6),
        (239, 2),
        (270, 8),
        (295, 4),
        (309, 9),
        (328, 0),
        (351, 6),
        (380, 10),
        (400, 5),
    )
    slope = k(
        (0, -5),
        (25, 1),
        (64, 5),
        (188, 6),
        (213, 15),
        (225, 12),
        (260, 14),
        (310, 12),
        (330, 8),
        (362, 13),
        (409, 11),
    )
    smile = k(
        (0, 0),
        (25, -4),
        (190, -4),
        (207, 10),
        (220, -6),
        (237, -9),
        (269, -4),
        (287, 2),
        (325, -3),
        (376, 0),
        (406, 1),
    )
    kind = "breath" if 21 <= f < 54 else "rest" if f < 300 else speech(f)
    wet = k((0, 0), (225, 0), (237, 0.65), (280, 0.9), (327, 0.65), (383, 0.92), (419, 0.85))
    # Work in local drawing units. Shoulder and spine catch up after the head.
    scale = 2.61 if f < 300 else 2.26
    cx, cy = (435, 720) if f < 300 else (351, 718)
    with joint(c, cx, cy, 0, scale):
        with joint(c, hx * 0.37, by):
            torso(c, "hero")
        if f < 300:
            arm(c, "hero", (121, 191 + by), (156, 270), (143, 302))
        else:
            rx = k((300, 161), (316, 206), (326, 198), (349, 217), (384, 229), (402, 229), (419, 258))
            ry = k((300, 276), (314, 199), (327, 213), (359, 184), (390, 180), (408, 185), (419, 162))
            arm(
                c,
                "hero",
                (114 + hx * 0.37, 192 + by),
                (159 + (rx - 161) * 0.34, 274 + (ry - 276) * 0.42),
                (rx, ry),
            )
            palm(
                c,
                rx,
                ry,
                k((300, 15), (316, 33), (334, 23), (377, 40), (419, 58)),
                P["hero"]["skin"],
                0.25,
            )
        with joint(c, hx, hy, angle):
            face(
                c,
                "hero",
                turn,
                look,
                lid,
                brow,
                slope,
                kind,
                smile,
                wet,
                k((18, 0), (27, -1.7), (39, 0), (221, 1), (230, 0), (419, -1)),
            )
    table(c, 1425)
    with joint(c, cx, cy, 0, scale):
        # Rim is fixed in world coordinates through the shot change.
        mx, my = (605 - cx) / scale, (1460 - cy) / scale
        with joint(c, mx, my, 0, 2.4 / scale):
            mug(c)
        sx = k(
            (0, -72),
            (14, -64),
            (21, -63),
            (207, -63),
            (233, -54),
            (255, -49),
            (268, -48),
            (299, -48),
            (300, 0),
        )
        sy = k(
            (0, 224),
            (14, 168),
            (20, 169),
            (193, 169),
            (214, 172),
            (242, 203),
            (262, 246),
            (265, 243),
            (270, 246),
            (299, 246),
            (300, 290),
        )
        sa = k((0, 22), (14, 8), (19, 10), (207, 10), (241, 24), (262, 20), (265, 18), (270, 20))
        # Steam is drawn behind the spoon and dissipates before reaching the face.
        for i in range(2):
            u = ((f + i * 47) % 94) / 94
            stroke = skia.Paint(
                Color=0xFFFFF6DC, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3
            )
            stroke.setAlphaf(0.36 * sin(3.14159 * u))
            steam = skia.Path()
            x = mx + 12 + i * 13
            y = my - 12 - 71 * u
            steam.moveTo(x, y)
            steam.cubicTo(x - 15, y - 14, x + 12, y - 22, x + 2, y - 39)
            c.drawPath(steam, stroke)
        release = k((395, 0), (408, 1))
        arm(
            c,
            "hero",
            (-116 + hx * 0.37, 191 + by),
            (-137, 257 + (sy - 168) * 0.32),
            (sx - 14 - 42 * release, sy + 12 + 32 * release),
        )
        spoon(c, sx, sy, sa, release)


def father(c, f):
    def k(*pairs):
        return animate(f, pairs)

    turn = k((90, -0.28), (97, -0.28), (109, -0.54), (126, -0.44), (155, -0.29), (171, -0.5))
    hx = k((90, 0), (100, 0), (114, -8), (137, 1), (155, 6), (179, -4))
    hy = k((90, 3), (109, -4), (126, 0), (142, -6), (158, 3), (176, -2))
    angle = k((90, 3), (107, -3), (125, 1), (143, 5), (155, 3), (174, -4))
    look = (
        k((90, -4), (94, -4), (97, -13), (119, -13), (122, 6), (145, 6), (149, -13)),
        k((90, 6), (97, 4), (119, 4), (122, 14), (145, 14), (149, 4)),
    )
    with joint(c, 630, 649, 0, 2.47):
        torso(c, "father")
        with joint(c, hx, hy, angle):
            face(
                c,
                "father",
                turn,
                look,
                blink(f, [102, 161]),
                k((90, 1), (110, 8), (129, 0), (154, 7), (174, 4)),
                k((90, 1), (116, -5), (151, 6), (177, 1)),
                speech(f),
                k((90, 2), (124, 1), (156, 9), (175, 14)),
            )
        x = k(
            (90, 152),
            (100, 153),
            (118, 167),
            (127, 151),
            (137, 136),
            (147, 118),
            (156, 134),
            (162, 123),
            (179, 162),
        )
        y = k(
            (90, 308), (102, 275), (119, 117), (125, 119), (143, 145), (157, 146), (164, 152), (179, 262)
        )
        arm(c, "father", (156, 192), (190 + (x - 155) * 0.3, 247 + (y - 153) * 0.3), (x, y))
        cheek(c, x, y, k((90, -15), (120, 5), (148, -7), (164, -8), (179, -28)))
    table(c, 1435)
    # Reverse angle, the boy stays on the left edge.
    with joint(c, -271, 868, 5, 3.2):
        torso(c, "hero")
        Pen(c).shape(
            "M-91 62 Q-151 -185 22 -176 Q168 -164 134 -3 L151 19 L123 13 Q112 106 54 130 L42 114 L-41 138Z",
            P["hero"]["hair"],
            7,
        )
        Pen(c).oval(115, 41, 26, 34, P["hero"]["skin"], 7)


def hug(c, f):
    def k(*pairs):
        return animate(f, pairs)

    move = k((420, 0), (447, 0), (467, 1))
    close = k((463, 0), (490, 1))
    settle = k((490, 0), (501, 1), (514, 0.6), (539, 0.76))
    bx, by = 237 + 165 * close, 822 + 85 * close + 14 * settle
    dx, dy = 850 - 104 * move - 22 * close, 634 - 30 * move - 13 * close + 14 * settle
    boy_scale, dad_scale = 1.65, 1.81
    # Back of the chair travels with father.
    with joint(c, dx, dy):
        Pen(c).shape(
            "M-343 940 L-345 472 Q-347 391 -287 386 L295 386 Q340 382 340 464 L349 940Z", "a86436", 12
        )

    def world_arm(name, shoulder, elbow, wrist):
        scale = dad_scale if name == "father" else boy_scale
        with joint(c, 0, 0, 0, scale):
            arm(c, name, *[(x / scale, y / scale) for x, y in (shoulder, elbow, wrist)])

    handx = k((420, 565), (440, 538), (467, -25), (480, 66), (498, 188), (516, 200), (539, 200))
    handy = k((420, 1183), (443, 1031), (466, 1070), (480, 1165), (495, 1210), (512, 1217), (539, 1217))
    world_arm(
        "father",
        (dx - 265, dy + 363),
        (dx - 380 - 192 * move, dy + 489 - 40 * move + 142 * close),
        (handx, handy),
    )
    # Keep palm behind hair, then wrap around the near shoulder.
    if f < 467:
        with joint(c, handx, handy, 0, 1.57):
            palm(
                c,
                0,
                0,
                k((420, -26), (456, -28), (467, -10), (476, 86), (480, 95)),
                P["father"]["skin"],
                0.44,
            )
    far = (bx + 315 - 24 * close, by + 299 - 117 * close)

    def reach_dad():
        world_arm("hero", (bx + 170, by + 311), (bx + 220, by + 410), far)
        with joint(c, *far, 0, 1.48):
            palm(c, 0, 0, 44 - 27 * close, P["hero"]["skin"], 0.45)

    with joint(c, dx, dy, 0, dad_scale):
        torso(c, "father")
        with joint(c, -5 * close, 2 * settle, k((420, 2), (437, 7), (456, 0), (484, -9), (506, -13))):
            face(
                c,
                "father",
                -0.55,
                (-12, 10),
                max(blink(f, [428]), k((489, 0), (502, 1))),
                k((420, 12), (446, 9), (466, 1), (508, 3)),
                5,
                speech(f),
                k((420, -3), (447, 2), (469, 10), (502, 14)),
            )
    reach_dad()
    with joint(c, bx, by, 0, boy_scale):
        torso(c, "hero")
    wx = bx + 65 + 307 * close
    wy = by + 558 - 226 * close
    world_arm("hero", (bx - 179, by + 318), (bx - 127 + 274 * close, by + 516 - 68 * close), (wx, wy))
    with joint(c, wx, wy, 0, 1.48):
        palm(c, 0, 0, 75 - 12 * close, P["hero"]["skin"], 0.55)
    if f >= 467:
        with joint(c, handx, handy, 0, 1.57):
            palm(
                c,
                0,
                0,
                k((467, -10), (476, 86), (480, 95), (493, 108), (513, 100)),
                P["father"]["skin"],
                close * 0.7,
            )
    with joint(c, bx, by, 0, boy_scale), joint(c, 8, 2, 6 + 12 * close):
        face(
            c,
            "hero",
            0.57,
            (14, -10),
            k((420, 0.07), (473, 0.08), (482, 1)),
            3,
            10,
            "rest",
            3 + 8 * close,
            0.8,
        )
    # Father's free hand closes around the boy's near arm.
    clasp = k((467, 0), (506, 1))
    wrist = (dx + 241 - 120 * clasp, dy + 855 - 135 * clasp)
    world_arm("father", (dx + 279, dy + 355), (dx + 327, dy + 701), wrist)
    with joint(c, *wrist, 0, 1.65):
        palm(c, 0, 0, -134 + 30 * clasp, P["father"]["skin"], 0.6)
    table(c, 1517)
    with joint(c, 300, 1556, 0, 1.83):
        mug(c)
        Pen(c).shape("M-6 2 L-113 -40", w=15)
        Pen(c).shape("M-6 2 L-113 -40", w=7, ink="b9c9cc")


def draw(c, f):
    shot = next(name for name, start, end in scene["shots"] if start <= f < end)
    x = {"father": -340, "hug": -100, "request": -75}.get(shot, -10)
    c.drawImageRect(
        bg, skia.Rect.MakeLTRB(x, -99, x + 1475, 2005), skia.SamplingOptions(skia.FilterMode.kLinear)
    )
    zoom = animate(
        f,
        [
            (0, 1),
            (53, 1.035),
            (89, 1.035),
            (90, 1),
            (180, 1),
            (236, 1.046),
            (299, 1.046),
            (300, 1),
            (539, 1),
        ],
    )
    with joint(c, 470, 793, 0, zoom, pivot=(470, 793)):
        if shot == "father":
            father(c, f)
        elif shot == "hug":
            hug(c, f)
        else:
            boy(c, f)
