# Пропавшая четверть

20 секунд, 600 кадров, 30 fps. Немой рилс с русскими субтитрами. В лупе героя видна стоимость одной пачки. На сканере сгиб показывает половину текущей суммы. Призрачные контуры показывают, сколько денег не хватает для возврата к исходным 10 000 ₽.

В папке v1 с Node.js, Playwright, Chromium и FFmpeg

```sh
npm install --no-save --package-lock=false playwright
npx playwright install chromium
node render.cjs
ffmpeg -framerate 30 -i frames/%04d.jpg -vf scale=1080:1920:in_range=full:out_range=tv,format=yuv420p -c:v libx264 -crf 17 -preset fast -movflags +faststart -an chetvert.mp4
```

Переменная CHROMIUM переопределяет путь к браузеру. Для проверки одного плана укажи кадры после render.cjs через пробел. В film.js массивы shots и words задают время склеек и титров.
