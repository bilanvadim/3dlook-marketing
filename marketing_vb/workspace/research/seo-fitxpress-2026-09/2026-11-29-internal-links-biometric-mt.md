# Перелинковка 29.11.2026: biometric screening + Mobile Tailor

Правки сделаны в WordPress через Claude in Chrome (промпты Вадима). Каждая правка проверена curl без cookies после очистки кеша WP Rocket: видимый текст сравнивали с обходом сайта до правок. Ссылки открываются в той же вкладке.

**01.12.2026:** откат сайта из бэкапа стёр все эти правки и саму статью biometric. В тот же день их внесли заново. Проверка curl 01.12 13:36 UTC: тексты и ссылки построчно совпадают с версией 29.11. Новый ID статьи biometric: 45726 (был 45713). **В тот же день (между 14:24 и 14:58 UTC) второй откат снова стёр все эти правки и статью biometric. Внесено ещё раз и проверено curl в 16:54 UTC: построчно совпадает с версией 13:36. ID статьи biometric теперь 45712.**

## 1. Входящие ссылки на новую статью what-is-a-biometric-screening (post 45713)

Обход 196 URL из sitemap: «biometric screening» в тексте упоминают только 43663 и 39003.

| Источник | Post | Раздел | Анкор | Что изменилось в тексте |
|---|---|---|---|---|
| wellness-rewards-verification-employers-insurers-using-ai-3d-body-scanning | 43663 | H3 «Verifying participation in employer wellness programs» | biometric screening | ничего |
| top-health-tech-companies | 39003 | H3 «Medifast» | biometric screenings | ничего |
| ai-body-data-wellness-platforms | 45070 | H2 «Wellness and adjacent applications» | biometric screening | +2 предложения: «In a biometric screening, the body metrics can move to those check-ins. Blood pressure still needs a cuff, and blood tests need a lab or a home kit.» |

## 2. Mobile Tailor: try-on и отраслевые страницы

Источники выбраны по кликам GSC за 29.08–27.11.2026.

| Источник | Post | Клики 90 дн. | Анкор | Куда ведёт |
|---|---|---|---|---|
| ar-clothing-try-on-tools | 18406 | 14 | virtual try-on | /content-hub/virtual-clothing-try-on/ |
| virtual-fitting-room-for-ecommerce | 29900 | 39 | virtual try-on solutions | /content-hub/virtual-clothing-try-on/ |
| body-measurement-app-for-clothing | 24002 | 582 | made-to-measure businesses | /mobile-tailor/for-made-to-measure/ |
| body-scanning-technology-for-apparel | 38076 | 189 | custom-fit clothing on demand | /mobile-tailor/for-on-demand-manufacturing/ |
| body-scanning-technology-for-apparel | 38076 | 189 | uniform sector | /mobile-tailor/for-uniforms/ |

Исправлена ошибка в 38076: анкор на кейс ASI «reduced their cost savings by 24%» → «reduced manual measuring costs by 24%». Так сформулировано в самом кейсе `/content-hub/case-study-asi-3dlook/`.

После правок на try-on ссылаются 3 статьи. До 29.11 ссылалась только how-to-impelement-ar-in-fashion.

## 3. Состояние MT-кластера (обход 29.11) — вход для фазы 6 (Q1 2027)

- 75 MT/fashion-постов. На 24 из них редакционных ссылок нет: в основном это новости, пресс-релизы и вебинары. На какую-либо страницу `/mobile-tailor/*` ссылается 31 пост.
- На `/for-made-to-measure/`, `/for-uniforms/` и `/for-on-demand-manufacturing/` до 29.11 вело по 3 редакционные ссылки.
- YourFit всё ещё упоминается в тексте 36 страниц. Больше всего: case-study-ta3-swim (12), sustainable-fashion-trends (8), how-to-handle-ecommerce-returns (8), apparel-return-rates-the-stats-retailers-cannot-ignore (8), top-11-fashion-technologies (7), how-to-reduce-returns-in-ecommerce (7), case-study-dickies (7).
- Полную перелинковку MT делать вместе с аудитом fashion-постов и рефрешем MT. Часть сирот уйдёт в noindex или 301, поэтому ставить на них ссылки сейчас нет смысла.
- Косметика на будущее:
  - в 38076 стоит «Additionally,&nbsp; accurate» (двойной пробел);
  - в 24002 анкор «Mobile Tailor » захватывает пробел.
