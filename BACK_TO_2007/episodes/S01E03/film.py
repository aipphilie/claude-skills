from studio import render
from episode import draw, ROOT, N

if __name__ == "__main__":
    render(
        draw,
        "work/e3/master.wav",
        ROOT / "S01E03.mp4",
        N,
        "Я вернулся в 2007-й · Серия 3 · Галочка · ElevenLabs",
        2,
        crf=20,
    )
