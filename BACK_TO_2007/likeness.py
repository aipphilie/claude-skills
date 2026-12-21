"""Reassemble the reference pose at native resolution and check every opaque pixel."""

from pathlib import Path

import numpy as np
import skia
from PIL import Image

from faces import face, models
from studio import joint


def compare():
    grid = Image.new("RGB", (1080, 700))
    for row, (name, model) in enumerate(models.items()):
        x, y = model.origin
        box = (x - 180, 0, x + 180, 350)
        grid.paste(Image.fromarray(model.rgb).crop(box), (0, row * 350))
        direction = 1 if name == "hero" else -1
        for col, pose in enumerate(
            [
                (0, (10, -6), 0, 0, 0, "rest", 10),
                (0.54 * direction, (14 * direction, -5 * direction), 0.08, 4, 6, "A", 3),
            ],
            1,
        ):
            surface = skia.Surface(480, 350)
            c = surface.getCanvas()
            c.clear(0xFF98C2D3)
            with joint(c, x, y):
                face(c, name, *pose)
            rgb = surface.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[
                :, :, :3
            ]
            if col == 1:
                interior = model.mask == 255
                count = np.count_nonzero(interior)
                if count < 50000 or not np.array_equal(rgb[interior], model.rgb[interior]):
                    raise ValueError(f"{name}: check source registration and layer masks")
                print(f"{name}: {count} opaque head pixels match the approved sheet")
            grid.paste(Image.fromarray(rgb).crop(box), (360 * col, row * 350))
    grid.save(Path("out/CAST_match.png"))


if __name__ == "__main__":
    compare()
