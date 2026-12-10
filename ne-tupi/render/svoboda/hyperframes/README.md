# Сколько стоит твоя свобода

Монтажная проба по [сценарию «Не тупи»](../../idei/svoboda/scenariy-v4.md). 13,27 секунды, восемь сцен, 1080 × 1920. Без аудиодорожки.

Для просмотра откройте `index.html?play=1` в браузере через локальный HTTP-сервер. Щелчок по кадру запускает ролик заново. Для GSAP нужен доступ к cdn.jsdelivr.net.

Для проверки и экспорта из этой папки:

```sh
npx hyperframes lint
npx hyperframes validate
npx hyperframes inspect
npx hyperframes render --fps 30 --output svoboda.mp4
```
