#!/usr/bin/env python3
"""Join MP4 clips encoded with the same resolution, FPS, video/audio codecs."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile


def main() -> None:
    parser = argparse.ArgumentParser(description="Объединить одинаково закодированные MP4 без перекодирования")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("clips", type=Path, nargs="+", help="Клипы в порядке воспроизведения (минимум 2)")
    args = parser.parse_args()
    if len(args.clips) < 2:
        parser.error("Укажи минимум два MP4")
    if not shutil.which("ffmpeg"):
        parser.error("FFmpeg не найден в PATH")
    clips = [clip.resolve() for clip in args.clips]
    output = args.output.resolve()
    if any(not clip.is_file() for clip in clips):
        parser.error("Один из входных MP4 не существует")
    if output in clips:
        parser.error("Нельзя переписывать исходный клип выходным файлом")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="mult-join-") as temp_dir:
        listing = Path(temp_dir) / "clips.txt"
        rows = ["ffconcat version 1.0"]
        for clip in clips:
            # ffconcat single quote escaping as documented by FFmpeg (paths normalized for Windows).
            safe_path = clip.as_posix().replace("'", "'\\''")
            rows.append(f"file '{safe_path}'")
        listing.write_text("\n".join(rows) + "\n", encoding="utf-8")
        result = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-safe", "0",
                                 "-f", "concat", "-i", str(listing), "-c", "copy", "-movflags",
                                 "+faststart", str(output)], capture_output=True, text=True, errors="replace")
        if result.returncode:
            raise RuntimeError(f"Ошибка объединения (все MP4 должны иметь один кодек/fps/размер): {result.stderr}")
        print(f"Готово: {output} ({len(clips)} клипов)")


if __name__ == "__main__":
    main()
