# Мои скиллы для Claude Code

Открывайте облачную сессию Claude Code с этим репозиторием, и скиллы подключатся автоматически.

- `.claude/skills/` — скиллы: HyperFrames, ui-ux-pro-max, taste-skill, impeccable, emilkowalski/skills
- `.claude/skills/идеи-сериалов`, `.claude/skills/мастер-рилс-сериалов` — мои скиллы: идеи мистических сериалов и производство рилсов (сценарий, озвучка, анимация, монтаж, звук)
- `.claude/skills/yarik-ideas`, `.claude/skills/yarik-montage` — скиллы канала «Как работает Ярик»: идеи роликов и монтаж Reels. В каждой папке лежит полная концепция `КОНЦЕПЦИЯ.md`
- `.claude/skills/sud-prisyazhnyh` — суд присяжных для рилсов Ярика: гений по хукам, 20 агентов-зрителей, тролль, друг с репостом, алгоритм Инсты, адвокат Ярика и судья. Дай сценарий и напиши «запусти суд». Zip для claude.ai — `zip/yarik/sud-prisyazhnyh.zip`
- `.claude/skills/petlya-vovlechennosti` — петля вовлечённости: прокачивает сценарий рилса по 6 шагам (шок, интрига, пружина, катарсис с поворотом, перенос симпатии, условный рефлекс), ставит оценки и выдаёт исправленный сценарий. Zip для claude.ai — `zip/yarik/petlya-vovlechennosti.zip`
- `.claude/skills/lestnica-zagadki` — «Лестница загадки»: рилс из 4 ступеней состояния зрителя (Стоп → Поворот → Азарт → Вау) с замыканием в финале. Дай тему, и скилл выдаст сценарий с таймингом, мостиками, словами для субтитров и тем, что рисовать на каждом слове. Внутри 5 приёмов удержания (бомба Хичкока, «но/поэтому», без заставки, перезацеп MrBeast, уход в следующий рилс), вариант ролика-списка «N приёмов», система КЗКР для экспертных рилсов (крючок с тегами, завязка-продажа, решение «американскими горками») и готовый пример для съёмки. Zip для claude.ai — `zip/yarik/lestnica-zagadki.zip`
- `ne-tupi/` — папка проекта «Не тупи»: правила монтажа и канала (`PRAVILA.md`), человечек (2D, 3D, 17 анимаций, `CHELOVECHEK.md`), сценарии рилсов и YouTube, конвейер рендера, голос, оформление, эффект «жидкое стекло»
- `taksist-ashot/` — папка проекта «Таксист Ашот»: сценарии серий, суды, раскадровки, персонажи, черновые видео
- `.claude/skills/taksist-ashot` — сериал Reels «Таксист Ашот»: персонажи кодом (Ашот + конструктор пассажиров), салон, инфографика, субтитры, озвучка, звук, рендер на Remotion. правила, голоса, движок
- `.claude/skills/МУЛЬТ` — бесплатная CPU-анимация картинок из ChatGPT на слабом ноутбуке (1 ГБ VRAM): спрайты, движение и моргание, Rhubarb Lip Sync или амплитудный рот под русскую озвучку, FFmpeg MP4, готовый демонстрационный проект и скрипты для Windows. В `prompts/` находятся три отдельных промпта **с поэтапным допросом** для чатов сценариста, художника и аниматора.
- `.claude/skills/ushi` — уши для Claude: **Openverse** (где взять звук, CC0), **Real SFX** ([opus-sound-layer](https://github.com/Bodila51/opus-sound-layer), MIT — библиотека живых записей, микс, QA), **PANNs** (нейросеть слушает ролик и говорит, что и где звучит). Подключён к скиллам Ашота, Ярика и мистических сериалов. В новой сессии: «поставь уши» → `bash .claude/skills/ushi/scripts/setup.sh`
- `.claude/skills/ig-*` — 13 скиллов для Instagram из [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) (MIT): `/ig-reel` (хуки, сценарий, раскадровка по времени), `/ig-caption`, `/ig-human` и др. Шаблон голоса — `.claude/skills/ig-reel/voice-template.md`, заполненный кладите в `~/.claude/instagram/voice.md`
- `zip/instagram/` — те же 13 скиллов Instagram в zip, по одному на скилл, для загрузки в claude.ai (Настройки → скиллы)
- `.claude/skills/yt-*` — 11 скиллов для YouTube из [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (MIT): `/yt-script` (сценарий по 21 формуле хука с оценкой хука), `/yt-package` (название + превью вместе), `/yt-edit` (монтажный лист по транскрипту), `/yt-retention` (где уходят зрители), `/yt-shorts`, `/yt-chapters`, `/yt-seo`, `/yt-comment`, `/yt-plan`, `/yt-audit`, `/yt-viral`. Шаблон голоса — `.claude/skills/yt-script/voice-template.md`, заполненный кладите в `~/.claude/youtube/voice.md`
- `youtube-agent-skill/` — полная копия репозитория [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) как есть (MIT): скиллы, плагин `.claude-plugin`, шаблон голоса, README и лицензия автора
- `zip/youtube/` — те же 11 скиллов YouTube в zip, по одному на скилл, для загрузки в claude.ai (Настройки → скиллы)
- `.claude/skills/higgsfield-*` — скиллы Higgsfield (генерация картинок и видео)
- `.mcp.json` — MCP-сервер [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) 0.12.1 (граф кода: поиск функций, связей, архитектуры). Включается сам в каждой сессии, при старте индексирует репо в фоне, а к каждому сообщению хук добавляет напоминание пользоваться его инструментами
- `.claude/settings.json` — плагин Remotion (подтягивается из маркетплейса remotion-dev/claude-code-plugin) и автоустановка программы Higgsfield при старте сессии

## Higgsfield в новой сессии

Программа ставится сама. Войти нужно вручную: попросите Claude «войди в Higgsfield» — он даст ссылку для входа, а после входа нужно прислать ему адрес страницы с ошибкой (`http://localhost:8765/callback?code=...`).

Обновить скиллы до свежих версий: `npx skills add <источник> -g -y -a claude-code`, затем заново скопировать нужные папки из `~/.claude/skills` сюда.
