# Когда уже сыграем? · полный рилс

[Телефон](dvor-full.mp4) · [Full HD](dvor-full-hd.mp4) · [Текст диктора](script.txt) · [Субтитры](subs.srt) · [Сценарий и источники](../../../idei/vstrecha/README.md)

60,8 с, 1824 кадра при 30 кадрах/с. Тестовый макет, без публикации. Одиннадцать лайков и состав чата вымышлены. Доля дохода указана Ярославом, документы пока не приложены. См. [ограничения размещения](../../../branding/ne-vpn/REELS.md).

## Звук

13 декабря 2026 года запрос ElevenLabs v4 вернул HTTP 401 payment_issue. Вместо голоса канала использован локальный черновой голос [Piper ru_RU-dmitri-medium](https://huggingface.co/rhasspy/piper-voices/tree/main/ru/ru_RU/dmitri/medium), [карточка модели](https://huggingface.co/rhasspy/piper-voices/blob/main/ru/ru_RU/dmitri/medium/MODEL_CARD). Исходная черновая озвучка draft.wav сохранена для точного повтора. Синтезировать снова для сборки не требуется. Эффекты из ne-tupi/zvuki.

## Повтор сборки

Из этого каталога с Python 3, Node.js, Playwright, Chromium и FFmpeg с libx264

```sh
python3 mix.py
CHROMIUM=/usr/bin/chromium node render.cjs
mkdir -p out
bash encode.sh out
```

mix.py сводит звуки и создаёт SRT. Тайминги в lines.json и cuts.json указаны в кадрах. Движение и склейки в long.js привязаны к текущей озвучке. Для другой локальной читки нужны piper-tts 1.9.1 и файлы модели .onnx и .onnx.json рядом. Команда python3 draft.py ПУТЬ_К_ONNX перезапишет draft.wav и cuts.json.

Для отдельного запроса ElevenLabs после восстановления оплаты запустить python3 voice.py с ELEVENLABS_API_KEY в окружении. Это расходует квоту. Скрипт создаёт voice.mp3 и align.json. Под новую читку нужно заново синхронизировать титры, границы сцен, длину рендера и микс. Резервный голос не выдавать за голос канала.
