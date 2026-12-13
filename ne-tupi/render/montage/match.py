"""Cut on a shared detail, e.g. a vault wheel and a pie chart. Pillow cards."""
from PIL import Image

def _view(frame, mark, target, diameter):
    x, y, size = mark
    ratio = size / diameter
    return frame.transform(frame.size, Image.Transform.AFFINE,
        (ratio, 0, x - target[0]*ratio, 0, ratio, y - target[1]*ratio),
        resample=Image.Resampling.BICUBIC)

def match_cut(a, b, k, source, destination, peak=1.35):
    """k in [0,1]. Marks are (center x, center y, diameter) after depth()."""
    if a.size != b.size or peak < 1 or min(source[2],destination[2]) <= 0:
        raise ValueError("Use equal cards, positive diameters and peak >= 1")
    if k <= 0: return a
    if k >= 1: return b
    center = tuple(v/2 for v in a.size)
    # Zoom far enough to center off-axis marks without exposing empty edges.
    def required(mark):
        distances = [min(p, 2*c-p)/c for p,c in zip(mark,center)]
        if min(distances) <= 0: raise ValueError("Mark must lie inside card")
        return mark[2]/min(distances)
    biggest = max(required(source), required(destination))*peak
    frame, mark = (a,source) if k < .5 else (b,destination)
    t = 1-abs(2*k-1)
    t = t*t*(3-2*t)
    # Interpolate the inverse camera transform (safe convex crop).
    inv = 1-t+t*mark[2]/biggest
    point = tuple(c+(v-c)*(1-t)/inv for v,c in zip(mark,center))
    return _view(frame,mark,point,mark[2]/inv)
