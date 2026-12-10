---
product: fitxpress
type: live-review
vertical: glp-1-programs
url: https://3dlook.ai/glp-1-programs/
compared_with: nika-v5-2026-10-22.html + page-us-units-2026-11-30.html (units/mock values) · us-units-2026-11-30.md · Figma round-2 review 12-01
live_capture: published-live-2026-12-10.md
date: 2026-12-10
---

# Перевірка живої сторінки /glp-1-programs/ (2026-12-10)

WP page 45733, шаблон `page-glp-1.php`, опублікована 2026-12-09.
Перевірено: текст `<main>` проти v5 (US units), `<head>`, JSON-LD (FAQ збігається з видимим текстом 6/6),
редиректи, page-sitemap, llms.txt, GTM-PW77M7K, HubSpot-форма, 11 посилань тіла (усі 200), 43 картинки
(усі 200, переглянуто), рендер 1440×900 і 390×844, ціни проти живого /pricing/ (збігаються), 7 GLP-1 статей
хабу на посилання на сторінку.

## Треба виправити

1. **URL не той, що затверджений.** Живе на `/glp-1-programs/`. Затверджено `/fitxpress/for-glp-1-programs/`
   (Вадим 10-07; правило архітектури 10-22: use cases на `/{product}/for-{audience}/`). /digital-fitness/ уже
   переїхав назад на `/fitxpress/for-connected-and-digital-fitness/`. Стара адреса зараз віддає 404.
2. **GTM: ліди без `fx_vertical`.** Lookup `fx_vertical` (без default) має `/fitxpress/for-glp-1-programs/ → glp1`,
   а `/glp-1-programs/` немає. У Playwright приховане поле форми `fx_vertical` порожнє. Перенос на затверджений
   URL закриває це без правок GTM; інакше додати рядок і Publish.
3. **Hero-мок (і og:image) зі старими цифрами.** 167 lb / fat 42.5% (Dec 22) → 150 lb / 35.5% → 143 lb / 27% (Aug 9),
   плюс Bust/Hips. Математика: жир 71.0 → 38.6 lb, lean 96.0 → 104.4 lb, тобто +8.4 lb lean на GLP-1. Це суперечить
   власному «~25% of weight lost was lean mass» (та сама пастка, що в рев'ю 10-21). Погоджено: Sep 2 214.7 lb /
   44.1″ / 39.6% → Sep 30 208.6 lb / 42.8″ / 38.6% + підпис «Entered weight is down 6.1 lb… 4.5 lb fat, 1.6 lb lean»
   і «Illustrative values». Пункти 1–4 з us-units-2026-11-30.md не зроблені. Той самий мок у `glp-og.webp`
   (і в caption ImageObject у JSON-LD: «December, April, and August»).
4. **How it works, крок 3 (ноутбук `works-3.webp`) старий.** 09/18/20, 143 lb, 5 ft 5 in, BMI 22, lean 99 lb + fat 68.3 lb
   (= 167 lb, не 143), fat 26%, «Photos are completely deleted 29.03.2026», «Passed measurement successfuly»,
   **«Lean mass +0.9 lb», «Trajectory: Stable improvement», «Next visible change in 2 weeks»** (прогнозу продукт не робить).
   Фото `members-3.webp` (лікар з ноутбуком) уже оновлене правильно: 09/30/26, 208.6 lb, BMI 33.7, 128.1 lb, 38.6%,
   42.8 in. Тобто є правильний екран, ним треба замінити крок 3.
5. **Блок Encryption не канонічний і вужчий за правду.** Зараз: «We use TLS encryption to maintain the highest
   security and data protection standards. We regularly verify encryption algorithms to keep your data safe.»
   Загубилось «at rest», з'явились «highest standards» і «regularly verify algorithms». Має бути (v5 / trust FAQ):
   «Data is encrypted in transit and at rest.»

## Варто виправити

6. **Beyond the scale (`beyond.webp`)**: на екрані Aug 9 167 lb → Dec 20 150 lb, Bust, Waist, без body-fat і без
   дельт. Дати й ваги не збігаються з hero (там 167 lb = Dec 22) і з погодженими 214.7 → 208.6. Погоджено:
   Sep 2 vs Sep 30, waist −1.3 in, body fat −1.0 pp.
7. **JSON-LD VideoObject**: `uploadDate` 2026-12-08, а відео 452QOv0O2Hw на YouTube від Apr 19, 2024. Опис відео
   фітнесовий («revolutionize fitness apps… retention»). Кнопка «How it works» у hero відкриває саме це відео,
   а не скролить до блоку How it works.
8. **Hero-стрічка «45 sec from scan to results»**: випало «Under» (канон «under 45 seconds» обробки).
9. **Privacy, дрібніше** (по суті не хибне): Photos без «under a customer-specific policy»; HIPAA без «executed»
   і «where 3DLOOK acts as a business associate»; GDPR скорочено до «customers are typically controllers».
10. **Внутрішні посилання**: 7 GLP-1 статей хабу (glp-1-market, top-7 tools, visual-progress-tracking,
    ai-body-scanners-vs-dexa, ai-body-data-health-hub, glp-1-compliance-challenge, bariatric) посилаються на сторінку
    лише через хедер-меню, у тексті 0. Робити після рішення по URL. `llms.txt` (ручний, 10-22) сторінки не має.
11. **Мобільний**: таблиця порівняння скролиться вбік (902 px у 390), описи карток «For Patients and Care Teams»
    видно лише по ховеру (на телефоні не видно). Те саме було на fitness 11-13.
12. **Meta description 168 символів** (обріжеться ~155).

## Дрібниці

- Крок 1, телефон: 5 ft 5 in; BMI 33.7 при 208.6 lb відповідає 5 ft 6 in.
- «< 1cm» без пробілу.
- Status & timestamps: «Aug 18», а мок-дати Sep 2 / Sep 30.

## Що в порядку

200, canonical на себе, `index, follow`, 301 з no-slash / http / www; у page-sitemap; пункт «GLP-1 programs» у хедері
(Use Cases); H1 і title як затверджено; текст тіла ≈ v5 (problem, outputs, how it works, comparison, validation,
pilot, FAQ), FAQ-схема = видимий текст; ціни = /pricing/ (500 / 1,000 API requests, $1,000 / $1,500, no integration
fee); форма спільна `fx_lp_demo` (11acb23a…), рендериться, 2 consent-чекбокси; record-stats (38.6%, 128.1 / 80.5 lb,
BMI 33.7 Obese, BMR 1,642) і works-2 (208.6 lb, BMI 33.7) правильні; на 390 px немає горизонтального переповнення сторінки.

Сайтове, не цієї сторінки: у футері всіх сторінок клас `foo![](C:/Users/Work/Desktop/gradient-footer.webp)ter__group--search`
(вставлений markdown з локальним шляхом; візуально нічого не ламає).

## Перенос на /fitxpress/for-glp-1-programs/ (рекомендація)

Як з fitness: slug `for-glp-1-programs` під `/fitxpress/` → 301 `/glp-1-programs/` → нова → пункт меню → перевірити,
що JSON-LD/canonical/og беруть новий URL (у JSON-LD адреса ~30 разів; якщо вшита в шаблон, поміняти) →
WP Rocket purge → sitemap → Request indexing. GTM-рядок уже є.
