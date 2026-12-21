"""Standalone audition, comparison in pixel coordinates and square-safe covers."""

from scene import (
    root,
    act,
    H,
    D,
    F,
    cuff,
    market,
    shade,
    room,
    table,
    note,
    truck,
    box,
    text,
    NAVY,
    GOLD,
    IVORY,
    joint,
    skia,
    w,
    start,
    pub,
)
from render import render
from PIL import Image
import subprocess as sp

names = ["bill", "friends", "watch"]


def cover(name):
    a = skia.Surface(1080, 1920)
    c = a.getCanvas()
    if name == "watch":
        room(c)
        with joint(c, 770, 839, 0, 0.81):
            truck(c, 0)
        shade(c, 440, 1340, 0x211C3054, 0xC41C3054)
        act(c, D, 27, 0.39, "rest", "alert", "phone", 2.45, 323, 1160)
        title = ["КТО СЛЕДИЛ", "ЗА ПАПОЙ?"]
    elif name == "friends":
        market(c)
        act(c, F, 35, 0.28, "rest", "hurt", "", 2.04, 798, 1080)
        act(c, H, 29, 0.37, "rest", "firm", "", 2.04, 253, 1128)
        table(c, 1417)
        with joint(c, 505, 1517, -7, 1.99):
            note(c, False)
        title = ["ЗА ЧТО ТЕБЕ", "ПЛАТИЛИ?"]
    else:
        market(c)
        act(c, F, 38, 0.22, "rest", "see", "", 2.43, 513, 994)
        with joint(c, 535, 1408, -7, 2.4):
            for front in (False, True):
                if front:
                    note(c, False)
                for side, color in [(-1, "3b5040"), (1, "95332d")]:
                    cuff(c, side * 124, 0, side, color, front)
        title = ["ОТКУДА СОТКА?"]
    shade(c, 0, 864, 0xFF152036, 0x00252934)
    shade(c, 0, 762, 0xFF111C33, 0x50342B33)
    shade(c, 1543, 377, 0x00162337, 0xFF10192D)
    text(c, "Я ВЕРНУЛСЯ В 2007-Й", 540, 307, 62, IVORY, 10)
    box(c, 385, 340, 310, 71, "983928", 19, 6, NAVY)
    text(c, "СЕРИЯ 4", 540, 391, 46)
    for j, line in enumerate(title):
        text(
            c,
            line,
            540,
            547 + 110 * j,
            103 if len(title) == 1 else 112,
            GOLD if not j else IVORY,
            15,
        )
    im = Image.fromarray(
        a.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    ).convert("RGB")
    im.save(root / (name + ".jpg"), quality=97, subsampling=0)
    return im


def covers():
    out = Image.new("RGB", (918, 850))
    for i, k in enumerate(names):
        im = cover(k)
        out.paste(im.resize((306, 544)), (i * 306, 0))
        out.paste(im.crop((0, 420, 1080, 1500)).resize((306, 306)), (i * 306, 544))
    out.save(w / "covers.jpg", quality=95)


def extras():
    covers()
    for v in ["A", "B"]:
        render(root / f"OPEN_{v}.mp4", 0, 360, version=v)
    a = start("profit")
    for old in [True, False]:
        render(w / ("old.mp4" if old else "new.mp4"), a, a + 540, old)
    filt = ";".join(
        f"[{i}:v]split=2[a{i}][b{i}];[a{i}]scale=540:960[s{i}];[b{i}]crop=540:520:354:380[e{i}]"
        for i in range(2)
    )
    filt += ";[s0][s1]hstack[s];[e0][e1]hstack[e];[s][e]vstack,setsar=1[v]"
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            w / "old.mp4",
            "-i",
            w / "new.mp4",
            "-filter_complex_threads",
            "1",
            "-filter_complex",
            filt,
            "-map",
            "[v]",
            "-map",
            "1:a",
            "-c:a",
            "copy",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-threads",
            "2",
            "-crf",
            "16",
            "-movflags",
            "+faststart",
            root / "ACTING_18s_AB.mp4",
        ],
        check=True,
    )
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            root / pub,
            "-vf",
            "scale=540:960:flags=lanczos",
            "-c:v",
            "libx264",
            "-threads",
            "2",
            "-preset",
            "veryfast",
            "-crf",
            "25",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            root / "PREVIEW_540x960.mp4",
        ],
        check=True,
    )


if __name__ == "__main__":
    extras()
