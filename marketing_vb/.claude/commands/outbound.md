---
description: Запускает новую outbound-кампанию или продолжает существующую с указанного шага
argument-hint: "[stage] [campaign-slug]"
model: sonnet
---

Управляет outbound-флоу. Аргументы приходят целиком в `$ARGUMENTS`: **`$ARGUMENTS`**

## Разбор аргументов — читай это первым

`$ARGUMENTS` — строка вида `<stage> [campaign-slug]`. Разбирай её сам:

- **stage** — первое слово, и оно обязано быть одним из списка Stages ниже.
- **campaign-slug** — второе слово, если есть. Слаг всегда начинается с даты
  (`YYYY-MM-DD-...`), так что отличить его от stage невозможно спутать.
- Если первое слово не из списка Stages, а похоже на слаг — **СТОП**, спроси Вадима,
  какую стадию он имел в виду. Не угадывай.
- **`learnings` и `learnings-apply` — не про одну кампанию.** Второе слово у них — дата
  данных (`data-2026-11-01`) или proposals (`2026-11-01`), а не слаг: папку кампании не ищи,
  `outbound_pack.py next` не запускай. Раздел «Выводы по всем кампаниям» ниже.

**Почему разбор явный, а не позиционный.** Раньше stage и slug брались позиционными
подстановками (первый и второй аргумент). 2026-09-02 при программном вызове
`responses 2026-08-07-us-digital-fitness` первая подстановка получила слаг кампании, а
вторая не подставилась вовсе — команда запустила бы стадию с именем
`2026-08-07-us-digital-fitness`, которой не существует, потеряв при этом слаг.

Набранный вручную `/outbound responses <slug>` работает нормально, и остальные команды
репозитория (`post-one-profile`, `post-from-article`) на позиционных живут годами. Сдвиг
проявился именно на программном вызове. Разбор `$ARGUMENTS` целиком одинаково надёжен на
обоих путях, поэтому здесь он такой — но это НЕ повод править те команды, которые
работают.

## Сначала — где кампания стоит

```bash
python3 /home/vadim_prod/3dlook-marketing/marketing_vb/scripts/outbound_pack.py next --campaign <slug>
python3 /home/vadim_prod/3dlook-marketing/marketing_vb/scripts/outbound_pack.py next --find "лена еракуліс"
```

Одна команда вместо десятка `ls` и `cat`: стадия, что блокирует, сколько людей на каждом
шаге, не уехал ли скоуп гипотезы, и точные следующие команды. `--find` понимает, как Вадим
называет кампанию: «Лена» это профиль `olena`, «еракуліс» это `erakulis` в слаге.
`STATUS.md` кампании читай только если `next` не ответил на вопрос.

## Stages — кто что делает

Ты координатор: ставишь стадию, гонишь скрипты, запускаешь агента там, где нужно
суждение. Текстов не пишешь и людей не оцениваешь. **Файлы сообщений, `_batch-*.md`,
`_profiles-*.md`, people-CSV и дампы не читаешь и scratch-скрипты сканирования не пишешь** (с
2026-12-17): работаешь по выводу `check-messages` и `qc-prompt`. Нашёл повторяющийся паттерн,
который гейт пропускает, предложи Вадиму новую проверку в гейте, а не сканируй руками.

| Stage | Скрипты ДО агента | Агент | Скрипты ПОСЛЕ |
|---|---|---|---|
| `hypothesis` | — | `hypothesis-generator` (opus) | — |
| `research` | `hypothesis-gate --stamp`, `search-health.py` | `company-researcher` | `web-verify.py`, `validate-companies`, затем люди: `outbound_pack.py sales-nav-query` (Sales Navigator) **или** `apollo-pull.py search` → `enrich` (Apollo). **`flow: signal`** (список лайкнувших пост): ни `company-researcher`, ни Sales Nav, ни Apollo; только `outbound_pack.py companies-from-list` |
| `extract` | `extract-people --dry-run`, прочитай unmatched, потом без `--dry-run` | **нет** | — |
| `validate` | `outbound-registry.py check`, `outbound_pack.py compact`, `outbound_pack.py prefilter`, `outbound_pack.py card --for validate` | `icp-validator` | (агент сам: `apply-decisions`, `skipped`) |
| `facts` (перед `messages`) | `outbound_pack.py facts --campaign <slug>` | один `company-researcher` (sonnet), **facts mode**, только если `facts-todo.md` не пуст | — |
| расширение списка | — | **нет** | `outbound_pack.py promote --names "…"` |
| `messages` | `outbound_pack.py card --for messages`, `outbound_pack.py profiles` | `message-sequencer`, **по одному на пачку, параллельно** | `outbound_pack.py check-messages` по всей кампании, один opus QC |
| `import` | — | **нет** | `outbound_pack.py build-import`, `outbound-registry.py record` |
| `responses` | `closely-pull.py pull` (если файл старше 24 ч), `check-responses` | `response-classifier` | `check-classified` |
| `analyze` | — | `campaign-analyzer` (opus) | — |
| `learnings` | `outbound-learnings.py build` (если `data-*.md` из аргумента нет) | `campaign-analyzer` (opus), **pooled mode** | `outbound-learnings.py check --proposals <файл>` |
| `learnings-apply` | — | **нет** | `outbound-learnings.py check`, коммит |

`extract` и `import` — это код. Агентов `people-extractor` и `closelyhq-importer` запускай
только разбираться, почему команда упала.

### Шаг 3: откуда люди — Sales Navigator или Apollo

Оба источника пишут в `sales-nav-raw/`, и `extract-people` читает их вместе. Можно один,
можно оба: человек, который есть в обоих, остаётся строкой Sales Navigator (в ней Bio и
Skills), дубль по LinkedIn URL отбрасывается.

- **Sales Navigator** (как раньше): `outbound_pack.py sales-nav-query`, Вадим выгружает CSV
  в `sales-nav-raw/`. Список, который Вадим принёс сам, — всегда этот путь.
- **Apollo** (с 2026-10-01, использование для LinkedIn-аутрича согласовано Вадимом с Apollo):

  ```bash
  python3 /home/vadim_prod/3dlook-marketing/marketing_vb/scripts/apollo-pull.py search --campaign <slug>
  python3 /home/vadim_prod/3dlook-marketing/marketing_vb/scripts/apollo-pull.py enrich --campaign <slug> --max-credits N
  ```

  `search` бесплатный: ищет по домену каждой компании из шортлиста и по блоку ```titles
  гипотезы, пишет `apollo-candidates.csv` и печатает, сколько кредитов уйдёт (1 на
  человека). `enrich` тратит кредиты, не выходит за `--max-credits` и пишет
  `sales-nav-raw/apollo-<дата>.csv` в колонках Sales Navigator. Журнал — `apollo-log.md`.
  Если кредитов больше 100 — назови Вадиму число до `enrich`. `--all-functions` снимает
  фильтр по должностям (как выгрузка по компании) — только по просьбе Вадима: выгрузка по
  компании стоила двух кампаний (см. hypothesis-generator).

**Список-сигнал (`flow: signal` во frontmatter гипотезы, с 2026-12-17):** люди, уже проявившие
интерес (лайкнули популярные LinkedIn-посты по теме; выгрузка closely с колонкой `source_post`). Шаги
`research`, web-verify, `validate-companies`, Sales Navigator и Apollo пропускаются:
`outbound_pack.py companies-from-list --campaign <slug>` строит `companies.csv` из сырой выгрузки
(люди с рынка профиля), дальше `extract-people` → реестр → `compact` → `prefilter` → один проход
валидатора → `facts` (только компании с ≥3 людьми к отправке) → `messages` → гейт → один QC →
`build-import`. Гипотеза ≤10 КБ с таблицей `## Signal posts`; в карточке у человека строка `signal:`.
Хук: тема и автор поста, никогда «you liked»; сотрудник компании автора поста без хука на пост.

**Ловушка Apollo:** фильтр по домену ловит и бывших сотрудников. Скрипт отсекает их дважды
(по названию текущей компании до обогащения и по домену после), отсеянные — в
`apollo-log.md`. Ключ — `APOLLO_API_KEY` в `~/.hermes/.env`, scoped (поиск + bulk_match),
не master.

### Авто-QC — opus `quality-controller`, после трёх стадий

Решение Вадима 2026-09-28: для outbound QC остаётся на opus. После `hypothesis`,
`validate` и `messages`, **до** пинга Вадиму:

```bash
python3 /home/vadim_prod/3dlook-marketing/marketing_vb/scripts/outbound_pack.py qc-prompt \
    --campaign <slug> --stage hypothesis|validate|messages
```

Команда печатает промпт для `quality-controller`: что оценивать и что агенту было дано
(карточка и compact-список, а не гипотеза и сырой экспорт). Передай его дословно. Для
`messages` — **один opus QC на кампанию**, после `check-messages` по всем пачкам. Фикс-раунд идёт
только в те пачки, чьи файлы назвали гейт или QC, и только с их находками; потом снова гейт.
Второй QC — только если первый поставил ниже 12. Повторы темы и формулировок внутри одной
компании допустимы (Вадим 2026-11-20); важны только одинаковые Message 2 у разных компаний.
Правка гипотезы по QC — **новый** `hypothesis-generator` с файлом QC и списком правок, не
SendMessage прежнему.

После QC допиши в отчёт `coordinator_review` (`agreement` + `top_issue`, CLAUDE.md §14), а
в пинг Вадиму — одну строку: `QC: 17/20 ✅ good. Top: …`. **QC ниже 12 → дальше не идёшь**,
Вадиму уходит red flag с предложением перегенерировать.

### `messages`: пачки

`outbound_pack.py profiles` сам делит список на пачки (большая группа — своя пачка,
мелкие вместе, до 35 человек) и печатает план. На каждую пачку — один
`message-sequencer` в фоне, все одним сообщением. Промпт агенту — четыре строки:

```
Step 5 (messages). Campaign: {slug}. Batch: {batch}.
Read workspace/outbound/campaigns/{slug}/card-messages.md and
workspace/outbound/campaigns/{slug}/messages/_profiles-{batch}.md. Nothing else.
Write messages/_batch-{batch}.md, run split-messages until exit 0, then stop.
```

**P4, тексты слотами (тест, Вадим 2026-12-17: «тест на 2-му списку»).** `messages: slots` во frontmatter гипотезы: sequencer пишет шесть слотов на человека (M1 `opener` / `product` / `question`, M2 `value` / `link` с `{page}` / `ask` с `{calendar}`, если у профиля есть календарь), а `split-messages` сам собирает сообщения: приветствие по «greet as», boundary line пакета, US compliance line, ссылки и подпись. Слот проверяется отдельно (один «?» только в `question`, без URL и ярлыков, первые шесть слов слота не повторяются внутри компании). Формат печатает карточка (`## Output format`). Пока только на тестовой кампании; итог сравнить с 2026-12-17-us-glp1-post-likers (QC 9 → 11/20, ~935K токенов на QC и тексты).

Правила кампании в промпт не переписывай: они в карточке (пакеты `rules:` + дельта гипотезы). Когда
все пачки вернулись, сам прогони `check-messages` по всей кампании и верь ему, а не
отчётам агентов: 2026-09-28 пачка Welltech отчиталась о 34 людях из 35.

**Факты по аккаунтам — исследованием, общий кэш (с 2026-12-17, Вадим «так, роби все»).** Перед
step 5: `outbound_pack.py facts --campaign <slug>` пишет `facts-todo.md` (компании с людьми к
отправке без свежего файла в `workspace/outbound/account-facts/<company_slug>.md`, свежесть 90
дней, плюс люди для проверки роли). Список не пуст → **один** `company-researcher` (sonnet) в facts
mode пишет кэш-файлы (датированный факт с URL, `Use:` и `Never:` в каждом bullet, проверка роли
людей: ушёл → `still there: no`). Затем `card --for messages` берёт bullets из кэша; `hypothesis-generator`
`### Account facts` больше не пишет (легаси-кампании с секцией сохраняют её). Гейт для гипотез с
`created` от 2026-11-05 строгий: M1 без названия компании (короткое имя вроде «Guardian»
засчитывается), одно слово-хук шаблона дважды в одной компании, одно и то же предложение у двух
людей компании (кроме обязательных фраз и формулировок продукта и обработки данных), строка
звонка не последняя или без предложения звонка рядом со ссылкой. `plus` как связка — провал везде.

### `validate`: prefilter и догоняющий раунд (с 2026-12-17)

После `compact`: `outbound_pack.py prefilter --campaign <slug>` пишет ясные FAIL в
`decisions-prefilter.md`, полный список — `people-compact-all.csv`, в `people-compact.csv` остаются
люди для суждения валидатора; `apply-decisions` сливает оба файла (строка валидатора побеждает),
`skipped` показывает и префильтрованных. Новые люди после Apollo или расширения:
`compact --only-undecided`, **свежий** валидатор читает `## Rulings` из `decisions.md` и ДОПИСЫВАЕТ
решения только для них. Полного перепрогона нет.

### Компания уже отработана, а Вадим снял запрет

`outbound-registry.py check --waive-companies "Fernwood Fitness,Fitstop"`: снимает только
запрет на уровне компании, и только когда Вадим назвал эти компании для этой кампании
(запиши его решение датированным блоком в `hypothesis.md`). Люди, которым уже писали, и
клиенты остаются исключёнными. Первый раз — `2026-10-11-au-sport-fitness`.

С 2026-10-21 тот же флаг снимает и покрытие компании **другим** профилем (`company covered by …`).
Нужно, когда реестр путает две компании по слагу: «Circle Health Group» (UK, katerina) хранится
как `circle-health` и блокировала берлинскую circle.health для olena (`2026-10-19-eu-everlab-similar`).
Решение всё равно только Вадима.

### Кампания вне рынка профиля и своя ссылка на бронирование (с 2026-12-07)

Два ключа во frontmatter гипотезы, только по решению Вадима для конкретной кампании:

- `geo: any` выключает правило «один профиль = один рынок» для этой кампании:
  `validate-companies`, `extract-people`, `sales-nav-query`, Apollo `targets` и флаги
  `geo:` у людей перестают отсылать компании и людей к другим профилям. Первый раз —
  `2026-12-07-uk-ces-2027-invite`: Катерина (CEO) зовёт на стенд CES 2027 экспонентов из
  всех стран («Усім пише Катя», Вадим). `-uk-` в слаге там только метка профиля.
- `calendar_link: https://…` заменяет календарь профиля в карточке сообщений и в гейте
  Message 2 (там же: слоты на стенде на `https://3dlook.ai/meet-us/`, без UTM).

### Расширение списка после чекпоинта

Вадим называет людей или пулы → `promote`, без агента. Если расширение меняет персону
или кеп, сначала допиши датированный блок `Vadim's decisions YYYY-MM-DD` в
`hypothesis.md` (и `cap_per_group` во frontmatter), потом `hypothesis-gate --stamp`,
потом `promote`. Прошлую версию списка `promote` сохраняет сам.

## Одна стадия — одна сессия

Состояние между стадиями лежит на диске: `STATUS.md`, файлы кампании и вывод `next`.
Контекст сессии его не несёт и не должен.

- **Headless** (`mvb-run.py outbound`): одна job — одна стадия, до чекпоинта Вадима.
- **Интерактивно** (с 2026-12-17): одна стадия = одна свежая сессия: `/clear`, затем
  `/outbound <stage> <slug>`. Команда идёт на sonnet (`model: sonnet`), а свободный текст в
  сессии — на её дорогой модели, поэтому стадии всегда входят через команду.
- Сводки для чекпоинтов Вадима собирай из файлов (`next`, summary валидатора), не пересчитывай.

Замер 2026-09-28: координатор одной длинной сессии на самой большой модели — 18M токенов
и 57% счёта за кампанию. Он 105 раз перечитал контекст с медианой 171K, потому что в нём
лежали все предыдущие стадии.

## Что не тащить в контекст

- Скрипты `outbound_pack.py` печатают до ~2 КБ и пишут полный отчёт в файл. Читай
  файл, только если строки в выводе не хватило.
- Не `cat` и не `Read` целиком: `hypothesis.md`, `people-*.csv`, сырой экспорт,
  `messages/*.md`, `_batch-*.md`, `_profiles-*.md`. Нужна цифра → её считает скрипт.
- Отчёт агента — это его слова. Проверяемое проверяй командой.

## Алгоритм

1. Разобрать `$ARGUMENTS` в `stage` + `campaign-slug` по правилам выше.
1a. `outbound_pack.py next --campaign <slug>`: стадия и блокеры. Запрошенная стадия не
   та, что следующая по `next` → скажи об этом Вадиму до запуска.
2. Если `campaign-slug` не указан и `stage = hypothesis` — создать новую кампанию: slug = `{YYYY-MM-DD}-new`, попросить Вадима задать direction (или создать без направления).
3. Если `campaign-slug` указан — найти `workspace/outbound/campaigns/{campaign-slug}/`. Нет папки → СТОП, перечислить существующие.
4. Прогнать гейт этой стадии из таблицы ниже. Красный гейт = стадия не запускается.
5. Прогнать скрипты стадии и запустить агента, если он в таблице Stages есть.
4. После завершения — Telegram-нотификация со статусом и предложением следующего шага.

## Механические гейты (код, не суждение агента)

Каждый гейт — exit code. Красный гейт означает «шаг не закончен», а не «предупреждение».

| Stage | Гейт перед выходом из шага |
|---|---|
| `hypothesis` | — (апрув Вадима) |
| `research` | `outbound-pipeline.py hypothesis-gate --campaign X --stamp` (в начале), затем `search-health.py`, `web-verify.py verify`, `outbound-pipeline.py validate-companies --campaign X --write-routed` |
| `extract` | `outbound-pipeline.py extract-people --campaign X --dry-run`, потом без `--dry-run` |
| `validate` | `outbound-registry.py check`, `outbound_pack.py prefilter` (детерминированные FAIL до агента) до агента; `outbound_pack.py apply-decisions` после (каждому человеку ровно одно решение, prefilter FAIL подмешиваются) |
| `facts` | `outbound_pack.py facts --campaign X` пуст (нет компаний к исследованию); `--with-review` на чекпоинте валидации, когда WEAK держится на «программа не видна» |
| `messages` | `outbound_pack.py check-messages --campaign X` (полнота, лимиты, подпись, запреты, детектор, повторы; с кампаний от 2026-12-17 hard: имя в приветствии без титула и инициала, один «?» в M1, `PHRASE_GATES`: авторство страницы от первого лица, «data stays with…», presumed knowledge, ярлык в начале абзаца) |
| `import` | `outbound_pack.py build-import --campaign X` (внутри: `check-messages`, `check-import` по каждому файлу, `cap_per_group`) |
| `responses` | `closely-pull.py pull --campaign X` (**пропусти, если `responses-raw.csv` моложе 24 ч**: его тянет ночной cron, а каждый pull выбивает Вадима из app.closelyhq.com), затем `outbound-pipeline.py check-responses --campaign X` |
| `analyze` | — (нужны `responses-classified.csv` + `metrics-final.json`) |

Скрипты лежат в `/home/vadim_prod/3dlook-marketing/marketing_vb/scripts/`, резолвят пути
от `__file__` и работают из любого cwd — вызывай абсолютным путём, без `cd &&`.

**`research` не запускать, если `search-health.py` вернул exit 1.** 2026-09-02 поиск
ослеп в 03:50 и оставался слепым до 05:08 (все апстрим-движки SearXNG в suspend по
rate-limit и CAPTCHA), и прогон догенерировал 26 непроверяемых компаний.

**Шаги 8-9 не запускались ни разу** — 6 из 11 кампаний ждали ручного экспорта
`responses-raw.csv` при 1276 отправленных сообщениях. С 2026-09-02 файл тянется кодом:
`scripts/closely-pull.py pull --campaign X` (приватный API их веб-приложения, путь B в
`workspace/outbound/CLOSELY-CONNECTIVITY.md`; нужны `CLOSELY_TOKEN` /
`CLOSELY_REFRESH_TOKEN` в `~/.hermes/.env`). Первый запуск на кампании — всегда
`probe`, потом `pull --max-conversations 5 --dry-run`, и только потом полный прогон.
Раз в неделю (пн 09:05 Киева) `outbound-pipeline.py remind --notify` присылает Вадиму
список блокеров.

**С 2026-09-21 шаг 8 идёт сам, без Вадима.** `scripts/outbound-responses-daily.py night`
(та же cron-строка 23:30 UTC, сразу после `closely-pull.py pull-all`) коммитит и пушит
файлы ответов и ставит `/outbound responses <slug>` на каждую кампанию с
неклассифицированными ответами. `morning` (06:00 UTC) коммитит результат, если
`check-classified` зелёный, и присылает Вадиму в Telegram отчёт: новые ответы по кампаниям
и аккаунтам, с категорией классификатора. Если ты запущен так, делай только шаг
`responses`: классифицируй весь `responses-raw.csv`, после записи прогони
`check-classified`. **Не коммить и не пуш сам** — это делает скрипт, и только после гейта.

**Полная статистика по кампаниям — с 2026-10-23.** Та же ночная строка запускает
`closely-pull.py pull-all --stats`: в той же сессии Closely снимается воронка каждой
Closely-кампании с 2026-07-01 (lifetime и последние 7 дней) в `~/.hermes/outbound-stats/`,
вне репо. `outbound-responses-daily.py weekly --notify` (пн 06:10 UTC) шлёт её Вадиму:
по аккаунтам, по кампаниям, с позитивными ответами из классификатора. Без `--notify`
печатает тот же отчёт по последнему снимку и Closely не трогает, поэтому на вопрос
«дай стату» отвечай им, а не новым pull. Кампании без ответов идут под своим Closely-именем
(«без папки»): мапинг по пересечению контактов видит только ответивших.
Та же статистика по строке на кампанию — в Google Sheet «3DLOOK Outbound Stats»
(`outbound-responses-daily.py sheet`, каждый день 06:05 UTC через oo; id в
`~/.hermes/.outbound-stats-sheet.json`), с ответами на инвайт / M1 / M2 по шагам Closely и
историей по ночам. Для шага 9 бери цифры оттуда или из снимка, а не из `metrics-final.json`
(он от 2026-09-02 и только по пяти папкам).

**`response-classifier` в такой job — только на переднем плане, без `run_in_background`.**
Job 165 (2026-10-01) запустил его в фоне и закрыл ход фразой «I'll wait for it to finish»:
headless-сессия на этом кончилась, классификатор ничего не записал, conductor отметил job
`done`. Ночной скрипт тот же набор ответов повторно не ставит (иначе жёг бы квоту), так что
ответ Daisy Ford висел некласифицированным в каждом утреннем отчёте. Job закончен, когда
`responses-classified.csv` записан и `check-classified` вернул 0. В финальном ответе — его
вывод, а не обещание дождаться.

**Если `people-validated.csv` без `first_name` / `linkedin_url`** — не переписывай его
руками: `outbound-pipeline.py fix-validated --campaign X` вернёт identity из
`people-raw.csv`. Именно эта потеря колонок положила `2026-07-16-au-telehealth` на 7 недель.

**`import` не отдавать Вадиму, если `check-import` вернул exit 1.**
`2026-07-16-au-telehealth` — 253 строки с пустыми `first_name` / `last_name` /
`linkedin_url`, семь недель в статусе «imported» с нулём отправленных.

## Переадресованные люди едут в следующий импорт сами (с 2026-10-30)

Лид назвал коллегу → строка во вкладке «Переадресації» таблицы черновиков; Гліб вписывает только
LinkedIn (Вадим: «він може тільки знайти лінкедин. інші кроки давай на тобі»). Утренний
`outbound-responses-daily.py` ставит человека в очередь `~/.hermes/outbound-referrals.json`, а
`build-import` любой кампании того же профиля дописывает его в `closelyhq-import.csv` с двумя
сообщениями из той вкладки (`followup_draft`, `followup_draft_2` классификатора). Ничего не
делаешь руками: вывод `build-import` пишет «referrals: N added, M skipped», `import-log.md`
перечисляет их, а `outbound-registry.py record` после импорта записывает их в реестр как всех.
Пропускаются: уже в реестре любого профиля, нет имени, осталась пометка `[CHECK: …]` или
`{…}`, длина, тире, подпись. Причина видна Глібу в таблице на следующее утро.

## Выводы по всем кампаниям: `learnings` и `learnings-apply` (с 2026-10-30)

Вадим, 2026-10-30: «а ти робиш якісь висновки і покращуєш систему на основі даних по
кампаніям?» — нет: шаг 9 прошёл один раз (5 кампаний, 2026-09-02), 18 из 29 папок с ответами
никто не разбирал, и агентам негде было прочитать выводы. Теперь:

- **`workspace/outbound/learnings.md`** — правила из сводного разбора, с ID и уровнем
  доказательности. `hypothesis-generator` читает его целиком; `card --for validate` несёт его
  `## People`, `card --for messages` — `## Messages`. `hypothesis-gate` не пускает гипотезу,
  созданную после 2026-10-30, без `learnings:` во frontmatter и секции `## Learnings applied`.
- **`learnings data-YYYY-MM-DD`** ставит cron 1-го числа (`outbound-learnings.py monthly
  --notify`, 07:15 UTC). Цифры уже посчитаны в `workspace/outbound/learnings/data-*.md`.
  Запусти `campaign-analyzer` в pooled mode **на переднем плане** (как классификатор), прогони
  `check --proposals`. Финальный ответ — TL;DR агента и строка «Застосувати: `Аутбаунд
  learnings-apply YYYY-MM-DD`». `learnings.md` не трогаешь, не коммитишь.
- **`learnings-apply YYYY-MM-DD [крім ID…]`** — Вадим написал это в Telegram, это и есть апрув.
  Перенеси из `learnings/YYYY-MM-DD-proposals.md` раздел «Зміни в learnings.md» в
  `learnings.md` (кроме названных ID), подними `version:` и `data:` во frontmatter, добавь
  строку в Change log («approved: Vadim, дата»), в proposals поставь `status: applied`.
  Гейт `outbound-learnings.py check` зелёный → `git add` этих двух файлов и data-файла,
  коммит `outbound: learnings <version>`, push. Пропозиции P1, P2… (скрипты, промпты, решения)
  сам не применяешь: перечисли их в ответе как «нужна интерактивная сессия».

## Чекпоинты Вадима (НЕ запускаешь автоматически)

- После `hypothesis` → Вадим читает гипотезу
- После `validate` → **критично, ждать апрува** (это первый чекпоинт менеджера)
- После `messages` → ждать апрува (просмотр сэмпла перед импортом)
- После `analyze` → **второй чекпоинт менеджера**, выводы для следующей кампании

## Если шаги не сделаны

Если запросили `validate`, а `people-raw.csv` нет → STOP и список пропущенных шагов.
