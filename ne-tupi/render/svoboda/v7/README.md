# Свобода v7 · Белый фон

Вариация v6 с нейтральным городом, белыми сценами и серой механикой. Сохраняет 600 кадров, сюжет, русский текст и акценты. Стиль bars оставляет чёрные поля. Стиль white продолжает белый фон под заголовком и субтитрами.

Для сборки нужны Node.js, Playwright, Chromium и FFmpeg. Из этой папки выполните

```sh
npm install --no-save --package-lock=false playwright
npx playwright install chromium
node render.cjs
for style in white bars; do
  ffmpeg -framerate 30 -i "frames/${style}%04d.jpg" -frames:v 600 -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -movflags +faststart -an "svoboda-v7-$style.mp4"
done
```

Переменная CHROMIUM задаёт путь к системному браузеру. OUT позволяет сменить папку кадров. Для превью можно передать номера кадров после render.cjs. Исходная цветная версия и пояснения к финансовому примеру лежат в [v6](../v6/README.md).
