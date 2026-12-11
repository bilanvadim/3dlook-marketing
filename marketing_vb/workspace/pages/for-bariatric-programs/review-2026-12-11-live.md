---
product: fitxpress
type: live-review
vertical: bariatric
url: https://3dlook.ai/fitxpress/for-bariatric-programs/
compared_with: page-us-units-2026-11-30.html (v2 + US units) · us-units-2026-11-30.md · keywords-ahrefs-2026-10-16.md · landing-keywords §7 (GEO prompts) · page-builder G-T gate
live_capture: published-live-2026-12-11.md
date: 2026-12-11
---

# Перевірка живої сторінки /fitxpress/for-bariatric-programs/ (2026-12-11), SEO + GEO

WP page 45766 (батько `fitxpress` 36425), шаблон `page-bariatric.php`, опублікована 2026-12-11 ~09:53 UTC.
Перевірено: `<head>`, JSON-LD, редиректи, page-sitemap, robots.txt, llms.txt, доступ AI-ботів, GSC URL Inspection,
GTM `fx_vertical`, HubSpot-форма, 8 посилань тіла (усі 200), 16 картинок, рендер 1440 і 390, вхідні посилання з
8 сторінок, текст проти v2 (US units).

## Що вже добре

- **Адреса затверджена** (`/fitxpress/for-bariatric-programs/`), 200, canonical на себе, `index, follow`; 301 з
  no-slash / http / www в один крок; у page-sitemap з lastmod 12-11.
- **Google вже проіндексував** (URL Inspection 12-11: crawl 10:43 UTC, «Submitted and indexed», Google canonical =
  наш, mobile). Rich results: Breadcrumbs і Videos, обидва PASS.
- **AI-боти бачать повний текст:** GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, bingbot отримують
  200 і серверний HTML з H1; robots.txt їх не блокує.
- **H1** = коротший варіант Вадима «FitXpress for bariatric patient tracking between follow-up visits» (ключ на місці).
- **JSON-LD:** WebPage+FAQPage, Service з `audience`, `areaServed`, `offers` (ціни = /pricing/), BreadcrumbList
  (Home → FitXpress → Bariatric programs), DefinedTerm-граф. FAQ-схема 4/4 = видимий текст. `uploadDate` відео
  правильний (2024-04-19).
- **GTM/форма:** спільна форма `fx_lp_demo`, у Playwright `fx_vertical = bariatric`.
- **GEO-структура:** лід відповідає «що і для кого» першим реченням, 3 цитовані цифри з першоджерелами
  (MBSAQIP, NICE NG246, Nutrients 2024, Obesity Reviews), 2 H2-питання, FAQ з H3-питаннями, межі продукту прямим
  текстом («not a medical device», валідація 38-210 kg не покриває body composition після операції).
- Ціни, точність (метрика лишилась метрикою, як ти казав), FAQ 1:1 з v2.

## Треба виправити

1. **Дубль у цифрі проблеми: «2 attempts attempts at minimum».** Одиниця стоїть і в числі, і в описі. Опис має
   починатися з «at minimum, to reach each patient…».
2. **Блок «Follow-up comparison / Pre-surgery baseline and month 3» показує GLP-1 картинку** (`glp-1/beyond/beyond.webp`):
   Aug 9 167 lb → Dec 20 150 lb, Bust. Має бути порівняння October 7 262.4 lb / 51.8″ / 46.8% → January 20 223.5 lb /
   46.5″ / 42.9% (−38.9 lb, −5.3 in, −3.9 pp). Ці цифри вже є на `works-2.webp`, тож екран готовий.
3. **Check BMI (`check-bmi.webp`): 143 lb, BMI 24.3 / 23.4 «Within threshold, Proceed to consultation».** На
   баріатричній сторінці пацієнт з BMI 24 до хірурга не йде. Погоджено: Patient 1041 BMI 41.2 vs 43.1 (above threshold),
   1038 44.8 vs 45.1 і 1044 52.3 vs 52.0 (within).
4. **Encryption** той самий неканонічний текст, що на GLP-1: «We use TLS encryption to maintain the highest security…
   regularly verify encryption algorithms». Має бути «Data is encrypted in transit and at rest.» Блок, схоже, спільний
   для шаблонів, тож одна правка закриє обидві сторінки.
5. **Title 85 символів** («FitXpress for Bariatric Programs | Patient Tracking Between Follow-Up Visits | 3DLOOK»), Google
   обріже. Затверджений: «Bariatric Patient Tracking Between Visits | FitXpress» (52, ключ на початку). **Meta description
   168** (ліміт ~155).

## Варто виправити (SEO / GEO)

6. **Вхідних посилань немає, крім меню.** 0 посилань у тексті з: хаб-статті bariatric pre-qualification (TODO з 10-16:
   посилання з анкором «bariatric patient tracking»), AI Body Data health hub (у секції «Bariatric pre-qualification» є
   «See …» на статтю, лендинг не згаданий), GLP-1 лендинга, BMI verification.
7. **Вихідних посилань на сусідів немає.** У v2 у блоці демо було «Other FitXpress uses: remote patient monitoring for
   weight loss · BMI verification» і посилання на хаб. На живій сторінці лишилось тільки посилання на хаб у блоці For
   Patients. Kit: посилання вгору, два сусіди, хаб.
8. **`llms.txt` не має цієї сторінки** (і GLP-1, і fitness лендингів). Файл ручний, «Last updated: 2026-10-22».
9. **GEO-промпти з keyword map покриті частково.** Prior-auth є у FAQ. «Which tools can support remote body data
   collection before bariatric surgery consultations?» (AEO 6%) відповідає лише секція Check BMI, окремого FAQ немає.
   FAQ 4 з 4-6, тож можна додати 5-те питання саме цим формулюванням, з відповіддю першим реченням (+ FAQPage).
10. **MBSAQIP і NICE не розгорнуті** (у v2 були розгорнуті). Для AI-відповідей повна назва організації краща за
    абревіатуру.
11. **Відео:** VideoObject і кнопка «How it works» = загальний ролик «FitXpress… for Health & Fitness» з описом
    «revolutionize fitness apps… retention». Google показує сторінку з Video rich result цього ролика. Або профільне
    відео, або прибрати VideoObject з цієї сторінки.
12. **Картинки зі старим моком:** `members-3.webp` (телефон: «December, 22th», 167 lb, Bust/Hips, 42.5%);
    `members-4.webp` (ноутбук: «Trajectory: Stable improvement», «Next visible change in ~2 weeks», прогнозу продукт
    не робить); `works-1.webp` 5 ft 5 in (решта 5 ft 6 in).
13. **Hero «45 sec from scan to results»:** загубилось «Under».
14. **Privacy, дрібніше:** HIPAA без «executed» і «business associate», GDPR скорочено (те саме, що на GLP-1).

## Дрібниці

- На hero-картинці і в og:image підпис «Weight» на другому телефоні обрізаний до «ight».
- Breadcrumb «FitXpress» у схемі веде на `/fitxpress/`, який робить 301 на головну.
- Мобільний: таблиця порівняння скролиться вбік (916 px у 390), описи карток For Patients видно лише по ховеру.
- «< 1cm» без пробілу.
