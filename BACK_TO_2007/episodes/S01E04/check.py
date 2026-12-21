"""Verification against recorded lines, frame clock and decoded media."""

import json, subprocess as sp
from PIL import Image
from edit import stamp
from scene import edit, start, root, pub
from bonus import names


def inspect(version):
    shots, _, subs = edit(version)
    lines = {
        r[0]: r[1:]
        for r in (
            line.split("|") for line in (root / "script.txt").read_text().splitlines()
        )
    }
    if version == "A":
        assert shots == json.loads((root / "timeline.json").read_text())
        assert list(lines) == [s["id"] for s in shots]
    assert {s["id"] for s in shots} == set(lines)
    n = 0
    for s in shots:
        assert n == s["start"] < s["end"]
        key = s["id"]
        who, tag, line = lines[key]
        assert len(s["mouth"]) == s["end"] - n
        assert s["source"] == {"hundred": "S01E02", "voice": "S01E03"}.get(
            key, "S01E04"
        )
        if who != "SFX":
            stem = root.parent / s["source"] / "takes" / key
            assert stem.with_suffix(".mp3").stat().st_size > 1000
            data = json.loads(stem.with_suffix(".json").read_text())
            assert "".join(data["characters"]).split("]")[-1].strip() == line, key
            assert (
                " ".join(x.replace("\n", " ") for a, b, x in subs if n <= a < s["end"])
                == line
            )
        else:
            assert set(s["mouth"]) == {"rest"}
        n = s["end"]
    assert 90 * 30 <= n <= 180 * 30
    assert start("call", version) <= (180 if version == "A" else 120)
    assert start("number", version) - start("turn", version) > 50
    prev = 0
    for a, b, s in subs:
        assert prev <= a < b <= n and 1 <= len(s.splitlines()) <= 2
        prev = b
    if version == "A":
        srt = (root / "S01E04.srt").read_text().strip().split("\n\n")
        assert len(srt) == len(subs)
        for i, ((a, b, s), entry) in enumerate(zip(subs, srt), 1):
            assert entry == f"{i}\n{stamp(a)} --> {stamp(b)}\n{s}"
        assert subs[-1][0] > start("which")
    return n


def verify(file, width, height, count):
    path = root / file
    streams = json.loads(
        sp.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", path]
        )
    )["streams"]
    v, a = streams
    assert (
        v["width"] == width
        and v["height"] == height
        and v["codec_name"] == "h264"
        and v["pix_fmt"] == "yuv420p"
    )
    assert v["avg_frame_rate"] == v["r_frame_rate"] == "30/1"
    assert (
        int(v["nb_frames"]) == count and abs(float(v["duration"]) - count / 30) < 0.001
    )
    assert (
        a["codec_name"] == "aac" and a["sample_rate"] == "48000" and a["channels"] == 2
    )
    assert abs(float(a["duration"]) - count / 30) < 0.045
    with path.open("rb") as src:
        assert b"moov" in src.read(96)
    if file == pub:
        assert v["sample_aspect_ratio"] == "1:1" and v["color_range"] == "tv"
        assert all(
            v[k] == "bt709"
            for k in ("color_space", "color_transfer", "color_primaries")
        )
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "2",
            "-i",
            path,
            "-map",
            "0:v:0",
            "-map",
            "0:a:0",
            "-f",
            "null",
            "-",
        ],
        check=True,
    )
    print(file, count, a["duration"], flush=True)


if __name__ == "__main__":
    n = inspect("A")
    inspect("B")
    for k in names:
        with Image.open(root / (k + ".jpg")) as im:
            assert im.size == (1080, 1920)
            im.verify()
    for file, x, y, num in [
        (pub, 1080, 1920, n),
        ("PREVIEW_540x960.mp4", 540, 960, n),
        ("ACTING_18s_AB.mp4", 1080, 1480, 540),
        ("OPEN_A.mp4", 1080, 1920, 360),
        ("OPEN_B.mp4", 1080, 1920, 360),
    ]:
        verify(file, x, y, num)
