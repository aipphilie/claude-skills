import stage  # noqa: F401 - registers the approved friend panel in faces.models
from heads import *
from PIL import Image
import faces

out = Image.new("RGB", (7 * 340, 3 * 360))
for j, n in enumerate([H, F, D]):
    x, y = spec[n]["origin"]
    out.paste(
        Image.fromarray(faces.models[n].rgb).crop((x - 170, y - 180, x + 170, y + 180)),
        (0, 360 * j),
    )
    for i, lid in enumerate([0, 0, 0.5, 0.95, 1, 0]):
        a = skia.Surface(340, 360)
        c = a.getCanvas()
        c.clear(0xFF91B7C8)
        with joint(c, 170, 180):
            face(
                c,
                n,
                (1 if not j else -1) * (0.87 if i else 0),
                (10 if not i else -13, -6),
                lid,
                0,
                0,
                "rest",
                10,
            )
        out.paste(
            Image.fromarray(
                a.makeImageSnapshot().toarray(
                    colorType=skia.ColorType.kRGBA_8888_ColorType
                )
            ),
            (340 * (i + 1), 360 * j),
        )
out.save("work/e4/poses.png")
out.thumbnail((1190, 540))
out.save("work/e4/small.png")
