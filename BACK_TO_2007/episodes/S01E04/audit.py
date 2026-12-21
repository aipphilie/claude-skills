"""Generate lossless local inspection sheets without adding intermediate frames to git."""

from scene import root, pub, draw, skia, w, start, edit
import subprocess as sp
from PIL import Image
import numpy as np
import sys


def source(n, old=False):
    a = skia.Surface(1080, 1920)
    draw(a.getCanvas(), n, old)
    return Image.fromarray(
        a.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    ).convert("RGB")


def decode(n, preview=False):
    wid, h = (540, 960) if preview else (1080, 1920)
    path = root / ("PREVIEW_540x960.mp4" if preview else pub)
    b = sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-threads",
            "1",
            "-ss",
            str(n / 30),
            "-i",
            path,
            "-frames:v",
            "1",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-",
        ]
    )
    return Image.frombytes("RGB", (wid, h), b)


def contact(nums, name, cols, width=108):
    height = width * 16 // 9
    out = Image.new("RGB", (width * cols, height * ((len(nums) + cols - 1) // cols)))
    for j, n in enumerate(nums):
        out.paste(
            source(n).resize((width, height)), (j % cols * width, j // cols * height)
        )
    out.save(w / (name + ".png"))


def proof(preview=False):
    n = start("number") + 45
    for i in [n, start("turn") + 39, start("mine") + 53]:
        a, b = source(i), decode(i)
        a.save(w / f"{i}-skia.png")
        b.save(w / f"{i}-decoded.png")
        if preview:
            decode(i, True).save(w / f"{i}-preview.png")
        if i == n:
            old = source(i, True)
            old.save(w / "old.png")
            out = Image.new("RGB", (3 * 448, 772))
            for j, im in enumerate([old, a, b]):
                out.paste(im.crop((476, 424, 924, 1196)), (j * 448, 0))
            out.save(w / "pixels.png")
            raw = np.array(a)
            encoded = np.array(b)
            for label, code in [
                ("skin", "fdc18b"),
                ("ink", "2e1918"),
                ("sclera", "fffcf4"),
                ("suit", "3b5040"),
            ]:
                mask = np.all(raw == list(bytes.fromhex(code)), axis=2)
                assert mask.sum() > 200
                print(label, code, np.median(encoded[mask], axis=0))
        if i == start("turn") + 39:
            b.crop((50, 579, 990, 1110)).save(w / "read.png")


if __name__ == "__main__":
    if "hands" in sys.argv:
        for key in ["hundred", "turn", "return"]:
            shot = next(s for s in edit("A")[0] if s["id"] == key)
            contact(range(shot["start"], shot["end"]), key, 12, 81)
        contact(
            [
                start(k) + i
                for k, i in [
                    ("age", 145),
                    ("price", 12),
                    ("paid", 20),
                    ("write", 58),
                    ("trust", 24),
                    ("trust", 105),
                    ("dial", 54),
                    ("dial", 122),
                    ("which", 53),
                ]
            ],
            "beats",
            3,
            216,
        )
    else:
        proof("preview" in sys.argv)
