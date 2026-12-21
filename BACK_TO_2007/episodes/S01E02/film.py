from studio import render
from stage import draw, ROOT, N

if __name__ == "__main__":
    render(
        draw,
        "work/e2/master.wav",
        ROOT / "S01E02.mp4",
        N,
        "Я вернулся в 2007-й · Серия 2 · Второй ключ · Версия 2 · ElevenLabs",
        2,
        crf=20,
    )
