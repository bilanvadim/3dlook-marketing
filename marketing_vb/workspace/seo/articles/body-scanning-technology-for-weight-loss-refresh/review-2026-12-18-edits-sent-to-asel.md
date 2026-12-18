Асель, посмотрели рерайт «Body Scanning Technology for Weight Loss» (вкладка Version 2). Переписывать не нужно, статья хорошая: сильнее всего таблица методов и список полей чек-ина. Ниже правки на уровне предложений.

*Что проверили у себя (у тебя это не запускалось):*
• Линт проходит: 2,109 слов при норме 1,615–2,185, детектор чистый.
• Все 11 внутренних ссылок открываются, якорь #form на лендинге есть.
• Три внешних источника сверили с оригиналами. NICE NG246 (рек. 1.9.3 и 1.9.12) и обзор Heymsfield 2014 подтверждают текст полностью. Turicchi подтверждает с уточнениями, см. правку 1.
• Цифры точности, повторяемость, хранение данных, RTPV и «not a medical device» совпадают с каноном.
• QC по рубрике: 14 из 20, после правок ниже будет выше.

*Правки*

*1. Turicchi, раздел 2.* В статье 1,421 это участники недельного анализа, а не всего исследования, и написано «around 0.35%» как отклонение от собственного тренда веса.
Было: «In the NoHoW weight loss maintenance trial, 1,421 participants weighed themselves on smart scales. Their weight fluctuated by 0.35% within a typical week, rising over the weekend and falling on weekdays, as reported by Turicchi and colleagues in PLOS ONE (2020).»
Стало: «Turicchi and colleagues in PLOS ONE (2020) analyzed smart-scale readings from 1,421 participants in the NoHoW weight loss maintenance trial. Within a typical week, weight deviated by around 0.35% from each person's underlying trend, rising over the weekend and falling on weekdays.» Ссылка остаётся на имени авторов.

*2. Вступительная сцена.* Она почти дословно повторяет вступление ai-body-scanning-for-fitness. Привязка к выходным убирает повтор и подводит к данным о недельных колебаниях.
Было: «The weight chart has barely moved since the last one. The member's waist may have changed, but the app records only weight.»
Стало: «The check-in falls just after a weekend, and the weight chart shows almost no change since the last one. The member's waist may have changed, but the app records only weight.»

*3. Повторяемость, раздел 4.* Сейчас слишком категорично, канон (accuracy-formulations §3.4) требует условную форму.
Было: «Repeatability decides whether a small change between two check-ins can be read at all.»
Стало: «Whether a small change between two check-ins can be read depends on the size of the change and on scan-to-scan repeatability.»

*4. Границы, раздел 6.* Наша фраза сужает каноническую (§2.1).
Было: «It does not replace DXA, BIA, or a calibrated scale where a protocol requires them.»
Стало: «It is not equivalent to DXA, BIA, or a calibrated scale when the workflow, protocol, or regulatory standard requires those methods.»

*5. Тайминг, короткий ответ.* Публичная формулировка одна: «under 45 seconds from the photos to structured results».
Было: «…the member takes two guided photos, front and side, and the app gets structured results in under 45 seconds.»
Стало: «…the member takes two guided photos, front and side. It takes under 45 seconds from the photos to structured results.»

*6. FAQ про данные.* После предложения об удалении фото добавить: «The app decides whether to keep its own copies of the photos, under its own retention policy.» Это compliance.md §3: фото хранятся у клиента, мы удаляем свою копию сразу или в течение 30 дней.

*7. FAQ про мышцы.* Вес для оценки состава необязателен, в разделе 5 у тебя это уже так.
Было: «derived from body measurements, height, and weight»
Стало: «derived from body measurements, height, and, where provided, weight»

*8. Ещё два повтора соседней статьи.*
• «Each keeps its own trend line, because their numbers are not interchangeable.» → «Each reading stays on its own chart, labeled with its method.»
• «The program compares two scans it selects, and the app shows the member the change between them.» → «The program picks which two scans to compare, and its progress view shows the difference.»

*9. Мелочи.*
• Поле «Capture conditions, such as clothing, lighting, and phone position.» → «Capture conditions the member confirms at each scan, such as form-fitting clothing and a stable phone position.» Скан сам не возвращает данные об одежде и освещении.
• «in three places:» → «in three ways:»
• «kg/m2» → «kg/m²»
• Ссылку на «How to measure body composition» перенести из Further reading в раздел 3, после таблицы.

*Что стоит ужать (не ошибки)*
• Перечень результатов скана повторяется четыре раза (короткий ответ, раздел 5, FAQ 1, финал), «lean mass is an estimate» три раза. Достаточно оставить по два.
• Абзац про Heymsfield заканчивается на открытом исследовательском вопросе и подводит к ожиданию, что скан покажет потерю мышц. Мы этого не обещаем. Лучше закончить тем, что доля безжировой массы меняется, и поэтому один вес картину не даёт.
• Publish pack противоречит сам себе: автор в одном месте «открытый вопрос», в другом уже решён (и два написания имени); три разных количества слов (2,112 / 2,105 / 2,109); написано, что проверено 9 ссылок, а их 11.

*Что менять не нужно:* «3D body model» в перечне результатов оставляем. По живой /pricing/ 3D-модель входит в Starter, в Pro только 3D-сравнение прогресса и визуализация цели, у тебя написано верно.
