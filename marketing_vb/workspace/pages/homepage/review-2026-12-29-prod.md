---
product: company
type: prod-review
page: homepage
url: https://3dlook.ai/ · https://3dlook.ai/fitxpress/
compared_with: файл Крістіни 3dlook-home.html від 2026-12-23 · dev Doc 18g5q0gQmc8KFrKQeAKaTH_grx82Z5gNX8Na3134sysE · review-2026-12-28-staging.md
date: 2026-12-29
---

# Перевірка нової головної на проді (2026-12-29)

Реліз: головна змінена 09:31 UTC (WP page 45909, шаблон `page-home-2026`), `/fitxpress/` 09:39 UTC (WP page 36425,
шаблон `page-home-2025`). Стара головна 41572 знята (404 за `?page_id=`). Перевірено о 09:43–11:00 UTC.

Чим перевіряли: curl (head, JSON-LD, усі посилання, sitemap, robots, GTM-контейнер, JSON форми HubSpot), headless
Chrome через Playwright на 1440×900, 1366×768, 390×844 (меню, вкладки, кнопки, форма, FAQ, повний скрол), режими
без WebGL і без JavaScript, обхід усіх 209 URL із sitemap, Lighthouse локально, URL Inspection у Search Console.

Не перевірено: Safari та iPhone наживо, плавність 3D на справжній відеокарті, PageSpeed Insights (денна квота API
без ключа вичерпана). Тестова заявка з сервера (10:08 UTC, на ОК Вадима) не пройшла: HubSpot відповів 401
`RECAPTCHA_VALIDATION_ERROR`, контакт не створено. Обходити reCAPTCHA не стали: заявку має надіслати людина зі
звичайного браузера.

## Працює

- `/` і `/fitxpress/` відкриваються без редіректу; `/fitxpress` → `/fitxpress/`; http і www → https без www.
- Title, description, OG-тексти, canonical обох сторінок = Doc §1 і §4. `index, follow`. По одній H1.
- Обидві сторінки в `page-sitemap.xml` зі свіжим lastmod.
- Текст головної = файл Крістіни слово в слово. Усі правки зі стейджа внесені: FAQ і FAQ-розмітка без «AI Wrist»,
  у меню Industries є Employee wellness programs і Clinical trials, 10 коротких тегів FitXpress.
- 43 унікальні посилання головної: усі 200 (соцмережі відповідають редіректом на логін, це захист від ботів).
  CES-плашка → `/meet-us/#book`. Футер: Legal і Privacy Dashboard → `/terms-and-policies/`.
- JSON-LD валідний: WebPage, Organization, 4 Service, FAQPage (5 питань, текст = видимому), DefinedTerm.
- Нова шапка на 208 із 209 сторінок (виняток: вебінар `/content-hub/harnessing-ai-and-3d-tech-to-accelerate-mtm/`
  зі своєю шапкою, так і було). Футер «FitXpress» → `/fitxpress/` на всіх 209.
- GTM-PW77M7K, версія 240: форма `4e9cb4bc…` → `home_demo`, клік по `#demo` ловиться. У браузері подія GA4
  `demo_click` пішла з «Let's talk» і з «Book a demo» на головній та з `#bd-modal` на `/fitxpress/`.
- Форма: `4e9cb4bc-0c1a-4bae-82ff-814c25da3cf9`, стандартний embed v2, 5 полів + обов'язковий вибір продукту
  (5 варіантів) + згода. Антиспам-поле «7 - 2» прибрали. Порожня відправка показує помилки біля кожного поля.
- 1440, 1366, 390 px: горизонтального скролу немає, помилок JavaScript немає, битих картинок немає (87 картинок,
  усі з alt). Меню десктопа і мобільний акордеон відкриваються, вкладки продуктів скролять куди треба, FAQ
  розгортається.
- Без WebGL (або Save-Data, 2G) сторінка показує статичну фігуру; без JavaScript увесь текст на місці.
- `/fitxpress/`: контент старої головної з проду, блок Security у виправленій редакції (BAA, TLS, SSE-S3, FAQ-лінк).
  Попап «Let's talk» відкривається з формою.
- Швидкість, телефон на повільному 4G з процесором ×4 (свій замір): перший вміст 2,0 с, LCP 2,5 с (заголовок),
  CLS 0,03. 3D вантажиться після завантаження сторінки і на LCP не впливає. Вага десктопа ~3,2 MB, з них моделі
  1 MB. Lighthouse: SEO 100, accessibility 96; performance десктоп 69, телефон 40 (на сервері 3D малює процесор,
  цифра для телефона занижена).

## Доробити

### Асель

1. **Тестова заявка** з форми на головній: контакт у HubSpot, `measurement_interest`, власник, #inbound-leads,
   подія `hs_form_submit` з `form_name = home_demo` у GA4.
2. **Search Console → Request indexing** для `/` і `/fitxpress/`. Google бачив головну о 06:58 UTC (до релізу),
   `/fitxpress/` у нього досі «Page with redirect» (сканування 28.12 18:23 UTC).
3. **Перелінковка: 23 посилання на 17 сторінках** досі ведуть на головну з анкором FitXpress, мають вести на
   `/fitxpress/`. Список нижче.
4. **llms.txt**, рядок 13: «3DLOOK / FitXpress homepage» → головна тепер про компанію; додати окремий рядок для
   `/fitxpress/`.
5. **reCAPTCHA у формі головної.** Коли перевірка reCAPTCHA не проходить, HubSpot відхиляє заявку («Failed to
   validate Captcha. Please try again.»), але форма цього не показує: поля лишаються заповненими, повідомлення
   немає. Людина думає, що заявка пішла. З сервера так сталося з тестовою заявкою; для звичайних відвідувачів це
   рідкість (VPN, корпоративна мережа), але лід тоді губиться мовчки. Форми `/contact-us/` і лендингів працюють без
   reCAPTCHA. Вирішити: вимкнути її і тут, або лишити й перевірити зі звичайного браузера. Червоний напис на
   бейджі «for testing purposes only» на сервері Google віддає і для домену hubspot.com, тож сам напис, схоже,
   реакція на серверну IP.

### Розробники

6. `/about-us/`: три посилання «FitXpress» / «Explore FitXpress» ведуть на головну → `/fitxpress/` (шаблон теми).
7. `/sitemap/` показує головну як «Home 2026» (назва WP-сторінки) → перейменувати сторінку на «Home».
8. Екран Finger без 3D порожній: у рамці немає картинки (у Wrist є `wrist-static.webp`). Додати статичну картинку.
9. «Ask about Finger» не підставляє «Finger» у полі форми (поле лишається порожнім).
10. Іконки соцмереж у футері без `aria-label` (5 посилань без назви, єдине зауваження Lighthouse з доступності).
    Вадим 12-29: розробникам не передаємо.
11. Кнопка відправки показується «Book A Demo» (CSS `text-transform: capitalize`), у HubSpot «Book a demo».

### Крістіна

12. **OG-картинка головної** = стара «FitXpress. Reshaping health & fitness tech» (`uploads/2024/12/fitxpress.jpg`).
    Прев'ю посилання 3dlook.ai в LinkedIn і Slack показує FitXpress. Потрібна картинка компанії 1200×630.
13. **Плашка cookie закриває головну кнопку.** При першому візиті банер (лівий нижній кут) повністю накриває
    «Book a demo» і рядок «2 photos · API & SDK…» на 1440×900 і 1366×768, доки людина не відповість.
14. Телефон: нижній ряд вкладок перекривають іконка cookie зліва («FitXpress») і чат справа («Other»).
15. Телефон: у рядку «2 photos · API & SDK · White-label…» крапка-роздільник висить у кінці першого рядка.
16. Плашка CES на телефоні займає 176 px і липне при скролі (до закриття хрестиком). Тимчасово, до кінця CES.

## Відкладене (рішення Вадима, не блокує)

- Контент `/fitxpress/` лишився як був: 58% / 40% з вигаданими джерелами, 89% / 76%, «over 95% consistency in
  repeatability» (у нас не публікується), H1 без слова FitXpress.
- Переїзд юз-кейсів під `/fitxpress/`: Вадим 12-29 вирішив робити зараз, див. розділ нижче.
- 1366×768 і 1280×720: «Book a demo» на ~20 px нижче першого екрана через плашку CES; на телефоні CTA немає на
  першому екрані (рішення Крістіни, прийняте 12-23).

## Переїзд юз-кейсів під /fitxpress/ (Вадим 12-29: «щоб сторінки юз-кейсів мали правильні адреси з FitXpress»)

Задача розробникам, пункт 1 у повідомленні в Slack (self-DM, ts 1798538996.845309):

| Сторінка | WP | Зараз | Має бути | Звідки адреса |
|---|---|---|---|---|
| Life insurance | 45319 | `/for-insurance-underwriting/` | `/fitxpress/for-insurance-underwriting/` | рішення 10-21 |
| Telehealth | 44817 | `/structured-body-data-for-telehealth-digital-health-programs/` | `/fitxpress/for-telehealth/` | landing-map, ТЗ трекінгу |
| BMI verification | 42254 | `/for-bmi-verification/` | `/fitxpress/bmi-verification/` | рішення 10-22 (сторінка функції, без `for-`) |

Нові адреси зараз вільні (404). Прецедент: `/glp-1-programs/` → 301 → `/fitxpress/for-glp-1-programs/`.

Старі адреси прописані: меню Industries (208 сторінок), теги головної, `/about-us/` (2 картки), шаблони insurance,
fitness і GLP-1. У статтях Content Hub: 1 стаття на insurance, 13 на BMI, 13 на telehealth (після 301 працюють,
перелінковка за Асель).

Що зробити нам і Асель разом із переїздом:
- GTM, таблиця `fx_vertical`: є рядок `/fitxpress/for-bmi-verification/`, а за ТЗ і новою адресою має бути
  `/fitxpress/bmi-verification/`. Без виправлення ліди з BMI-сторінки втратять вертикаль. Telehealth і insurance
  уже прописані правильно.
- `llms.txt`: три старі адреси (рядки 29, 31, 32).
- `brand-assets/content-strategy/landing-map.md`: оновити «Link now» після переїзду.
- Breadcrumb у розмітці: на `/fitxpress/for-glp-1-programs/` і `/fitxpress/for-connected-and-digital-fitness/` немає
  рівня FitXpress (Home → сторінка), на bariatric, wellness, clinical trials є. Включено в перевірку для розробників.

## Сторінки з посиланням «FitXpress» → головна (пункт 3 і 6)

| Сторінка | Анкори |
|---|---|
| /about-us/ | FitXpress ×2, Explore FitXpress |
| /content-hub/ai-body-scanners-vs-dexa-scans/ | FitXpress |
| /content-hub/ai-in-fitness-industry/ | FitXpress |
| /content-hub/bariatric-pre-qualification-mobile-3d-body-scanning/ | FitXpress |
| /content-hub/clinical-trial-anthropometric-measurement-software-obesity-trials/ | FitXpress |
| /content-hub/connected-fitness-industry/ | FitXpress |
| /content-hub/fitxpress-admin-panel-launch/ | Explore FitXpress → |
| /content-hub/fitxpress-data-privacy-security-regulatory-faq/ | FitXpress, FitXpress product overview |
| /content-hub/manual-vs-digital-intake-occupational-health-screening/ | FitXpress ×2 |
| /content-hub/mobile-body-scanning-insurance-underwriting/ | FitXpress by 3DLOOK, FitXpress |
| /content-hub/mobile-body-scanning-patient-engagement/ | FitXpress |
| /content-hub/occupational-health-screening-software/ | FitXpress by 3DLOOK |
| /content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/ | FitXpress |
| /content-hub/top-7-remote-body-composition-tools-glp-1-clinics/ | FitXpress |
| /content-hub/top-fitness-industry-trends/ | Learn more about FitXpress |
| /content-hub/top-fitness-tech-companies/ | FitXpress, Learn more about FitXpress |
| /content-hub/top-trends-and-features-in-fitness-apps/ | FitXpress |

Ще 79 посилань на головну в статтях мають анкори «YourFit», «3DLOOK», логотип або загальні слова про компанію:
їх чіпати не треба.

## Повторна перевірка після правок розробників (29.12, 11:34–11:55 UTC)

Чим: curl (свіжа і кешована версія кожної сторінки), headless Chrome 1440×900 і 390×844, режим без WebGL, повний
обхід 209 сторінок із sitemap (усі 200).

| # | Задача | Стан |
|---|---|---|
| 1 | Юз-кейси під `/fitxpress/` | Зроблено. Insurance, telehealth і BMI відкриваються за новими адресами (батьківська 36425). Старі адреси, зі слешем і без, дають 301 одним кроком. Canonical, og:url, `page-sitemap.xml` і `/sitemap/` показують нові адреси. Breadcrumb Home → FitXpress → сторінка на всіх 8 лендингах (GLP-1 і fitness виправлено). Меню Industries на 208 сторінках, теги головної, 2 картки `/about-us/`, шаблони insurance, fitness і GLP-1 ведуть на нові адреси. |
| 2 | `/about-us/`: FitXpress → `/fitxpress/` | Зроблено, усі 3 посилання. |
| 3 | `/sitemap/`: «Home» | Зроблено. |
| 4 | Finger без 3D | Зроблено: `finger-static.webp` (720×1210), видно на десктопі й телефоні. |
| 5 | «Ask about Finger» підставляє Finger | Зроблено: працює, коли форма ще не завантажена, коли вже завантажена, і на телефоні. Кнопка «Book a demo» у hero лишає поле порожнім. |
| 6 | Кнопка «Book a demo» | Зроблено (`text-transform: none`). |

Кеш почищено: кешована і свіжа версії збігаються. Текст головної і `/fitxpress/` не змінився, розмітка валідна.

### Що з'явилось після правок

1. **GTM, Асель, терміново.** На `/fitxpress/bmi-verification/` приховане поле форми `fx_vertical` порожнє (на
   insurance = `insurance`, на telehealth = `telehealth`). У таблиці GTM (v240) є `/fitxpress/for-bmi-verification/`,
   а рядка `/fitxpress/bmi-verification/` → `bmi_verification` немає. Та сама таблиця дає `fx_vertical` події
   `generate_lead` у GA4. Доки рядка немає, ліди з BMI-сторінки йдуть без вертикалі.
2. **Меню Industries: зник пункт «Wrist sizing»** у колонці «Jewelry, watches and wearables» (на всіх сторінках).
   Лишились назва групи і заголовок «Wrist Measurement», список під ним порожній. У файлі Крістіни пункт є.
   Обидва посилання вели на `/wrist-measurement/`, тож нічого не зламано; повернути або лишити, рішення Вадима.
3. **reCAPTCHA у формі головної:** бейдж сховали стилями і додали рядок «This site is protected by reCAPTCHA…».
   Сама перевірка увімкнена, тож тестова заявка зі звичайного браузера лишається за Асель.
4. `llms.txt`: три старі адреси (рядки 29, 31, 32) і рядок 13 про головну. Асель.
5. Статті Content Hub зі старими адресами (працюють через 301): 1 на insurance, 13 на BMI, 13 на telehealth, разом
   21 стаття; ще 16 статей з анкором «FitXpress» → головна. Список у `landing-map.md`, розділ Relink debt. Асель.
6. Search Console: запросити індексацію ще й трьох нових адрес.
7. OG-картинка головної вже нова (`uploads/2026/12/3dlook-home-preview.jpg`, 1200×630, «3D body scanning from 2
   smartphone photos»): пункт 12 зі списку Крістіни закрито.

Список для Асель відправлено їй у Slack DM 29.12 (ts 1798545484.786199), списки перелінковки в треді.

## Відповідь Асель і перевірка (29.12)

Асель відповіла в треді двома повідомленнями (12:31 і 12:37 UTC). Нижче її пункти і що показала перевірка.

| Пункт Асель | Перевірка | Стан |
|---|---|---|
| GTM: рядок `/fitxpress/bmi-verification/` → `bmi_verification`, опубліковано v241, старі рядки не чіпала | Живий контейнер = v241. Від v240 відрізняється рівно одним рядком таблиці і номером версії, решта збігається посимвольно. У браузері приховане поле `fx_vertical` на BMI-сторінці = `bmi_verification` (і за старою адресою через 301). Insurance = `insurance`, telehealth = `telehealth`. | Підтверджено |
| Тестова заявка з головної доходить | HubSpot, контакт від 12:15:06 UTC: Lead, Lead Source = Request from main page, `measurement_interest` = FitXpress, власниця Olena Kudriavtseva з 12:18:25 (3 хв 19 с). Повідомлення в каналі лідів о 12:18:26. | Підтверджено |
| Заявка через VPN пройшла | Другий контакт від 12:33:55 UTC, `measurement_interest` = Other, власниця Олена з 12:37:14, повідомлення в каналі о 12:37:15. | Підтверджено |
| Search Console: Request indexing ×5 | Сам запит через API не видно. Стан адрес збігається з її описом: `/` і три лендинги «Submitted and indexed», `/fitxpress/` «Duplicate, Google chose different canonical than user» (Google обрав `/`). | Збігається |

### Відповіді на її питання

1. **`hs_form_submit` у GA4.** Так, вона розуміє правильно. `hs_form_submit` це подія в dataLayer (її кладе тег, що слухає
   HubSpot). На неї спрацьовує тег GA4 з подією `generate_lead` і параметрами `form_id`, `form_name`, `fx_vertical`.
   Окремої події `hs_form_submit` у GA4 бути не повинно.
2. **Чи є `/fitxpress/` і BMI в sitemap.** Є обидві: `page-sitemap.xml` містить `/fitxpress/` (lastmod 09:39 UTC) і
   `/fitxpress/bmi-verification/` (10:42 UTC), індекс оновлено об 11:04. Через API Google уже показує
   `page-sitemap.xml` серед джерел для `/fitxpress/`, а BMI має стан «Submitted and indexed», тобто взята саме з sitemap.
   Напис «No referring sitemaps detected» в інтерфейсі відстає.
3. **Повідомлення при помилці відправки.** Технічно це невелика правка для розробників. Коли HubSpot відхиляє заявку,
   він надсилає сторінці повідомлення з `accepted: false` і готовим текстом («Failed to validate Captcha. Please try
   again.»). У `main.js` теми вже є слухач повідомлень HubSpot (для рядка про reCAPTCHA), туди можна додати показ
   тексту під кнопкою. Спрацює для всіх форм сайту. Рішення і текст (з якою поштою) за Вадимом.

### Уточнення і нове

- **Чому `/fitxpress/` «дубль».** Не через старий редирект. Google успішно відкрив `/fitxpress/` об 11:08 UTC, коли в
  його індексі головна ще була старою, тобто з тим самим текстом. Нову головну він переобійшов о 12:19 UTC. Після
  наступного обходу `/fitxpress/` сторінки мають розійтись. Перевірити 2027-01-02…05.
- **Два тестові контакти лишились у HubSpot** (Lead, власниця Олена, компанії «3DLOKK» і «3DLOOK»). Видалити, щоб не
  рахувались у заявках з головної.
- **Шаблон повідомлення в каналі лідів:** рядки «Country/ Region», «Website», «Type of Business» порожні, бо цих
  полів у новій формі немає. Company у формі є, але в повідомленні її немає.
- **Розподіл лідів: не проблема.** Вадим 29.12: усі ліди йдуть на Олену, далі вона розподіляє сама. Обидві тестові
  заявки пішли їй, як і має бути. Питання про це з відповіді Асель прибрано.
- `llms.txt` без змін станом на перевірку; перелінковка і schema в неї «в роботі».
