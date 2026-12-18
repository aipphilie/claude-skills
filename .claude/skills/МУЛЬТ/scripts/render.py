#!/usr/bin/env python3
"""CPU-only 2D cartoon renderer: transparent sprites + WAV lip sync + FFmpeg."""

from __future__ import annotations

import argparse
from array import array
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import wave

from PIL import Image, ImageOps


def run(command: list[str], description: str) -> None:
    result = subprocess.run(command, capture_output=True, text=True, errors="replace")
    if result.returncode:
        raise RuntimeError(f"{description}: {result.stderr.strip() or result.stdout.strip()}")


def resolve(scene_file: Path, value: str) -> Path:
    path = Path(value)
    return (path if path.is_absolute() else scene_file.parent / path).resolve()


def load_image(path: Path) -> Image.Image:
    if not path.is_file():
        raise FileNotFoundError(f"Нет картинки: {path}")
    with Image.open(path) as source:
        return source.convert("RGBA")


def resize(image: Image.Image, scale: float) -> Image.Image:
    if scale <= 0 or scale > 5:
        raise ValueError("Масштаб персонажа должен быть больше 0 и не больше 5")
    if scale == 1:
        return image
    dimensions = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
    return image.resize(dimensions, Image.Resampling.LANCZOS)


def overlay(canvas: Image.Image, sprite: Image.Image, x: int, y: int) -> None:
    """Compose a sprite without errors when it lies partly outside the frame."""
    left = max(0, x)
    top = max(0, y)
    right = min(canvas.width, x + sprite.width)
    bottom = min(canvas.height, y + sprite.height)
    if left >= right or top >= bottom:
        return
    clipped = sprite.crop((left - x, top - y, right - x, bottom - y))
    canvas.alpha_composite(clipped, dest=(left, top))


def wav_duration(path: Path) -> float:
    with wave.open(str(path), "rb") as audio:
        return audio.getnframes() / audio.getframerate()


def amplitude_cues(path: Path, hop: float = 0.05) -> list[tuple[float, float, str]]:
    """Low-cost fallback: amplitude gates mouth opening, not phoneme recognition."""
    chunks: list[float] = []
    with wave.open(str(path), "rb") as audio:
        if audio.getsampwidth() != 2 or audio.getnchannels() != 1:
            raise ValueError("Для анализа нужен mono PCM 16-bit WAV")
        rate = audio.getframerate()
        chunk_frames = max(1, int(rate * hop))
        while raw := audio.readframes(chunk_frames):
            samples = array("h")
            samples.frombytes(raw)
            if sys.byteorder != "little":
                samples.byteswap()
            level = math.sqrt(sum(sample * sample for sample in samples) / max(1, len(samples)))
            chunks.append(level)
    peak = max(chunks, default=0.0)
    if peak < 250:
        return [(i * hop, (i + 1) * hop, "A") for i in range(len(chunks))]
    cues = []
    for i, level in enumerate(chunks):
        ratio = level / peak
        shape = "D" if ratio >= 0.60 else "C" if ratio >= 0.32 else "B" if ratio >= 0.12 else "A"
        cues.append((i * hop, (i + 1) * hop, shape))
    return cues


def rhubarb_cues(rhubarb: str, wav_path: Path, json_path: Path) -> list[tuple[float, float, str]]:
    run([rhubarb, "-r", "phonetic", "-f", "json", "-o", str(json_path), str(wav_path)], "Rhubarb")
    data = json.loads(json_path.read_text(encoding="utf-8-sig"))
    return [(float(cue["start"]), float(cue["end"]), str(cue["value"])) for cue in data["mouthCues"]]


def shape_sprite(shape: str, sprites: dict[str, Image.Image]) -> Image.Image:
    if shape in sprites:
        return sprites[shape]
    # Rhubarb may emit extended E/F/G/H/X; basic mouth sets are enough to render.
    if shape == "X":
        return sprites["A"]
    if shape in ("E", "F", "G", "H"):
        return sprites.get("C", sprites.get("B", sprites["A"]))
    return sprites.get("B", sprites["A"])


def load_scene(scene_file: Path) -> tuple[dict, Image.Image, Image.Image, dict, dict, dict]:
    data = json.loads(scene_file.read_text(encoding="utf-8-sig"))
    size = data.get("size", [1280, 720])
    if len(size) != 2 or any(not isinstance(n, int) or n < 128 or n > 3840 for n in size):
        raise ValueError("size: два целых числа от 128 до 3840")
    width, height = size
    if width % 2 or height % 2:
        raise ValueError("Ширина и высота должны быть чётными для H.264/yuv420p")
    fps = int(data.get("fps", 24))
    if fps < 1 or fps > 60:
        raise ValueError("fps: от 1 до 60")
    person = data["character"]
    scale = float(person.get("scale", 1))
    base = resize(load_image(resolve(scene_file, person["base"])), scale)
    mouth = person["mouth"]
    sprite_paths = mouth["sprites"]
    if "A" not in sprite_paths:
        raise ValueError("Нужен mouth.sprites.A (закрытый рот)")
    sprites = {key: resize(load_image(resolve(scene_file, filename)), scale) for key, filename in sprite_paths.items()}
    eyes = person.get("eyes", {})
    blink_image = resize(load_image(resolve(scene_file, eyes["closed"])), scale) if eyes.get("closed") else None
    margin = max(16, int(max(width, height) * 0.04))
    background = load_image(resolve(scene_file, data["background"]))
    background = ImageOps.fit(background, (width + margin * 2, height + margin * 2), method=Image.Resampling.LANCZOS)
    data["_margin"] = margin
    data["_fps"] = fps
    data["_width"] = width
    data["_height"] = height
    return data, background, base, sprites, {"image": blink_image, **eyes}, person


def frame_at(t: float, data: dict, background: Image.Image, person_image: Image.Image,
             sprites: dict[str, Image.Image], eyes: dict, person: dict, shape: str) -> Image.Image:
    width, height, margin = data["_width"], data["_height"], data["_margin"]
    motion = data.get("motion", {})
    pan = float(motion.get("background_pan_px", 0))
    pan = max(-margin, min(margin, pan))
    shift = int(round(pan * math.sin(t * 0.6)))
    frame = background.crop((margin + shift, margin, margin + shift + width, margin + height))
    bob_px = float(motion.get("bob_px", 0))
    bob_hz = float(motion.get("bob_hz", 0.8))
    py = int(round(float(person.get("y", 0)) + bob_px * math.sin(2 * math.pi * bob_hz * t)))
    px = int(person.get("x", 0))
    scale = float(person.get("scale", 1))
    overlay(frame, person_image, px, py)
    mouth = person["mouth"]
    mx = px + round(float(mouth.get("x", 0)) * scale)
    my = py + round(float(mouth.get("y", 0)) * scale)
    overlay(frame, shape_sprite(shape, sprites), mx, my)
    blink = eyes.get("image")
    if blink is not None:
        period = max(0.3, float(eyes.get("every_seconds", 3.8)))
        duration = min(period / 2, max(0.03, float(eyes.get("duration_seconds", 0.12))))
        if t % period < duration:
            ex = px + round(float(eyes.get("x", 0)) * scale)
            ey = py + round(float(eyes.get("y", 0)) * scale)
            overlay(frame, blink, ex, ey)
    return frame


def main() -> None:
    parser = argparse.ArgumentParser(description="Бесплатная CPU-анимация 2D-персонажа из PNG")
    parser.add_argument("--scene", required=True, type=Path, help="JSON-файл сцены")
    parser.add_argument("--audio", required=True, type=Path, help="Аудио MP3/WAV/M4A")
    parser.add_argument("--output", required=True, type=Path, help="Выходной MP4")
    parser.add_argument("--lip-sync", choices=("auto", "rhubarb", "amplitude", "none"), default="auto")
    parser.add_argument("--rhubarb", default="rhubarb", help="Путь к rhubarb.exe или имя в PATH")
    parser.add_argument("--preview", type=Path, help="Дополнительно сохранить PNG-кадр")
    parser.add_argument("--preview-at", type=float, default=0.5, help="Секунда превью")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        parser.error("Не найден FFmpeg в PATH. См. README.md")
    scene_path = args.scene.resolve()
    audio_path = args.audio.resolve()
    if not scene_path.is_file() or not audio_path.is_file():
        parser.error("Не найден файл сцены или озвучки")
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    scene, background, character, sprites, eyes, person = load_scene(scene_path)
    fps, width, height = scene["_fps"], scene["_width"], scene["_height"]

    with tempfile.TemporaryDirectory(prefix="mult-") as temp_dir:
        temp = Path(temp_dir)
        wav = temp / "speech.wav"
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(audio_path),
             "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", str(wav)], "Подготовка аудио")
        duration = wav_duration(wav)
        if duration <= 0:
            raise ValueError("Пустая озвучка")
        executable = shutil.which(args.rhubarb) or (args.rhubarb if Path(args.rhubarb).is_file() else None)
        cues: list[tuple[float, float, str]] = []
        sync_mode = args.lip_sync
        if sync_mode == "rhubarb" and not executable:
            raise RuntimeError("Rhubarb не найден. Укажи --rhubarb путь_к_rhubarb.exe")
        if sync_mode in ("auto", "rhubarb") and executable:
            try:
                cues = rhubarb_cues(executable, wav, temp / "mouth.json")
                sync_mode = "rhubarb"
            except Exception as exc:
                if sync_mode == "rhubarb":
                    raise
                print(f"Rhubarb недоступен ({exc}); включаю амплитудный режим", file=sys.stderr)
        if sync_mode == "none":
            cues = []
        elif not cues:
            cues = amplitude_cues(wav)
            sync_mode = "amplitude"
        print(f"Рендер: {width}x{height}, {fps} fps, {duration:.2f} с, рот: {sync_mode}")

        command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo",
                   "-pix_fmt", "rgb24", "-s", f"{width}x{height}", "-r", str(fps), "-i", "pipe:0",
                   "-i", str(audio_path), "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                   "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
                   "-shortest", str(output)]
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        frame_count = math.ceil(duration * fps)
        cue_index = 0
        preview_saved = False
        try:
            for frame_index in range(frame_count):
                t = frame_index / fps
                while cue_index + 1 < len(cues) and cues[cue_index][1] <= t:
                    cue_index += 1
                shape = "A"
                if cues and cues[cue_index][0] <= t < cues[cue_index][1]:
                    shape = cues[cue_index][2]
                frame = frame_at(t, scene, background, character, sprites, eyes, person, shape)
                if args.preview and not preview_saved and t >= args.preview_at:
                    args.preview.parent.mkdir(parents=True, exist_ok=True)
                    frame.save(args.preview)
                    preview_saved = True
                assert process.stdin is not None
                process.stdin.write(frame.convert("RGB").tobytes())
        except (BrokenPipeError, OSError) as exc:
            raise RuntimeError(f"FFmpeg перестал принимать кадры: {exc}") from exc
        finally:
            if process.stdin and not process.stdin.closed:
                process.stdin.close()
        process.stdin = None
        _, error = process.communicate()
        if process.returncode:
            raise RuntimeError(f"Ошибка FFmpeg: {error.decode(errors='replace')}")
        print(f"Готово: {output} ({frame_count} кадров)")


if __name__ == "__main__":
    main()
