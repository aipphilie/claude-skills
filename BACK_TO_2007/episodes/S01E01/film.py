from studio import render
from direct import draw, ROOT, N

if __name__ == "__main__":
    render(
        draw,
        "work/ep/master.wav",
        ROOT / "S01E01.mp4",
        N,
        "Я вернулся в 2007-й · Серия 1 · 93 дня · ElevenLabs",
        2,
    )
