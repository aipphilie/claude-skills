# Свобода v6 · Понедельник

Самостоятельная двадцатисекундная версия. 600 кадров, 30 кадров/с, 1080×1920. Заголовок и субтитры встроены. Звуковой дорожки нет.

В film.js массив cuts задаёт начало планов в кадрах, caps задаёт титры и индекс акцентного слова с нуля. Силуэт собирается из отрезков и дуг в локальных координатах таза. Поза в гамаке переходит из полёта через интерполяцию суставов. Все фазы движения зависят от номера кадра. Для проверки отдельных кадров передай номера через пробел после render.cjs.

Из этой папки с Node, Chromium, Playwright и FFmpeg

```sh
npm install --no-save --package-lock=false playwright
npx playwright install chromium
node render.cjs
ffmpeg -framerate 30 -i frames/%04d.jpg -frames:v 600 -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p -movflags +faststart -an svoboda-v6.mp4
```

Для системного Chromium задай переменную CHROMIUM с путём к программе. OUT меняет каталог кадров.

Пример расчёта для первого года по [правилу 4%](https://www.schwab.com/learn/story/beyond-4-rule-how-much-can-you-spend-retirement). 50 000 × 12 ÷ 0,04 = 15 млн. При 40 000 получаем 12 млн. Ориентир зависит от срока, инфляции, состава портфеля и доходности. Расчёт не гарантирует пожизненный доход.

Визуальное исследование — [силуэт в движении](https://www.artofthetitle.com/title/catch-me-if-you-can/) и [повторяющаяся форма](https://www.artofthetitle.com/title/monsters-inc/). Иллюстрации нарисованы кодом.
