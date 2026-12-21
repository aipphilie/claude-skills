"""CPU animation primitives. Coordinates in pixels, time in frames at 30 fps."""

import json
import subprocess
from bisect import bisect_right
from contextlib import contextmanager
from dataclasses import dataclass
from math import acos, atan2, cos, hypot, sin
from pathlib import Path

import skia

WIDTH, HEIGHT, FPS = 1080, 1920, 30


def animate(frame, keys):
    """Cubic ease between (frame,value) keys. Duplicate a time for a hard cut."""
    i = bisect_right(keys, frame, key=lambda pair: pair[0])
    if not i or i == len(keys):
        return keys[max(0, i - 1)][1]
    a, x = keys[i - 1]
    b, y = keys[i]
    u = (frame - a) / (b - a)
    return x + (y - x) * u * u * (3 - 2 * u)


def blink(frame, events):
    return max((animate(frame - start, [(0, 0), (2, 1), (3, 1), (6, 0)]) for start in events), default=0)


@contextmanager
def joint(canvas, x, y, angle=0, sx=1, sy=None, pivot=(0, 0)):
    canvas.save()
    try:
        canvas.translate(x, y)
        canvas.rotate(angle)
        canvas.scale(sx, sx if sy is None else sy)
        canvas.translate(-pivot[0], -pivot[1])
        yield
    finally:
        canvas.restore()


def reach(shoulder, target, upper, lower, bend=1):
    """Two-bone IK. Parent hand-held props to the returned wrist."""
    x, y = shoulder
    dx, dy = target[0] - x, target[1] - y
    axis = atan2(dy, dx)
    d = max(1e-6, abs(upper - lower), min(hypot(dx, dy), upper + lower))
    projection = (d * d + upper * upper - lower * lower) / (2 * d * upper)
    arm = axis + bend * acos(max(-1, min(1, projection)))
    return (x + upper * cos(arm), y + upper * sin(arm)), (x + d * cos(axis), y + d * sin(axis))


@dataclass
class Dialogue:
    stem: Path
    start: int

    def __post_init__(self):
        data = json.loads(self.stem.with_suffix(".json").read_text())
        self.rate = data["rate"]
        self.cues = data["cues"]
        self.ends = [cue["end"] for cue in self.cues]

    def mouth(self, frame):
        sample = (frame - self.start) * self.rate / FPS
        i = bisect_right(self.ends, sample)
        if sample < 0 or i == len(self.cues):
            return "rest"
        return self.cues[i]["mouth"]


def mix(tracks, output, frames):
    """Tracks contain (audio path, start frame, gain dB). All starts are sample-exact."""
    cmd = ["ffmpeg", "-v", "error", "-y"]
    filters = []
    for i, (path, start, gain) in enumerate(tracks):
        cmd.extend(["-i", str(path)])
        filters.append(f"[{i}:a]aresample=48000,volume={gain}dB,adelay={start * 1600}S:all=1[a{i}]")
    labels = "".join(f"[a{i}]" for i in range(len(tracks)))
    filters.append(
        f"{labels}amix=inputs={len(tracks)}:normalize=0,"
        f"alimiter=limit=0.88:level=false:latency=true,apad,atrim=end_sample={frames * 1600}"
    )
    subprocess.run(cmd + ["-filter_complex", ";".join(filters), "-ac", "2", str(output)], check=True)


def render(draw, audio, output, frames=540, title="Сокровище · Проба озвучки · ElevenLabs", threads=1, crf=16):
    """Stream rasterized Skia frames into a software H.264 encoder."""
    surface = skia.Surface(WIDTH, HEIGHT)
    canvas = surface.getCanvas()
    cmd = [
        "ffmpeg",
        "-y",
        "-v",
        "error",
        "-f",
        "rawvideo",
        "-pixel_format",
        "bgra",
        "-video_size",
        f"{WIDTH}x{HEIGHT}",
        "-framerate",
        str(FPS),
        "-i",
        "-",
        "-i",
        str(audio),
        "-c:v",
        "libx264",
        "-threads",
        str(threads),
        "-preset",
        "veryfast",
        "-crf",
        str(crf),
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-metadata",
        f"title={title}",
        "-metadata",
        "comment=Voices by ElevenLabs · Free · Non-commercial test",
        "-movflags",
        "+faststart",
        str(output),
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        for frame in range(frames):
            canvas.clear(skia.ColorWHITE)
            with skia.AutoCanvasRestore(canvas):
                draw(canvas, frame)
            proc.stdin.write(surface.makeImageSnapshot().tobytes())
        proc.stdin.close()
        if proc.wait():
            raise subprocess.CalledProcessError(proc.returncode, cmd)
