import skia
from PIL import Image

from acting import draw


def still(f, w=540):
    h = w * 16 // 9
    surface = skia.Surface(w, h)
    c = surface.getCanvas()
    c.scale(w / 1080, w / 1080)
    draw(c, f)
    return Image.frombytes("RGBA", (w, h), surface.makeImageSnapshot().tobytes(), "raw", "BGRA").convert(
        "RGB"
    )


def sheet(frames, cols, w, path):
    h = w * 16 // 9
    grid = Image.new("RGB", (w * cols, h * ((len(frames) + cols - 1) // cols)))
    for i, f in enumerate(frames):
        grid.paste(still(f, w), (i % cols * w, i // cols * h))
    grid.save(path, quality=94)


if __name__ == "__main__":
    sheet(
        [0, 31, 96, 122, 148, 174, 208, 223, 262, 308, 342, 409, 420, 460, 482, 526],
        4,
        270,
        ".build/check.jpg",
    )


def expressions():
    import json
    from pathlib import Path

    from faces import face
    from studio import joint

    folder = Path("art/hero/2007")
    presets = json.loads((folder / "poses.json").read_text())
    surface = skia.Surface(1440, 390)
    c = surface.getCanvas()
    c.clear(0xFFFFF2D6)
    for i, pose in enumerate(presets.values()):
        with joint(c, 180 + i * 360, 224):
            face(c, "hero", **pose)
    surface.makeImageSnapshot().save(str(folder / "expressions.png"), skia.kPNG)
