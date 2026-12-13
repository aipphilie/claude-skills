# Русская озвучка для «Не тупи»

Для пробы взяли одну фразу из двух реплик. В папке лежат тестовый SRT, адаптер и примеры голосов. Фирменную озвучку канала не меняли.

## Что установлено в облачной среде

- [Stickman Video Director](https://github.com/kaomei/stickman-video-director/tree/b45664e18657e50f62198bf47f19e52856b65ba3/skills/directing-stickman-videos) для раскадровки и анимации. Выбирай русский язык и вертикальный кадр явно.
- [OpenCreator](https://github.com/krillinai/OpenCreator/tree/a0793dbeeaf4f05b97771301cca924e2b613d77c/skills) даёт семь инструкций для CLI. В том числе krillinai-tts озвучивает SRT, krillinai-subtitle работает с субтитрами, krillinai-render-vertical собирает вертикальное видео. Инструкции лежат в ~/.agents/skills. Для новой среды скопируй туда подпапки skills из указанных ревизий. Для Stickman в его каталоге установи зависимости через npm ci.
- В runtime/krillinai из указанной ревизии OpenCreator собери с Go 1.25 командой `go build -o "$HOME/.local/bin/krillinai-cli" ./cmd/cli`. Нужны ffmpeg и ffprobe. Рабочий каталог для теста в этой среде — /workspace/scratch/nt-dub.

## Как повторить

В отдельном Python-окружении установи edge-tts==7.4.2. Сохрани edge_bridge.py как исполняемый edge-tts в PATH с первой строкой #! и абсолютным путём к Python этого окружения. Адаптер принимает параметры OpenCreator --text-file и --output, преобразует MP3 в WAV и использует системные сертификаты. Обычные команды Edge TTS тоже работают.

В новом пустом каталоге с копией example.srt выполни

```bash
mkdir -p config
printf '[tts]\nprovider = "edge-tts"\n' >config/config.toml
krillinai-cli tts --workdir "$PWD/run" --input-srt "$PWD/example.srt" \
  --line-mode target-only --voice ru-RU-DmitryNeural --audio-only
ffprobe -v error -show_entries format=duration run/tts_final_audio.wav
edge-tts --voice ru-RU-DmitryNeural --rate=+15% \
  --text 'Ты купил вещь в два раза дешевле. А теперь посчитай, сколько раз ты её покупал.' \
  --write-media fast.mp3
```

Edge TTS передаёт текст Microsoft через интернет. Ключ ElevenLabs не используется. При обрыве связи проверь длительность и повтори только неудачные фрагменты. Перед коммерческим размещением проверь условия сервиса. Для подачи целой фразы сравни Dmitry.mp3 и Dmitry-fast.mp3. Для синхронного дубляжа сравни с OpenCreator-Dmitry.mp3. Второй фрагмент стартует примерно на третьей секунде, в конце нет заполнения до 7 секунд. При монтаже сверяй длину с видеорядом.

Для женского голоса укажи ru-RU-SvetlanaNeural и другой рабочий каталог. Svetlana-ru.mp3 собран из двух реплик без подгонки. OpenCreator-Svetlana.mp3 получен через CLI после повторных запросов. При проверке отработали оба русских голоса. Для каждой пробы использовался только текст example.srt. Видео и фирменный голос в Microsoft не загружались.

## Синхронизация Stickman на русском

В указанной ревизии в scripts/edge-tts-narrate.mjs два регулярных выражения удаляли кириллицу. Обе реплики получали старт 0,23 с. После установки запусти stickman_ru.py интерпретатором окружения с edge-tts. Скрипт изменяет установленный диктор в ~/.agents/skills, включает Unicode и настраивает этот Python и системные сертификаты. После обновления проверяй совместимость.

Пример запуска из этой папки

```bash
node ~/.agents/skills/directing-stickman-videos/scripts/edge-tts-narrate.mjs "$PWD/stick-demo.json" /tmp/stick-demo
```

Дмитрий +10%, 6,141 с. Получены 15 отметок слов и две последовательные реплики 0,230–2,676 с и 3,066–5,940 с. Сохранили исходную речь в Stickman.m4a и пересчитали JSON после исправления на тех же событиях WordBoundary. В новом сценарии отдельно сверяй числа и сокращения, которые синтезатор может развернуть в несколько слов.
