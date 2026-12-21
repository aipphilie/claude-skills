"""Known RGB patches through the actual render pipeline and tagged decoder."""

import render
from scene import skia, w
import numpy as np, subprocess as sp

colors = ["000000", "ffffff", "fdc18b", "3b5040"]


def bars(c, *args):
    for i, code in enumerate(colors):
        c.drawRect(
            skia.Rect.MakeXYWH(270 * i, 0, 270, 1920),
            skia.Paint(Color=int("ff" + code, 16)),
        )


if __name__ == "__main__":
    render.draw = bars
    path = w / "bars.mp4"
    render.render(path, 0, 5)
    raw = sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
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
    arr = np.frombuffer(raw, np.uint8).reshape((1920, 1080, 3))
    for i, col in enumerate(colors):
        sample = arr[954, 135 + 270 * i]
        print(col, sample)
        assert np.max(abs(sample.astype(int) - list(bytes.fromhex(col)))) <= 5
