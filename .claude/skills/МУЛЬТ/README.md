# МУЛЬТ: бесплатная анимация картинок ChatGPT

Рабочий Skill и CPU-движок для Windows-ноутбука даже с 1 ГБ VRAM. Все кадры обрабатываются процессором, финальное видео создаётся через FFmpeg. Нужны **Python 3.10+**, библиотека **Pillow** и установленный **FFmpeg**. **Rhubarb** необязателен: он улучшает синхронизацию рта с записью.

## Три чата с допросом перед производством

Начни с [prompts/README.md](prompts/README.md). Там лежат три готовых промпта для отдельных чатов: [сценарист](prompts/01-СЦЕНАРИСТ.md), [художник](prompts/02-ХУДОЖНИК.md), [аниматор](prompts/03-АНИМАТОР.md). Каждый чат задаёт вопросы небольшими порциями, фиксирует ответы и готовит материалы для следующего этапа.

## Установка

1. Установи Python с [python.org/downloads](https://www.python.org/downloads/) и FFmpeg с [ffmpeg.org/download.html](https://ffmpeg.org/download.html). Проверь в PowerShell: `py -3 --version`, `ffmpeg -version`.
2. Перейди в папку `.claude/skills/МУЛЬТ` внутри репозитория.
3. Выполни `powershell -ExecutionPolicy Bypass -File .\scripts\setup.ps1` для создания локальной `.venv` и установки Pillow. Скрипт проверит FFmpeg.
4. По желанию скачай **Windows release** [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync/releases), распакуй и передавай путь к `rhubarb.exe` через флаг `--rhubarb` либо добавь его в PATH. Для русского языка режим `phonetic` уже выбран в коде.

## Проверочный ролик

Команды выполняются из папки `МУЛЬТ`:

```powershell
.\.venv\Scripts\python.exe scripts\make_demo.py --output demo
.\.venv\Scripts\python.exe scripts\render.py --scene demo\scene.json --audio demo\demo_audio.wav --output demo\demo.mp4 --lip-sync amplitude --preview demo\preview.png
```

Появятся `demo/demo.mp4` и `demo/preview.png`. Тестовый WAV содержит искусственный тон с паузами, **не человеческую речь**. Демонстрация проверяет, что кадры собираются и рот открывается по громкости.

## Реальная сцена

Подготовь в папке эпизода:

```text
01-episode/
  background.png
  hero_no_mouth.png
  eyes_closed.png           # необязательно
  mouth/A.png               # закрытый рот
  mouth/B.png               # приоткрытый
  mouth/C.png               # широкий
  mouth/D.png               # максимально открытый
  voice.mp3                 # твоя озвучка
  scene.json
```

В `scene.json` задаются `size`, `fps`, фон, положение и масштаб персонажа, смещение рта/глаз, интенсивность движения. Для шаблона **используй сгенерированный `demo/scene.json`**, заменив пути и координаты под своего персонажа. Все пути внутри JSON считаются относительно самого `scene.json`.

```powershell
.\.venv\Scripts\python.exe scripts\render.py --scene C:\videos\01-episode\scene.json --audio C:\videos\01-episode\voice.mp3 --output C:\videos\01-episode\render.mp4 --lip-sync auto --preview C:\videos\01-episode\preview.png
```

Если Rhubarb не установлен, `auto` использует громкость речи. Этот способ не понимает фонемы и даёт условную анимацию рта. С Rhubarb lip sync становится точнее, но для русского всё равно нужна визуальная проверка. Если Mouth sprites ещё нет, их можно сделать из ChatGPT-картинки в бесплатном графическом редакторе, см. [CHATGPT-ART.md](references/CHATGPT-ART.md).

## Несколько сцен в одном видео

Для каждого плана создай свою конфигурацию и фрагмент озвучки. Параметры размера, частоты кадров и кодека должны совпадать. Затем:

```powershell
.\.venv\Scripts\python.exe scripts\join.py --output C:\videos\episode.mp4 C:\videos\shot1.mp4 C:\videos\shot2.mp4
```

`join.py` использует FFmpeg concat без перекодирования, поэтому все входные ролики должны иметь одинаковые параметры. Если нужно сводить звук, подгонять длительности, добавлять субтитры или переходы, делай это на отдельном этапе монтажа.

## Советы для слабого ноутбука

- Начни с 1280×720 и 24 fps (16:9) или 720×1280 и 24 fps (9:16). Сначала сделай рендер 3–5 секунд.
- Готовь PNG в размере, достаточном для кадра. Не подставляй гигантские 4K-изображения в каждую сцену.
- Храни промежуточные кадры в памяти: `render.py` поточно отправляет изображения в FFmpeg и не сохраняет тысячи PNG.
- Встроенный скрипт создаёт только простую 2D-анимацию. Для руки, походки, смены позы и новых ракурсов подготовь дополнительные спрайты или отдельные клипы в OpenToonz/Synfig.
- Не добавляй озвучку MP3 и готовые MP4 в Git; храни их в рабочей папке эпизода.

Инструменты: [Pillow](https://pillow.readthedocs.io/), [FFmpeg](https://ffmpeg.org/), [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync).
