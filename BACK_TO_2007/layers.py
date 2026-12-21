"""Rebuild independent animation layers from the approved drawing coordinates."""

import json
from pathlib import Path

import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFilter

from drawing import path

FILTER = skia.SamplingOptions(skia.FilterMode.kLinear)


def coverage(d, width, height):
    surface = skia.Surface(width, height)
    surface.getCanvas().clear(0)
    surface.getCanvas().drawPath(path(d), skia.Paint(Color=skia.ColorWHITE, AntiAlias=True))
    return surface.makeImageSnapshot().toarray()[:, :, 3]


class Layer:
    def __init__(self, rgb, alpha):
        y, x = np.where(alpha)
        self.x, self.y = int(x.min()), int(y.min())
        region = np.s_[self.y : y.max() + 1, self.x : x.max() + 1]
        pixels = np.dstack((rgb[region], alpha[region])).astype(np.uint8)
        pixels[:, :, :3] = np.rint(pixels[:, :, :3] * (pixels[:, :, 3:] / 255.0))
        self.image = skia.Image.fromarray(
            pixels,
            colorType=skia.ColorType.kRGBA_8888_ColorType,
            alphaType=skia.AlphaType.kPremul_AlphaType,
            copy=True,
        )

    def draw(self, c, dx=0, dy=0):
        c.drawImage(self.image, self.x + dx, self.y + dy, FILTER)


class Model:
    def __init__(self, name, skin):
        folder = {"adult":"hero/2026","godfather":"godfather/2026"}.get(name,f"{name}/2007")
        spec = json.loads(Path(f"art/{folder}/masks.json").read_text())
        x, y = spec["offset"]
        self.origin = spec["origin"]
        w, h = 480, 380 if name in ("godfather","friend") else 350
        self.rgb = np.array(Image.open(spec["sheet"]).convert("RGB"))[y : y + h, x : x + w]
        self.mask = coverage(spec["outline"], w, h)
        base = self.rgb.copy()
        fill = list(bytes.fromhex(skin))

        def split(alpha):
            layer = Layer(self.rgb, (alpha > 0) * 255)
            base[alpha > 0] = fill
            return layer

        # Feathering on each ink stroke is carried in the original pixels.
        red, green, blue = self.rgb.transpose(2, 0, 1)

        def connected(allowed, seeds):
            # Flood fill only the binary stencil, never the source artwork.
            stencil = Image.fromarray(allowed.astype("uint8")).copy()
            for pt in seeds:
                assert stencil.getpixel(pt) > 0, pt
                ImageDraw.floodfill(stencil, pt, 2)
            return np.array(stencil) == 2

        self.brows = []
        seeds = (
            [[(229, 144)], [(326, 152), (362, 140)]] if name == "hero" else [[(129, 108)], [(205, 101)]]
        )
        for d, points in zip(spec["brows"], spec.get("seeds", seeds)):
            if not points:
                self.brows.append(None)  # Hidden by the fringe.
                continue
            zone = coverage(d, w, h) > 0
            ink = connected(zone & (red < 245), points)
            rim = np.asarray(Image.fromarray(ink.astype("uint8")).filter(ImageFilter.MaxFilter(5))) > 0
            self.brows.append(split((ink | (rim & (red > 209))) * 255))
        self.nose = split(coverage(spec["nose"], w, h))
        self.mouth = split(coverage(spec["mouth"], w, h))
        self.eyes = []
        yy, xx = np.mgrid[:h, :w] + 0.5
        for ex, ey, rx, ry, ix, iy, ir, jr in spec["eyes"]:
            r = ((xx - ex) / rx) ** 2 + ((yy - ey) / ry) ** 2
            eye = connected((r < 1.32) & ((red < 237) | (blue > 160)), [(int(ex), int(ey))])
            edge_ink = (yy < iy - 12) & (r > 0.52) & (red < 150) & (green < 93)
            if name == "friend":
                # Keep only the dark lash line above the olive iris.
                edge_ink &= red < 46
            inside = (r < 0.675) & ~edge_ink
            radius = ((xx - ix) / ir) ** 2 + ((yy - iy) / jr) ** 2
            original = radius < 1.16
            # Reconstruct the tiny portion of the iris concealed under the
            # original lid. Draw the contour over it at its new position.
            iris = self.rgb.copy()
            iris[~inside] = [70,90,100] if name=="godfather" else [81,88,52]
            alpha = np.clip((1.035 - radius) * 10, 0, 1) * 255
            alpha[inside & original] = 255
            sclera = self.rgb.copy()
            if name == "friend":
                sclera[inside] = [253, 251, 245]
            sclera[original & inside] = [253, 251, 245]
            margin = np.asarray(Image.fromarray(eye.astype("uint8")).filter(ImageFilter.MaxFilter(5))) > 0
            entire = eye | (margin & (red > 209))
            base[entire] = fill
            self.eyes.append(
                (
                    ex,
                    ey,
                    rx,
                    ry,
                    Layer(sclera, entire * 255),
                    Layer(iris, alpha),
                    Layer(self.rgb, (entire & ~inside) * 255),
                )
            )
        # Overlap the chin under the cheeks so opening the mouth cannot
        # produce a transparent seam. Keep the hair and jaw on separate pivots.
        seam = {"father":283,"godfather":316,"adult":300,"friend":313}.get(name,289)
        self.jaw = Layer(base, self.mask * (yy >= seam - 1))
        # Select the crown with a separate cut inside the dark hair fill.
        parting = 45 if name == "father" else 76
        self.crown = Layer(base, self.mask * (yy < parting))
        self.base = Layer(base, self.mask * (yy < seam) * (yy >= parting - 6))
        self.parting = parting
        self.seam = seam
