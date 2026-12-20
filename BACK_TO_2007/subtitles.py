"""Generate optional subtitles. Video master stays clean."""

from pathlib import Path


def stamp(f, ass=False):
    ms = round(f * 1000 / 30)
    if ass:
        return f"0:00:{ms // 1000:02}.{round(ms % 1000 / 10):02}"
    return f"00:00:{ms // 1000:02},{ms % 1000:03}"


def write(scene):
    srt = []
    ass = [
        r"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Kitchen,DejaVu Sans,55,&H00F3FCFF,&H0000FFFF,&H0014182C,&H40000000,-1,0,0,0,100,100,0,0,1,5,1,2,70,100,442,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""
    ]
    for i, (line, key, split) in enumerate(
        zip(
            scene["lines"],
            ["смотришь", "сметане", "забыл", "обниму", "спрашиваешь"],
            ["так", None, "как", "тебя", "спрашиваешь"],
        ),
        1,
    ):
        a, b = line["start"], line["end"]
        text = line["text"]
        if split:
            text = text.replace(" " + split, "\n" + split)
        srt.append(f"{i}\n{stamp(a)} --> {stamp(b)}\n{text}\n")
        text = text.replace("\n", r"\N").replace(key, r"{\c&H44E3FF&}" + key + r"{\c}")
        if i in (3, 4):
            text = r"{\pos(657,1412)}" + text
        ass.append(f"Dialogue: 0,{stamp(a, True)},{stamp(b, True)},Kitchen,,0,0,0,,{text}")
    Path("out/ACTING_18s.srt").write_text("\n".join(srt))
    Path("out/ACTING_18s.ass").write_text("\n".join(ass) + "\n")
