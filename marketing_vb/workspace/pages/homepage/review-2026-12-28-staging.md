---
product: company
type: staging-review
page: homepage
url: https://3dlook.ai/ (перевірено на стейджі розробників; адресу й доступ дав Вадим, тут не зберігаємо)
compared_with: файл Крістіни 3dlook-home.html від 2026-12-23 (Slack F0D0JPQR8PJ) · v8 FINAL 2026-12-18 (приватний репо 18447f4) · dev Doc 18g5q0gQmc8KFrKQeAKaTH_grx82Z5gNX8Na3134sysE · landing-map.md
date: 2026-12-28
---

# Перевірка нової головної на стейджі (2026-12-28)

WP page 44327, шаблон теми `page-home-2026`. Перевірено curl (head, JSON-LD, усі посилання на стейджі й на проді,
форма HubSpot за її JSON) і Playwright: 1440×900, 1366×768, 1280×720, 390×844 (телефон), випадні меню десктопа,
мобільне меню, вкладки продуктів, кнопки `#demo`, форма. Текст порівняно з файлом Крістіни від 23.12 по видимому
тексту й по коду.

Висновок: технічно зроблено добре, але текст узято зі старішої версії, не з файлу Крістіни, і кілька посилань у шапці
не ті. Пункт 11 надіслано Вадиму в Slack self-DM (ts 1798476380.210289); пункти 1-10 поки тільки тут і в чаті.

## Що вже добре

- Title «3DLOOK | 3D body scanning from two smartphone photos», description і OG = Doc §1. Canonical на стейджі
  дорівнює адресі стейджа; на проді має стати `https://3dlook.ai/`.
- Одна H1, увесь текст і заголовки в HTML (не з JavaScript). 3D-модель вантажиться, помилок у консолі немає,
  битих запитів немає. Вага: ~3.4 MB десктоп, ~3.2 MB телефон (3D ~1.2 MB).
- 390 px: горизонтального скролу немає. Мобільне меню (акордеон) відкривається, усі розділи розгортаються.
- Вкладки FitXpress / Mobile Tailor / Wrist / Finger / Other і кнопки «Book a Demo» прокручують куди треба.
- Форма = форма Асель `4e9cb4bc-0c1a-4bae-82ff-814c25da3cf9`: згода тим самим текстом, що на сторінці, поле
  продукту обов'язкове, 5 варіантів, підказка «What do you want to measure?».
- «From the Content Hub» сам бере 3 останні статті (на стейджі жовтневі, бо там стара база).
- Картинки «How it works»: обличчя розмиті, на ноутбуці немає імені (правки Кейт Б. 12-18).
- Футер = Doc §3. Усі 9 тегів з Doc §2 ведуть куди треба.
- Мікророзмітка (схема Асель): усі `url` відкриваються на проді.
- `/fitxpress/` на стейджі вже за Doc §4: сторінка 36425, title/description/canonical з Doc, `/fitxpress` → `/fitxpress/`,
  дочірні сторінки 200, у sitemap.

## Обов'язково

### 1. Текст: повернути як у файлі Крістіни

1. Перший екран, рядок під описом: «2 smartphone photos · API & SDK · No integration fee» →
   «2 photos · API & SDK · White-label and customizable».
2. Перший екран, синя кнопка: «Book a Demo» → «Book a demo».
3. Рядок логотипів під «Trusted by teams in digital health, apparel and consumer electronics»: немає останнього
   елемента, текстової плашки «Wrist sizing for a leading consumer electronics brand’s wearables, sold worldwide»
   (у Крістіни `<span class="logo logo--text">`).
4. Блок Wrist, без «AI» (Вітні 12-18): заголовок «AI Wrist Measurement» → «Wrist Measurement», кнопка
   «Explore AI Wrist» → «Explore Wrist», вкладка «AI Wrist» → «Wrist». Якір `#ai-wrist` можна лишити.
5. Блок Wrist, картка на руці: «Wrist 6.0 in» → «Wrist 152.0 mm» (API віддає міліметри).
6. Блок Finger: біля заголовка «Finger Measurement» немає бейджа «Beta» (`<span class="badge">Beta</span>`).
7. Блок «Other measurements?» → заголовок «Need to measure something else?», текст «We’ve spent a decade teaching
   phones to measure the human body. Tell us what you need measured, and we’ll tell you straight if we can do it.»
   Кнопка «Contact the team» без змін.

### 2. FAQ: «AI Wrist Measurement» → «Wrist Measurement» у трьох відповідях

Відповіді додали розробники (у файлі Крістіни тільки питання). Правка в «What does 3DLOOK do?», «Which 3DLOOK product
fits my business?», «Do all 3DLOOK products use the same scan?». Те саме в JSON-LD (FAQPage): розмітка має збігатися
з видимим текстом. Назва сервісу в розмітці («3DLOOK AI Wrist Measurement») на розсуд Асель: на /wrist-measurement/
«AI» досі є (D-065 у wrist-репо, 10-22).

### 3. «Let's talk» у шапці

Зараз `https://3dlook.ai/contact-us/` (стара форма, клік не бачить GTM `#demo`). На головній має бути `#demo`, як у
Крістіни й у Doc. Шапка нова на всіх сторінках: на інших можна лишити `/contact-us/`. Мобільне меню так само.

### 4. FitXpress у меню

Products → «FitXpress» і Industries → Health and fitness → «FitXpress» ведуть на `/#fitxpress`. Має бути
`https://3dlook.ai/fitxpress/` (так у Крістіни). «Compare all products» лишити на `/#fitxpress`.

### 5. Плашка CES

На стейджі «Book a meeting» → `/meet-3dlook-at-ces-2027/#book`, на проді це 404. На проді зараз `/meet-us/#book` (200).
Налаштування бази стейджа не переносити; після релізу натиснути й перевірити.

## Бажано

6. Футер: «Legal» → `/legal/` (на проді 301 на `/terms-and-policies/`), «Our Public Privacy Dashboard» →
   `/privacy-policy/`. На живому сайті й у Крістіни обидва → `/terms-and-policies/`.
7. Форма (Асель): крім reCAPTCHA є обов'язкове поле «(Antispam check) 7 - 2 = ?» (зі старої форми 508a4ebe).
   Кнопка показується «Book A Demo» через CSS, у HubSpot «Book a demo».

## Додані пункти

8. Меню Industries → Health and fitness: додати «Employee wellness programs» → `/fitxpress/for-wellness-programs/` і
   «Clinical trials» → `/fitxpress/for-clinical-trials/` (між «Life insurance underwriting» і «Fitness apps»).
9. Тег «Clinical trials» у блоці FitXpress: зі статті Content Hub → `/fitxpress/for-clinical-trials/`.
10. Попап YourFit (ID 31757, «Discover the full benefits of YourFit», форма `ba4b8cb7-a5bb-4c0b-96ee-08cc89850a42`,
    відкривається тільки кнопкою) є на всіх сторінках стейджа (/, /pricing/, /fitxpress/, /mobile-tailor/,
    /technology/), на живому сайті ніде. Це налаштування стейджа: не переносити на прод, краще вимкнути там.
### 11. Теги юз-кейсів на екрані FitXpress

На екрані FitXpress 7 тегів, немає трьох живих лендингів (GLP-1, Bariatric, Employee wellness). Перелік такий самий
у файлі Крістіни: його склали до запуску цих сторінок. Пропозиція: 10 тегів, у такому порядку
(блок `#fitxpress`, список `<ul class="h26-chips">`, нові теги як наявні `<li><a>`):

| # | Тег | Посилання | Статус |
|---|---|---|---|
| 1 | Wearables and health devices | без посилання (сторінки немає) | без змін |
| 2 | Telehealth and digital health | /structured-body-data-for-telehealth-digital-health-programs/ | без змін |
| 3 | GLP-1 programs | /fitxpress/for-glp-1-programs/ | новий |
| 4 | Bariatric programs | /fitxpress/for-bariatric-programs/ | новий |
| 5 | Online pharmacies | /for-bmi-verification/ | без змін |
| 6 | Life insurance | /for-insurance-underwriting/ | без змін |
| 7 | Employee wellness programs | /fitxpress/for-wellness-programs/ | новий |
| 8 | Fitness apps | /fitxpress/for-connected-and-digital-fitness/ | без змін |
| 9 | Clinical trials | /fitxpress/for-clinical-trials/ | змінено (пункт 9) |
| 10 | Occupational health | /content-hub/occupational-health-screening-software/ | без змін, лендинга ще немає |

- **Розробники:** додати на стейджі; перевірити, що нові теги відкривають сторінки без редіректу і на 1440,
  1366×768, 390 px не налазять на 3D-модель і кнопку «Explore FitXpress».
- **Крістіна:** перевіряє вигляд (ще 1-2 рядки тегів; запасний варіант «Employee wellness»), вносить у свій файл.
- **Асель:** `audience.audienceType` сервісу FitXpress у JSON-LD → «Wearables and health devices, telehealth and
  digital health, GLP-1 programs, bariatric programs, online pharmacies, life insurance, employee wellness programs,
  fitness apps, clinical trials and occupational health». У `docs/schema-entities` її репо цього рядка немає.
- Пункт замінює таблицю тегів у Doc §2 (Doc не правили).

## Посилання

51 унікальне посилання (шапка десктоп і мобільна, кнопки, теги, футер). Усі 200 на стейджі й на проді, крім:
`/fitxpress/` (на проді 301 на `/`, зникне з релізом), `/legal/` (301, пункт 6), CES-сторінка (404 на проді, пункт 5).
Instagram і LinkedIn не відповідають автоматичній перевірці (захист від ботів). «Wrist Measurement» і «Wrist sizing»
у меню Industries ведуть на одну сторінку, так і в Крістіни.

## Не баг / до відома

- 1366×768 і 1280×720: «Book a Demo» на ~20 px нижче першого екрана через плашку CES (72 px); без неї влазить.
- Телефон: на першому екрані немає CTA, рішення Крістіни, прийняте 12-23.
- «Verified» біля BMI на картинці телефона є і у v8, не піднімали.
- GTM немає на жодній сторінці стейджа: трекінг перевіряти тільки на проді.

## Після релізу

- Canonical головної `https://3dlook.ai/`; GTM-PW77M7K на головній; Асель перевіряє клік по `#demo` і `home_demo`,
  тестова заявка; кеш; кнопка CES веде на /meet-us/.
