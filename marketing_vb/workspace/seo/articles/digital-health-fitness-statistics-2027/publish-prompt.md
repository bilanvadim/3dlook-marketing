Опублікуємо нову статтю в блозі 3dlook.ai (WordPress, Gutenberg, кастомна тема, я залогінений у wp-admin). Текст статті в файлі `publish-body.md`, який я додаю до цього повідомлення. Нічого не переписуй і не скорочуй: текст, цифри, посилання й анкори мають піти як є.

ЗАБОРОНЕНО:
- ставити чи оновлювати плагіни, натискати «Update WordPress / plugins»;
- чіпати інші пости, крім кроку 9;
- чіпати синхронізований патерн 42924 «[e-book] The Digital Health Revolution» (це інший е-бук);
- натискати Publish до мого «ок» на кроці 7.
Якщо щось іде не так, як описано (помилка, немає блоку чи поля, плашка «X is currently editing») — зупинись і напиши мені, нічого не виправляй навмання.

КРОК 0. Медіа. Відкрий https://3dlook.ai/wp-admin/upload.php і перевір, що в Media Library є п'ять файлів (я завантажую їх сам перед запуском). Якщо якогось немає — стоп, скажи якого.
- digital-health-fitness-statistics-2027-cover.webp
- digital-health-fitness-statistics-2027-social.jpg
- health-fitness-app-downloads-retention-statistics.webp
- telehealth-market-size-claims-statistics.webp
- glp-1-weight-management-statistics.webp
Кожному постав Alt text із таблиці:
| Файл | Alt text |
|---|---|
| …-2027-cover.webp | Digital health and fitness statistics for 2027: four market figures with their sources |
| …-2027-social.jpg | Digital health and fitness statistics for 2027: four market figures with their sources |
| health-fitness-app-…webp | Health and fitness app statistics: 3.96 billion downloads in 2025 and retention falling from 24% on day 1 to 7% on day 30 |
| telehealth-market-…webp | Telehealth statistics: market growing from $113 billion in 2025 to $441 billion by 2034, and leading conditions in U.S. telehealth claims |
| glp-1-weight-…webp | GLP-1 and weight management statistics: five market figures with their sources |

КРОК 1. Еталон структури. Відкрий у редакторі (нічого не зберігай) пост 45729 «mobile-body-scanning-software-wellness-apps» і подивись у List View, які блоки там стоять і в якому порядку: Intro (ACF-блок `acf/intro-block`) першим, далі заголовки й абзаци, Image, Yoast FAQ, Further reading (`acf/further-reading`) в кінці. Нова стаття має ту саму структуру. Закрий без збереження.

КРОК 2. Posts → Add New.
- Title: `Digital Health and Fitness Statistics for 2027: 14 Market Figures`
- Slug (URL): `digital-health-fitness-statistics-2027`
- Category: та сама, що в пості `glp-1-market` (відкрий його і подивись, яка там категорія; очікую «GLP-1 & Weight Loss Programs» або найближчу до неї). Якщо не впевнений — спитай мене.
- Author: Asselya Sekerova, user ID 32. У випадаючому списку її немає, тому через консоль: `wp.data.dispatch('core/editor').editPost({author: 32})`. Dropdown не чіпай.
- Featured image: `digital-health-fitness-statistics-2027-cover.webp`.

КРОК 3. Контент.
1. Першим блоком постав Intro (`acf/intro-block`) з текстом:
   `Fourteen digital health and fitness statistics, each with its named source and year: consumer demand, health and fitness apps, telehealth, GLP-1 and weight management, fitness clubs and preventive care.`
2. Далі весь текст із `publish-body.md` по порядку: `##` = H2, `###` = H3, абзаци = Paragraph, `**…**` = жирний, посилання з тими самими URL і анкорами. Зовнішні посилання (не 3dlook.ai) відкривай у новій вкладці.
3. Рядки-маркери не є текстом, заміни їх блоками:
   - `[[IMAGE 1: …]]`, `[[IMAGE 2: …]]`, `[[IMAGE 3: …]]` → блок Image з відповідним файлом із Media Library, розмір Full, вирівнювання як у еталоні, без підпису.
   - `[[FAQ BLOCK …]]` → крок 4.
   - `[[EBOOK PATTERN 45790]]` → синхронізований патерн «[e-book] The Next Big Leap in Health, 2027 Edition» (ID 45790). Встав його як synced pattern, не розгортай у звичайні блоки.
4. Якщо в еталоні в кінці стоїть Further reading (`acf/further-reading`), додай такий самий блок останнім із трьома статтями: `glp-1-market`, `ai-in-fitness-industry`, `the-potential-of-ai-in-telehealth`.

КРОК 4. FAQ. На місці маркера постав H2 `Frequently asked questions` і під ним блок Yoast FAQ з трьома парами:
1. Q: `What are the key digital health and fitness statistics for 2027?`
   A: `Several stand out. Ipsos Global Trends 2025 put demand for health control at 79% of global citizens. Sensor Tower counted 3.96 billion health and fitness app downloads in 2025. The Health & Fitness Association recorded 81 million U.S. fitness-facility members in 2025. The full set sits above, each with its source and year, and the ebook carries the analysis.`
2. Q: `How big is the GLP-1 and weight management market?`
   A: `Two figures frame it. Goldman Sachs Research expects the anti-obesity drug market to hit $95 billion by 2030. Grand View Research valued the broader U.S. weight management market at $37.9 billion in 2023, with $76.9 billion projected by 2030. Both match the figures above, and together they show growth on the drug side and across weight management more broadly.`
3. Q: `How many Americans belong to a fitness facility?`
   A: `The Health & Fitness Association reported a record 81 million Americans belonged to a fitness facility in 2025, an all-time high. That membership base matches the figure above and gives engagement and retention programs their widest reach yet.`

КРОК 5. Yoast SEO.
- Focus keyphrase: `digital health and fitness statistics`
- SEO title: `Digital Health and Fitness Statistics 2027: 14 Figures`
- Meta description (вона ж підзаголовок під H1 на сайті): `Fourteen digital health and fitness statistics for 2027, each with a named source and year, covering telehealth and GLP-1. Download the 2027 Edition.`
- Вкладка Social: Facebook image і X image = `digital-health-fitness-statistics-2027-social.jpg`. Title і description у Social лиши порожніми.

КРОК 6. Перевірка перед показом. Переконайся, що в тексті немає довгих тире (— або –), немає залишків маркерів `[[`, речення «FitXpress is not a medical device.» є рівно один раз, а посилання на https://3dlook.ai/ebook-the-next-big-leap-in-health/ є щонайменше двічі в тексті плюс у патерні.

КРОК 7. Save draft. Дай мені посилання на Preview і короткий список: категорія, автор, скільки блоків Image, чи став патерн 45790, чи є Intro і Further reading. Чекай мого «ок».

КРОК 8. Після «ок»: Publish. Потім WP Rocket: Clear cache і Preload. Відкрий https://3dlook.ai/content-hub/digital-health-fitness-statistics-2027/ в анонімному вікні й перевір, що сторінка віддає 200, є обкладинка, три графіки, FAQ і блок е-бука.

КРОК 9. Внутрішнє посилання на нову статтю. У пості 41051 «The Next Big Leap in Health, 2027 Edition [eBook]» додай окремим абзацом у кінці основного тексту (перед формою чи блоком е-бука, якщо вони останні):
`The outside figures behind this edition are collected, with sources and years, in [digital health and fitness statistics for 2027](https://3dlook.ai/content-hub/digital-health-fitness-statistics-2027/).`
Update, знову Clear cache.

ЗВІТ: ID нового поста, URL, категорія, що зроблено по кожному кроку, що не вдалося і чому.
