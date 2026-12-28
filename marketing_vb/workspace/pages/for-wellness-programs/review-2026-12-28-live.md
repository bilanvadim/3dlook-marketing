---
product: fitxpress
type: live-review
vertical: wellness
url: https://3dlook.ai/fitxpress/for-wellness-programs/
compared_with: nika-v4-2026-11-03 + round-2 fixes · product-info/compliance.md · accuracy-formulations.md · proof-points.md · landing-map rule 7 · keyword map 2026-12-23
live_capture: published-live-2026-12-28.md
date: 2026-12-28
---

# Перевірка живої сторінки /fitxpress/for-wellness-programs/ (2026-12-28)

WP page 45893 (батько `fitxpress` 36425), шаблон теми `page-remote-screening.php`: тексти й картинки зашиті в тему,
правлять розробники. Опублікована 2026-12-28 14:10 UTC. `/for-wellness-programs/` → 301 сюди (Redirection).
Перевірено о 14:38 UTC анонімним curl: `<head>`, JSON-LD, редиректи, page-sitemap, HubSpot-форма, GTM, картинки,
рендер 390 px, вхідні посилання з 7 статей хабу.

## Що вже добре

- 200, `index, follow`, canonical на себе, у page-sitemap.
- Title «At-Home Biometric Screening: Body Measurements | FitXpress» = пропозиція 10-28 і ключ карти 2026-12-23
  («at home biometric screening»). Межа «лише параметри тіла, без аналізів» є одразу під першим екраном
  («Clinical and lab tests stay with onsite screening») і в тексті про проблему.
- Форма `11acb23a` у футері `#form`; HubSpot `fx_vertical` має `wellness`; GTM v240:
  `/fitxpress/for-wellness-programs/` → `wellness`.
- Ціни = /pricing/ (Starter від $1,000 за 500 запитів, Pro від $1,500 за 1,000), «No integration fee».
- Точність у каноні: «96-97%», «1.5-2.0 cm», «< 1 cm», популяція валідації, «not peer-reviewed».
- JSON-LD: WebPage+FAQPage (5/5 = видимий текст), Service, BreadcrumbList Home → FitXpress → Wellness programs.
- 390 px: горизонтального скролу немає, тексту дрібніше 12 px немає.

## Що не так (надіслано Вадиму в self-DM 2026-12-28, ts 1798469621.756249 + .773649; розробникам ще не пересилалось)

### Обов'язково

1. **Картка «Encryption»** (блок «Accuracy and data governance»). Зараз: «We use TLS encryption to maintain the
   highest security and data protection standards. We regularly verify encryption algorithms to keep your data
   safe.» Має бути: «Data is encrypted in transit with TLS and at rest in Amazon S3 with S3-managed keys (SSE-S3).
   Encryption is on by default and cannot be disabled.»
2. **Блок «Screening scope», картка «BMI from height and weight»:** «Weight-source verification is available
   through Smart Scales.» → «Smart Scales can flag an entered weight that does not match the scan.» Правка 11-05
   не внесена. Сусідня картка «Weight check with Smart Scales» написана правильно.

### Бажано

3. Перший екран: «45 sec / from scan to results» → «Under 45 sec / from photos to results».

Не підіймали: «Participants who cannot use the current standing capture flow…» (11-05 просили підтвердити з
продуктом; суть правдива), бейдж HIPAA Compliant у футері (наскрізний, прийнято 10-19).

## Посилання (landing-map, Relink debt від 2026-12-28)

- `what-is-a-biometric-screening` і `mobile-body-scanning-software-wellness-apps`: по 2 посилання на фітнес-лендинг
  (анкор «body measurements for employee wellness programs» + `#form`) → на цю сторінку.
- Хаб `wellness-rewards-verification-employers-insurers-using-ai-3d-body-scanning`: «3D body-scanning solutions» →
  головна, «Request a demo» → /contact-us/; немає down link на лендинг.
- У меню шапки сторінки немає.
- Хлібні крихти ведуть на `/fitxpress/`, а він поки 301 → `/`. Виправиться в релізі нової головної.
