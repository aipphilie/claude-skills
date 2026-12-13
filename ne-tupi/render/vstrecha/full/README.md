# Когда уже сыграем? · полный рилс

[Смотреть Full HD с голосом канала](Dvor-1080p.mp4)

13 декабря 2026 года повторная генерация ElevenLabs v4 прошла успешно. 1080 × 1920, 30 кадров/с, 1889 кадров, около 63 секунд. Убрана нижняя служебная надпись. Доля пожертвований указана со слов автора. [Ограничения размещения](../../../branding/ne-vpn/REELS.md) сохраняются.

В каталоге проекта запустить `CHROMIUM=/usr/bin/chromium bash master.sh` с Node.js, Playwright, FFmpeg и Python 3. Используются сохранённые voice.mp3 и align.json. Нового запроса к API нет. sync.py сверяет весь текст с посимвольной разметкой и связывает 34 фразы с исходными кадрами. render.cjs интерполирует время анимации между ними. mix.py пересчитывает звуковые акценты и channel.srt. Для повторного экспорта выбрать пустой каталог проекта с исходниками или заранее перенести предыдущий MP4.

## Архив первой сборки с Piper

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
