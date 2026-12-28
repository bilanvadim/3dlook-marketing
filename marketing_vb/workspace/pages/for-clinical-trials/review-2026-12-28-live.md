---
product: fitxpress
type: live-review
vertical: clinical_trials
url: https://3dlook.ai/fitxpress/for-clinical-trials/
compared_with: design-review-2026-12-18-kristina.md · nika-v3b-2026-11-03 + round-2 fixes · product-info/compliance.md · accuracy-formulations.md · proof-points.md · keyword map 2026-12-23
live_capture: published-live-2026-12-28.md
date: 2026-12-28
---

# Перевірка живої сторінки /fitxpress/for-clinical-trials/ (2026-12-28)

WP page 45889 (батько `fitxpress` 36425), шаблон теми `page-obesity.php`: тексти й картинки зашиті в тему,
правлять розробники. Опублікована 2026-12-28 14:01 UTC. Розробники повідомили в Telegram 16:34 (Микола Себістіан).
Перевірено о 14:38 UTC анонімним curl: `<head>`, JSON-LD, редиректи, page-sitemap, HubSpot-форма, GTM, картинки,
рендер 390 px, вхідні посилання з хаб-статті.

## Що вже добре

- 200, `index, follow`, canonical на себе, у page-sitemap. `/for-clinical-trials/` = 404 (старої адреси не було).
- Title «Remote Anthropometric Measurement in Trials | FitXpress» = ключ карти 2026-12-23
  («remote anthropometric measurement for clinical trials»). H1 = Ніки v3b.
- Форма `11acb23a` (FX | LP | Demo) у футері `#form`. У HubSpot у `fx_vertical` тепер є `clinical_trials` і
  `occupational_health` (на 12-18 їх не було). GTM v240: `/fitxpress/for-clinical-trials/` → `clinical_trials`.
- Правки 12-18, які Крістіна внесла: блок «The Scan Record» з нашим текстом, 5 відповідей FAQ = v3b
  (не плейсхолдер Mobile Tailor), «Last updated: December 2026».
- JSON-LD: WebPage+FAQPage, Service, BreadcrumbList Home → FitXpress → Clinical trials, VideoObject (YouTube-iframe
  на сторінці є).
- 390 px: горизонтального скролу немає, тексту дрібніше 12 px немає.

## Що не так (надіслано Вадиму в self-DM 2026-12-28, ts 1798469621.756249 + .773649; розробникам ще не пересилалось)

### Обов'язково

1. **Блок «The Scan Record», картка «Timestamp and scan identifier»:** видалити «No personal identifiers are
   processed on the 3DLOOK side.» Списане формулювання (compliance.md, 2026-09-18). Просили прибрати 11-05 і 12-18.
2. **Картка «Encryption»** (блок «Validation and Data Handling»). Зараз: «We use TLS encryption to maintain the
   highest security and data protection standards. We regularly verify encryption algorithms to keep your data
   safe.» Має бути: «Data is encrypted in transit with TLS and at rest in Amazon S3 with S3-managed keys (SSE-S3).
   Encryption is on by default and cannot be disabled.»
3. **Картинка з трьома телефонами** `assets/img/obesity/outputs/outputs.webp` (блок «Outputs and capabilities»)
   не змінилась з 12-18: 167 → 150 → 143 lb при жирі 42.5 → 35.5 → 27%, тобто lean mass росте 96 → 104 lb.
   Ще «December, 22th», коми після місяця, «Fat:35.5%». Пропозиція: третій телефон лишити (143 lb, 27%,
   як на інших екранах сайту), перші два — «December 22: 167 lb, Fat 35%», «April 19: 150 lb, Fat 29.5%»
   (lean 108 → 106 → 104 lb, жир 58 → 39 lb). Перемальовує Крістіна.

### Бажано

4. Перший екран: «45 sec / from scan to results» → «Under 45 sec / from photos to results» (proof-points,
   Vadim 2026-09-23).
5. Перший екран: «$1,000 / per month, with guided implementation support» → «From $1,000 / …».
6. Дрібниці:
   - «1.5 to 2.0 cm» → «1.5-2.0 cm»;
   - «repeatability is the deciding property» → «repeatability matters most»;
   - підпис під логотипами закінчити на «since 2016» (правка 11-05).

Не підіймали (вирішено раніше): бейдж HIPAA Compliant у футері (наскрізний, прийнято 10-19), різні одиниці
(lb/in на картинках, cm у тексті), «Verified» над BMI 23 на картинці пілоту.

## Посилання

- Хаб-стаття `clinical-trial-anthropometric-measurement-software-obesity-trials`: «FitXpress» → `https://3dlook.ai/`,
  треба на цю сторінку (landing-map, Relink debt від 2026-12-28).
- У меню шапки сторінки немає. Тег «Clinical trials» на новій головній за доком 18g5q0gQ… досі веде на хаб-статтю
  (Вадим 12-28: цей пункт Миколі не передавати).
- Хлібні крихти ведуть на `/fitxpress/`, а він поки 301 → `/`. Виправиться в релізі нової головної.
