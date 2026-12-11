# Сколько стоит твоя свобода · v5

Русский короткий вариант без звука, 724 кадра при 30 fps. За основу взят монтаж v4 из рабочей папки. Полный выпуск с озвучкой в соседней папке kod не меняется.

Нужны Node.js, Playwright с Chromium, GSAP и ffmpeg. Запуск из этой папки.

```sh
npm install --no-save --package-lock=false gsap@3.14.2 playwright@1.62.1
npx playwright install chromium
node build.cjs
node render.cjs --check
node render.cjs
ffmpeg -framerate 30 -i frames/%04d.jpg -frames:v 724 -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -movflags +faststart -an svoboda-v5.mp4
```

Можно указать пути GSAP_FILE и CHROMIUM для локальных установок. После сборки открой index.html?play для просмотра. Команда с --check пишет отдельные кадры в frames, а --cuts сохраняет начало новых планов в fixed. Для полного видео нужен запуск без флагов.

План и тексты находятся в build.cjs, движения камеры в timeline.js, точки контакта героя в motion.js. Числа в blocking задают сцену, селектор, точку захвата в процентах, стопы X/Y, рост и секунды начала жеста, касания и отпускания. Сцены 8 и 9 используют один отсчёт времени.
