# Clinical trials landing: огляд дизайну Крістіни, 2026-12-18

Джерело: Figma `nSO7lnnQqCaTRokR841Ew1` (Website), секція «FitXpress for Obesity and metabolic clinical trials» 5983:5650.
Фрейми: 1440 = 5983:9974, 1920 = 6017:6371, iPad mini = 6021:6670, iPhone 13 = 6030:6689.
Запит: Крістіна в DM Вадиму 12-18 (Ніка вихідна): переробила макет Слави по візуалу і блоках, адаптиви готові, далі девам.

Тексти звірено з `nika-v3b-2026-11-03.txt` + 5 правками раунду 2 (11-05). Пізнішого тексту Ніки в Slack немає (фінал може бути в Trello).

**Вердикт:** візуал і адаптиви добрі (iPad і 1920 без проблем). Девам поки рано: помилки в текстах і 3 баги на iPhone.

## Відправлено Крістіні 12-18 (пункти 4, 6, 7)

Три повідомлення в DM, ts 1797600205.914629, 1797600207.731479, 1797600209.513179.

**4. Заголовок над темними картками Outputs** (5985:14882, на всіх ширинах). «The Scan Record / Each scan reveals changes beyond weight / …what the member and the coach see» — дослівна копія з лендосу connected fitness (4387:1260-1262). У трайалі немає member і coach. «Reveals changes» звучить як обіцянка результату. Заміна:
- Eyebrow: `Scan record`
- H2: `What each scan record contains`
- Sub: `Every scan returns the same fields with a timestamp and a scan identifier. The study platform decides which results participants and sites see.`

**6. FAQ** (інстанс 5985:13939 спільного компонента з pricing). Питання = v3b. На всіх 4 ширинах усі 5 відповідей — заглушка Mobile Tailor («…86 measurements… haircut and skin tone»). Передано відповіді з v3b. До Q1 додано речення з канону `compliance.md`: «3DLOOK makes no representation as to whether clearance is required for a particular use case». Ще:
- видалити приховані групи pricing-FAQ і дублі питань;
- «Last updated: July 2026» замінити на дату публікації;
- на iPhone «+» впритул до тексту Q2.

Після редизайну регуляторний статус (UK/EU MDR, FDA) лишився тільки у відповіді Q1.

**7. Мокап із 3 телефонами** (5988:15182, растр `set-three-horizontal-phone-15-pro-mockup`, imageRef 3ce18a50…). На екранах 167/150/143 lb, Fat 42.5/35.5/27%. Це мінус 32.4 lb жиру при мінус 24 lb ваги. Навіть якби вся втрата була жиром, вийшло б 32.9%. Опечатки «December, 22th» і «Fat:35.5%». Дисклеймер прихований на всіх ширинах (5986:15092, 6017:6528, 6021:6827, 6030:6874).

Передано нові значення (~70% втрати = жир, ілюстративно; Bust → Chest, дати → етапи):

| | Baseline | Week 17 | Week 33 |
|---|---|---|---|
| Weight | 167 lb | 150 lb | 143 lb |
| Chest | 42.7" | 40.6" | 39.7" |
| Waist | 39.6" | 36.6" | 35.3" |
| Hips | 42.7" | 40.9" | 40.1" |
| Fat | 42.5% | 39.4% | 37.9% |

Дисклеймер: `Illustrative interface and values, not participant results or a treatment effect.`

## Не відправлено (чекає рішення Вадима)

1. «No personal identifiers are processed on the 3DLOOK side.» (Traceability) — формулювання прибране з `compliance.md`. Заміна: «3DLOOK cannot identify an individual from stored scan records.» Це правка раунду 2, не внесена.
2. Hero «$1,000 per month» без «From». У Pilot «$1000» замість «$1,000».
3. «45 sec from scan to results». Канон: «Under 45 sec… from photos to structured results».
5. Картка Encryption не за каноном («highest security standards», «regularly verify encryption algorithms»). Заміна: «TLS protects data in transit. Data in Amazon S3 is encrypted at rest with S3-managed keys (SSE-S3), on by default.»
8. iPhone, таймлайн Traceability: таймстемпи на x 246-351 при боксі 70-305, лінії-конектори на x=20, поза карткою.
9. iPhone: бейдж «THE STUDY PLATFORM CONTROLS» обрізаний до «…CONT».
10. iPhone: картка ціни в Pilot, шрифт 10.4 і 9.3 px.
11. Бейдж «HIPAA COMPLIANT» у футері (спільний компонент) суперечить канону і картці HIPAA & GDPR.
12. Фото в Pilot: худа модель, «BMI 23 Normal», для обезіті-трайалів не підходить.
13. AI-мокапи в картках: «Lean mass +0.9 lb»; у картці 1 фітнес-апка (Workouts, Community).
14. «1.5 to 2.0 cm» має бути «1.5-2.0 cm». «repeatability is the deciding property» — надто категорично (`accuracy-formulations.md` §4). Друге було ще у v3b і пропущене в раунді 2.
15. Хвіст підпису під логотипами після «since 2016» (правка раунду 2, не внесена).
16. Змішані одиниці: in і lb у мокапах, «in centimeters» у тексті, cm і kg у валідації.

Дрібне:
- приховані шари з текстами інших лендосів;
- усі варіанти названі «Property 1=Default»;
- зайвий фрейм Bariatric iPhone 6034:9005 у секції;
- іконка play біля «How it works»;
- Inter замість Satoshi у 3 місцях;
- старий хедер і футер.

## Форма (для девів і HubSpot/GTM)

Поля в макеті = `11acb23a` (FX | LP | Demo), порядок той самий. Розбіжності з публічним описом форми (12-18):
- Чекбокс: у HubSpot необов'язковий opt-in на розсилку, обробка на legitimate interest. У макеті — згода на обробку.
- Кнопка: «Let's talk» проти «Book a Demo».
- Плейсхолдери: «Business Email », «Company Name», «Job Title».
- `fx_vertical` має варіанти fitxpress_parent, bmi_verification, fitness, telehealth, glp1, insurance, wellness, bariatric. **Немає clinical trials і online pharmacies.** До запуску додати варіант у HubSpot і шлях у GTM lookup, перевірити тестовою заявкою.
- Стан після відправки в дизайні не намальований.
- Усі CTA ведуть на `#demo`, аліас `#form`.
