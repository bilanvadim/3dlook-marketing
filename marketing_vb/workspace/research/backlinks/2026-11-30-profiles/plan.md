# Профілі 3DLOOK у каталогах: стан на 2026-11-30 і план

Мета: посилання на 3dlook.ai і однаковий опис компанії скрізь, де його читають люди та ШІ-асистенти.

## Як перевірено

| Позначка | Що це означає |
|---|---|
| **наживо** | Сторінку відкрито сьогодні з сервера, текст і посилання прочитано |
| **пошук** | Сайт блокує сервер (403, Cloudflare). Стан взято зі знімка пошукової системи. Знімок може бути старим, перед правкою глянь сторінку у своєму браузері |

Друга спроба 2026-11-30 (інший канал доступу) відкрила ще SourceForge, Slashdot, Dealroom і Product Hunt. Crunchbase, G2, TrustRadius, Craft, Owler, Seedtable, Brandfetch, Wellfound, PitchBook, Capterra, F6S, LinkedIn, CB Insights, StartupBlink і Tracxn не відкрилися жодним способом: їх стан лишається зі знімків пошуку. LinkedIn Products звірено за скріном з кабінету.

Чи живе саме посилання в індексі Ahrefs сьогодні, не перевірено: запит до Ahrefs API заблоковано правилами доступу. Останні дані Ahrefs від 2026-10-07.

## Що знайшлося головне

1. **Колишній CEO досі стоїть керівником** на Craft, Seedtable, Golden, Tracxn і у старому профілі AngelList. Катерина 2026-11-11 просила прибрати його із сайту, тож це перший пріоритет і в каталогах. На Crunchbase вже правильно: Katerina Galich, CEO.
2. **YourFit живе в чотирьох каталогах** як продукт 3DLOOK: Capterra, TrustRadius, SourceForge, Slashdot. FitXpress там немає. На LinkedIn YourFit не опублікований (знімок пошуку був застарілий).
3. **Штаб-квартира різна:** LinkedIn і один знімок Crunchbase кажуть New York, решта San Mateo. Рішення Вадима 2026-11-30: скрізь **San Mateo, CA**.
4. **Кількість людей і сума інвестицій скрізь різні:** від 1 до 51–200 людей, від $350K до $14.7M. У нас: 28 людей, $16.2M (`overview.md`).
5. **На сайті бракує основи.** `/llms.txt` віддає 404. `/developers/` віддає 404. `/fitxpress/` редиректить на головну. У `sameAs` лише 5 соцмереж. Meta description головної досі стара («AI-powered technology company…»).
6. Профілів на Wellfound, Product Hunt (крім Starlook 2017), CB Insights, Wikidata, HackerNoon, Gust, StartupBlink не знайдено.

## Набір текстів для вставки

**Визначення (канон, spec головної §6.1), слово в слово:**

> 3DLOOK builds mobile body-scanning technology that turns two smartphone photos into body measurements, body composition estimates and 3D body models for businesses, delivered through an API and SDKs.

**Короткий рядок (до 80 знаків):** Mobile body scanning: two smartphone photos to body data, via API and SDKs.

**Продукти:**
- FitXpress: a two-photo body scan inside a health, fitness or wellness app. Returns body measurements, body composition estimates and a 3D body model.
- Mobile Tailor: remote body measuring from two photos for made-to-measure apparel and uniform companies.
- Wrist Measurement (формулювання з живої `/wrist-measurement/`, дозвіл Вадима 2026-11-30): Wrist Measurement API from two smartphone photos, with typical accuracy in the low single-digit millimeters. An API that maps each result to your size chart.

**Факти:** HQ San Mateo, CA · founded 2016 · 28 людей (діапазон 11–50) · Series A · $16.2M raised · CEO Katerina Galich · Co-founder & CCO Whitney Cathcart · CSO Ivan Makeev.

**Куди вести посилання:** компанія → `https://3dlook.ai/` · Mobile Tailor → `https://3dlook.ai/mobile-tailor/` · FitXpress → поки `https://3dlook.ai/` (окрема сторінка редиректить) · Wrist Measurement → `https://3dlook.ai/wrist-measurement/` · ціни → `https://3dlook.ai/pricing/`.

**Чого не писати:** цифри точності (лише формулювання з `accuracy-formulations.md`; по Wrist лише те, що дослівно стоїть на сторінці, без міліметрів і відсотків), по Wrist «public docs» і «self-serve» до релізу публічного API (`roadmap.md`), імена клієнтів Wrist, «HIPAA compliant», імена клієнтів без твого рішення, «global leader».

## Крок 0. Сайт (без цього профілі не зійдуться в одну сутність)

- [ ] `Organization.description` у Yoast = визначення вище.
- [ ] `sameAs`: додати Crunchbase, G2, GitHub; пізніше Wikidata.
- [ ] Meta description головної: замінити старий текст.
- [ ] `/llms.txt`: викласти (рішення від 2026-09-27, зараз 404).

## Wrist Measurement: куди додати третім продуктом

Додано 2026-11-30. Сторінка `/wrist-measurement/` жива, зовнішніх посилань з каталогів на неї немає.

| Платформа | Що зробити | Примітка |
|---|---|---|
| Crunchbase | Дописати третій продукт в опис компанії | Разом із правкою з п. 1 |
| LinkedIn Products | Додати продукт Wrist Measurement з посиланням на сторінку | Разом із п. 2 |
| G2 | Додати третій продукт у кабінеті продавця | Категорію дивитися в кабінеті; відгуків поки не просити |
| TrustRadius | Додати продукт після claim | Разом із п. 5 |
| SourceForge і Slashdot | Додати продукт | Разом із п. 6 |
| apis.io | Додати Wrist Measurement API до провайдера | Найкраще пасує за змістом. Посилання на документацію лише після релізу публічного API, до того вести на сторінку продукту |
| Dealroom, Wellfound, F6S, Owler | Згадати в описі компанії | Один рядок у переліку продуктів |
| Capterra | Не додавати зараз | Каталог про готовий софт для бізнес-користувачів, API для ювелірів і носимих пристроїв там не шукають |
| Product Hunt | Не зараз | Привід буде з публічним веб-демо |

Сторінка вже збирає споживчі запити («wrist measurement app»), а лідів не дає. Тому в описах перше слово API і явно «for businesses», щоб каталоги не додавали ще споживчого трафіку.

## Пріоритет 1. Виправити наявне (цього тижня)

### 1. Crunchbase · DR 91 · пошук
`crunchbase.com/organization/3dlook`
**Зараз:** опис уже новий (два фото, FitXpress і Mobile Tailor), CEO Katerina Galich, Series A, 11–50, 18–19 інвесторів. HQ у знімках різний.
**Зробити:**
- [ ] Увійти, HQ = San Mateo, CA.
- [ ] Перший рядок опису = визначення.
- [ ] Перевірити поле Website: `https://3dlook.ai/`.
- [ ] Перевірити, що колишній CEO не стоїть у Current Team.
**Час:** 15 хв.

### 2. LinkedIn, сторінка компанії · пошук
`linkedin.com/company/3dlook`
**Зараз:** HQ New York, 11–50, друга локація Warsaw. Продукти на сторінці: Mobile Tailor і YourFit (`linkedin.com/products/3dlook-yourfit/`).
**Зробити:**
- [ ] About: перше речення = визначення.
- [x] Вкладка Products, стан з кабінету (Вадим, 2026-11-30): FitXpress і Mobile Tailor опубліковані, YourFit і флагманський «3DLOOK» не опубліковані. YourFit не чіпати.
- [ ] Додати Wrist Measurement через «Add new product».
- [ ] FitXpress: категорія зараз «Platform as a Service (PaaS) Software». Глянути, чи є у списку LinkedIn ближча.
- [ ] Флагман «3DLOOK» (Virtual Fitting Software, не опублікований): лишити неопублікованим.
- [ ] HQ = San Mateo, CA (зараз New York).
**Час:** 20 хв.

### 3. G2 · DR 91 · пошук
`g2.com/sellers/3dlook`, `g2.com/products/3dlook/reviews`
**Зараз:** три продукти. «3DLOOK»: 12–13 відгуків, 4.5–4.6. Mobile Tailor: 1 відгук. FitXpress: 0 відгуків, опис про 80+ вимірів і склад тіла. Категорія Virtual Fitting, тобто apparel.
**Зробити:**
- [ ] Увійти в my.g2.com як адміністратор продавця (безплатно).
- [ ] Опис продавця = визначення. Описи продуктів із набору вище.
- [ ] FitXpress: попросити G2 додати health-категорію. Яка саме є в G2, дивитися в кабінеті.
- [ ] Зібрати 3–5 відгуків на FitXpress. Клієнт може сховати імʼя і компанію. Це заміна кейсам (SEO-план, п. 1.4).
- [ ] Платний G2 Starter не брати (рішення плану).
**Час:** 40 хв плюс листи клієнтам.

### 4. Capterra, GetApp, Software Advice · пошук
`capterra.com/p/232336/YourFit/`
**Зараз:** є лістинг YourFit для fashion-брендів. Сторінки 3DLOOK чи FitXpress немає. Рейтинг зі знімка виглядає помилковим, не довіряй йому.
**Зробити:**
- [ ] Увійти в кабінет вендора Gartner Digital Markets (один кабінет на три сайти) або запросити доступ до лістингу YourFit.
- [ ] YourFit: зняти або перейменувати в Mobile Tailor.
- [ ] Додати FitXpress окремим продуктом.
- [ ] PPC не вмикати (рішення плану).
**Час:** 40 хв, модерація кілька днів.

### 5. TrustRadius · DR 85 · dofollow · пошук
`trustradius.com/products/3dlook-yourfit/`
**Зараз:** «YourFit by 3DLOOK», 0 відгуків, опис про virtual try-on.
**Зробити:**
- [ ] Claim профілю вендора (безплатно).
- [ ] Попросити перейменувати продукт або додати FitXpress і Mobile Tailor, YourFit позначити знятим.
- [ ] Website → `https://3dlook.ai/`.
**Час:** 30 хв.

### 6. SourceForge і Slashdot · наживо
`sourceforge.net/software/product/3DLOOK-YourFit/`, `slashdot.org/software/p/3DLOOK-YourFit/`
**Зараз:** «3DLOOK YourFit» на обох сайтах. Сторінки нічиї: стоїть «Claim this Page». Відгуків 0. Посилання веде на `3dlook.me/yourfit/`. Опис про примірку одягу («measure fully dressed people», virtual try-on). На Slashdot рік заснування 2015 (помилка). Mobile Tailor у каталозі tailoring з ціною $99/міс (це зі знімка пошуку).
**Зробити:**
- [ ] Claim через SourceForge (один кабінет на обидва сайти).
- [ ] Відгуків 0, тому сторінку YourFit перейменувати у FitXpress: опис із набору, посилання `https://3dlook.ai/`, рік 2016, HQ San Mateo.
- [ ] Ціну Mobile Tailor звірити з `/pricing/`.
**Час:** 30 хв. У попередньому списку цих двох не було.

### 7. Craft.co · DR 72 · пошук
`craft.co/3dlook`
**Зараз:** CEO колишній, 5 людей, $9.9M. За Ahrefs (10-07) посилання веде на старий `/about_3dlook`.
**Зробити:**
- [ ] Надіслати запит на оновлення через форму на сторінці профілю: керівництво, людей, фінансування, website.
**Час:** 15 хв.

### 8. Tracxn (пошук) і Dealroom (наживо)
`tracxn.com/d/companies/3dlook/…`, `dealroom.co/companies/3dlook/`
**Зараз:** Tracxn: CEO колишній, $11M, є другий запис «3Dlook» з $14.7M (схоже на дубль). Dealroom: у шапці New York City, у тексті San Mateo. Опис повторює стару meta description сайту. Засновниками названі Rogovskiy, Makeev, Cathcart, Arapov. Продукти: YourFit, Mobile Tailor, FitXpress, Uniform Pro. Клієнтів поіменно немає. Посилання на сайт на публічній сторінці не видно.
**Зробити:**
- [ ] Dealroom: claim профілю (безплатно). HQ у шапці → San Mateo, опис → визначення, команда → чинне керівництво, прибрати YourFit і Uniform Pro, додати Wrist Measurement, вписати website.
- [ ] Tracxn: запит на правку керівництва і злиття дубля.
**Час:** 30 хв. У попередньому списку цих двох не було.

### 9. Wellfound (колишній AngelList) · DR 87 · пошук
`angel.co/company/3dlook` → `wellfound.com/company/3dlook`
**Зараз:** профіль 2017 року. Опис про SAIA Perfect Fit, London і San Mateo, $350K, засновники Arapov і Rogovskiy. Посилання в Ahrefs втрачено 2026-09-29.
**Зробити:**
- [ ] Спробувати Claim. Якщо адміном є колишній засновник, писати в підтримку Wellfound з корпоративної пошти.
- [ ] Повністю переписати: визначення, продукти, команда, фінансування, website.
**Час:** 30 хв плюс очікування підтримки.

## Пріоритет 2. Дрібні правки (за один захід, близько 1,5 години)

| № | Платформа | Перевірка | Зараз | Зробити |
|---|---|---|---|---|
| 10 | Owler `owler.com/company/3dlook1` | пошук | 25–100 людей, $14M, конкуренти MTailor, Texel, Styku | Безплатний акаунт, правка опису, CEO і website |
| 11 | Seedtable `seedtable.com/companies/3dlook` | пошук | Засновник і CEO колишній, 1 людина, $12.2M | Лист із проханням оновити; дані тягнуться з Crunchbase |
| 12 | Golden `golden.com/wiki/3DLOOK-AMB5Z5J` | наживо | Адреса тепер редиректить (301) на Seedtable. Окремого профілю більше немає | Нічого. Закривається пунктом 11 |
| 13 | F6S | пошук | Сторінки компанії немає. Є опис «computer vision, deep learning» у списках і посилання з особистого профілю Arapov | Створити сторінку компанії від свого акаунта |
| 14 | GitHub `github.com/3dlook-me` | наживо | Організація жива, посилання на 3dlook.ai є. Bio: «Leading mobile 3D body scanning technology» | Bio = короткий рядок. Більше нічого |
| 15 | apis.io `apis.io/providers/3d-look/` | наживо | Назва «3D Look», 2 API, посилання на `saia.3dlook.me/docs/` і `perfectfit.html`, а також на `/contact-us/` і `/pricing/` | Запит на правку через «Add your API»: назва 3DLOOK, актуальна документація |
| 16 | FashionUnited `fashionunited.com/companies/3dlook` | наживо | Старий текст: «global leader», virtual fit, Series A $6.5M, названо Tailored Brands і Dickies | Замінити на визначення плюс абзац про Mobile Tailor. Імена клієнтів: питання 2 |
| 17 | Brandfetch `brandfetch.com/3dlook.ai` | пошук (блок) | Не прочитано | Claim бренду, звірити лого і кольори з `DESIGN.md` |
| 18 | PitchBook `pitchbook.com/profiles/company/171409-69` | пошук | Профіль є: «virtual try-on for retail», близько 20 людей, $11.7M, Series B позначено скасованим | Форма оновлення профілю компанії на PitchBook: опис, люди, раунди |

## Пріоритет 3. Створити нове

### 19. Wikidata · наживо (API повернув 0 записів)
**Зробити:**
- [ ] Акаунт, на сторінці користувача вказати звʼязок із компанією.
- [ ] Створити елемент: instance of business, inception 2016, official website, headquarters, industry, LinkedIn ID, Crunchbase ID, GitHub.
- [ ] До кожного твердження додати незалежне джерело. Потрібні 2–3 публікації у пресі, наприклад про Series A чи LVMH Innovation Award.
- [ ] Після створення додати URL у `sameAs`.
**Час:** 1 година. Без джерел елемент видалять.

### 20. CB Insights · DR 87 · пошук
**Зараз:** окремого профілю пошук не показує. 3DLOOK є конкурентом у чужих профілях, опис там уже про health, fitness і fashion.
**Зробити:**
- [ ] Знайти профіль через пошук на сайті у своєму браузері.
- [ ] Подати дані через форму для компаній на cbinsights.com (назву форми глянь на сайті, я її не відкрив).
**Час:** 30 хв.

### 21. StartupBlink · DR 73
**Зараз:** не знайдено. **Зробити:** безплатно додати стартап на карту. **Час:** 10 хв.

### 22. Product Hunt
**Зараз (наживо):** лише Starlook, 2017 рік, 0 відгуків. Кнопка сайту веде в App Store на старий застосунок, у соцмережах стоїть `angel.co/3dlook`. 3DLOOK власником не названо.
**Порада:** запуск відкласти. FitXpress продається через демо-дзвінок, а Product Hunt оцінює те, що можна спробувати одразу. Привід зʼявиться з публічним демо, наприклад PWA для CES.

## Не робити

| Платформа | Причина |
|---|---|
| Built In, Built In SF | Перевірено наживо: опис свіжий (health, wearables, apparel, GLP-1), 26 людей, посилання на 3dlook.ai живе. Правити нічого |
| Partnerbase | Сторінка про партнерство Sophelle і YourFit, веде на `3dlook.me/yourfit/`. Керувати нею не можна |
| HackerNoon | Сторінки компаній там зʼявляються після публікацій. Має сенс лише разом зі статтею |
| Gust, Foundersuite | Інструменти для збору інвестицій, не каталоги |
| RocketReach, Datanyze, RevenueBase, LeadIQ | Автозбірні бази |
| BBB, YellowPages, Techstars | Локальні каталоги США та лише для випускників |

## Питання до тебе

1. ~~Штаб-квартира~~: вирішено, San Mateo, CA.
2. **Клієнти в описах** (Tailored Brands, Dickies на FashionUnited; TOM FORD, Walmart на CB Insights): прибирати чи лишати?
3. **YourFit:** скрізь знімати чи перейменовувати в Mobile Tailor?

## Порядок

| Коли | Що | Час |
|---|---|---|
| День 1 | Крок 0 на сайті, Crunchbase, LinkedIn | 1,5 год |
| День 2 | G2, Capterra, TrustRadius, SourceForge | 2,5 год |
| День 3 | Craft, Tracxn, Dealroom, Wellfound | 2 год |
| Тиждень 2 | Пріоритет 2 одним заходом | 1,5 год |
| Тиждень 2–3 | Wikidata, CB Insights, StartupBlink | 2 год |
| Постійно | Відгуки на G2 для FitXpress | – |

Джерела: `../2026-10-07-refdomains/` (Ahrefs), `../../seo-fitxpress-2026-09/2026-09-25-fitxpress-seo-plan.md` (фаза 4), `../../../pages/homepage/spec-2026-10-21.md` §6.1.
