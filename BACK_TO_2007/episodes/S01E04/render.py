from scene import *
import subprocess as sp, time, sys


def render(file, a, b, old=False, version="A", scale=1, preset="veryfast", crf=17):
    ts = time.time()
    vf = "scale=1080:1920:flags=lanczos+accurate_rnd:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709"
    cmd = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pixel_format",
        "bgra",
        "-video_size",
        f"{1080 * scale}x{1920 * scale}",
        "-framerate",
        "30",
        "-i",
        "-",
        "-ss",
        str(a / 30),
        "-t",
        str((b - a) / 30),
        "-i",
        w / (version + ".wav"),
        "-vf",
        vf,
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-color_range",
        "tv",
        "-c:v",
        "libx264",
        "-x264-params",
        "colorprim=bt709:transfer=bt709:colormatrix=bt709",
        "-preset",
        preset,
        "-crf",
        str(crf),
        "-threads",
        "2",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-movflags",
        "+faststart",
        "-metadata",
        "comment=Voices by ElevenLabs · Free · non-commercial",
        file,
    ]
    surf = skia.Surface(1080 * scale, 1920 * scale)
    c = surf.getCanvas()
    c.scale(scale, scale)
    with sp.Popen(cmd, stdin=sp.PIPE) as p:
        for i in range(a, b):
            with skia.AutoCanvasRestore(c):
                draw(c, i, old, version)
            p.stdin.write(surf.makeImageSnapshot().tobytes())
        p.stdin.close()
        assert p.wait() == 0
    print(file, b - a, round(time.time() - ts, 2), flush=True)


if __name__ == "__main__":
    a = start("profit")
    if "trial" in sys.argv:
        for old in [True, False]:
            render(w / ("old.mp4" if old else "new.mp4"), a, a + 540, old)
        render(
            w / "native.mp4",
            start("number") + 45,
            start("number") + 65,
            preset="medium",
        )
        render(
            w / "double.mp4",
            start("number") + 45,
            start("number") + 65,
            scale=2,
            preset="medium",
        )
    else:
        render(root / pub, 0, edit("A")[0][-1]["end"])
