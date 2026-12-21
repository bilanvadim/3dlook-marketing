Асель, посмотрели рерайт «Body Composition Testing» (вкладка Version 2). Переписывать не нужно, это сильный обзор методов: таблица, разделы про калиперы и BIA, оговорки про STEP 1 и NICE. Ниже правки на уровне предложений.

*Что проверили у себя:*
• Линт проходит, кроме M1 в H1 (задокументированный случай, оставляем). Детектор чистый.
• Все 14 внутренних ссылок открываются, #form на лендинге есть.
• Шесть источников сверили с оригиналами: Kasper, ISSN, NICE NG246, новость NICE, Tinsley, Wilding. Ошибок нет, пять формулировок нужно смягчить (правки 5–8). Hodgdon & Beckett (DTIC) и National Academies 1992 у нас не открылись, проверь их, пожалуйста, вручную, включая номер главы NAP.
• Цифры FitXpress совпадают с каноном.
• QC по рубрике: 14 из 20, после правок будет 17–18.

*Обязательные*

*1. Ссылки на источники.* В тексте названо 8 источников, и ни один не залинкован, хотя в Publish pack написано, что якоря стоят в предложениях. Поставь ссылку на название каждого источника (URL уже есть в паке). Для рекомендаций NICE про талию и рост ссылайся на NG246 (рек. 1.9.5, 1.9.8, 1.9.15), а не на новость 2022 года. Kuriyan есть в списке источников, но в тексте не цитируется: либо процитируй, либо убери из списка.

*2. Раздел FitXpress, запись сканов.* По compliance.md §4 сканы к профилю привязывает программа.
Было: «Members or patients can check in from home between visits, and each scan adds to the same record for scan-to-scan comparison.»
Стало: «Members or patients can check in from home between visits. The program links each scan to its own member or patient record and chooses which two scans to compare.»

*3. Раздел GLP-1.* Рядом с разделом про FitXpress он читается так, будто скан показывает потерю мышц. В абзаце «For a GLP-1 program…» после первого предложения добавь: «A phone scan's lean mass value is an estimate. It cannot show what share of the loss was muscle.»

*4. Scope note.* «Every method described here produces estimates.» противоречит разделу про сантиметр, где обхваты названы измерениями.
Стало: «Every body composition result described here is an estimate.»

*Источники: смягчить формулировки*

*5. Kasper, «gold standard».* Это фраза из введения, не вывод обзора, и обзор про спортсменов.
Стало: «A 2021 review in Nutrients, by Kasper and colleagues, notes that there is no gold-standard method for measuring body composition in free-living people.»

*6. Kasper, калиперы.* «Тот же специалист» в обзоре не рекомендация.
Стало: «It recommends reporting the raw sum of skinfolds instead. Keeping the same practitioner and sites makes the trend more reliable.»

*7. DXA и беременность.* В источнике мягче.
Стало: «DXA is generally not recommended for anyone who may be pregnant.»

*8. Tinsley 2024.* Такой фразы в статье нет, это пересказ. И само исследование валидирует чужой скан из ~150 кадров и подаёт два фото как прошлое поколение, а FitXpress работает на двух фото. Предлагаю убрать часть про два фото.
Стало: «Research compares those estimates against DXA and multi-compartment models, and results differ by system.» Ссылку на Tinsley можно оставить на слове «Research» или убрать совсем.

Мелочь: в списке факторов BIA «skin temperature» → «temperature» (в Kasper кожа упоминается только для калиперов).

*Канон и повторы*

*9. Тайминг.* «Results arrive in under 45 seconds, without specialized scanning equipment.» → «It takes under 45 seconds from the photos to structured results, with no specialized scanning equipment.»

*10. FAQ 5.* Та же правка, что 18.12: «…and they do not replace DXA where a protocol requires it.» → «These methods support ongoing tracking between visits. None of them is equivalent to DXA when a workflow, protocol, or regulatory standard requires it.» В разделе «What FitXpress does not do» та же фраза: «where a workflow» → «when the workflow».

*11. Повторы соседних статей.*
• «Each method should keep its own trend line.» (8 слов совпадают с ai-body-scanning-for-fitness) → «Results from different methods belong on separate trend lines.»
• Начало раздела GLP-1 повторяет glp-1-muscle-loss: → «GLP-1 medications can lead to large weight changes. Weight alone does not separate the loss into fat mass, lean mass, and fluid.»
• FAQ 4 повторяет FAQ фитнес-статьи: → «No. DXA separates fat, lean tissue, and bone by how they absorb two X-ray energies. A 3D scan records body shape, and a model estimates composition from it.»

*12. Абзац «A 3D scan returns several kinds of data from one capture…»* убрать. Он повторяет соседние, а «follow change from one remote check-in» неверно: для изменения нужны два скана, и будки не удалённые. В таблице, строка 3D: «Remote progress tracking across many people» → «Repeat progress tracking, remote and at scale with a phone scan».

*13. Фразы про саму страницу* убрать или переписать:
• «Two closing sections look at … bariatric care.» убрать.
• «The table lists what each body composition test reports… It leaves out accuracy, which depends on…» → «Each test reports different outputs and reacts to different conditions. Accuracy depends on the reference method, the population, and the protocol.»
• «Which method fits which job is summarized in the last column of the table above.» убрать.

*14. FAQ 3.* «Body composition changes slowly» противоречит разделам GLP-1 и bariatric. → «Between two close tests, day-to-day variation can be larger than the real change. Frequent tests add little unless conditions stay the same.»

*15. Серийная запятая.* В этой версии её нет ни в одном из ~29 перечислений («fat, lean mass and bone»), в статье от 18.12 она была. Верни везде, кроме H1 и meta title.

*Publish pack:* два набора чисел (2,300 / 2,540 в Outline и 2,450 / 2,804 в паке), два написания имени автора; AEO-промпт про альтернативы DEXA отвечен в FAQ 5, а не в «over time»; смену автора с Oleksii Kaplanskyi стоит записать как решение.

*Что менять не нужно:* H1 с «DXA (DEXA)», подпись блока Hub 9 и кнопку, «not a medical device» в scope note, абзац про точность без цифр (на этой странице вопросы точности уходят на framework), «3D body model» в перечне результатов, абзац STEP 1 с оговорками, таблицу без колонки точности, порядок разделов.
