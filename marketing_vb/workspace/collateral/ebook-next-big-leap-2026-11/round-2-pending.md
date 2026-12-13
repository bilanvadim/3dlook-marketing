# eBook 2027 Edition: round 2 changes (collecting, NOT applied yet)

Vadim 2026-12-13: «давай спочатку зберемо всі зміни а потім ти будеш їх вносити».
Apply all at once to Figma copy 7djcuSI1yQMSIvLi2iBJo1 (base version 2432377638293165815), then re-export,
shrink (shrink_pdf.py 130 / 75 / 0.5), pixel-compare, send.

## Agreed
1. p46 (180:745) bring white-label back with the canon boundary (tech-spec.md, faq.md). Proposed text:
   "Businesses can white-label the experience around the scan: onboarding, consent, progress and results
   screens follow their own brand and flow. Only the SDK's photo capture step stays fixed, because its pose
   and tilt validation protects measurement accuracy."
   Headings p3 10:332, p46 180:743, p47 182:836: "Flexible" -> back to "Customizable" (Vadim to confirm).

## Open questions raised (Vadim to decide)
2. p16 (83:168) Adjust 24% -> 7% is 2022 data (same as the fitness landing); old was "2024 Health and Fitness
   App Report" 37% -> 9%. Keep Adjust or revert?
3. p33 "Source: TechReport" (158:677) under the 2023 telehealth chart links to a dead page. Archive link, or
   drop the chart?

## From Vadim
(add here)

## Full re-read 2026-12-13 (candidates, Vadim picks scope)
A. Misses / errors
- p38 "With nearly 90 precise measurements" still there (missed: line break inside the phrase) -> "80+ body measurements".
- p47 stray subheading "Flexible AI Body Data Integration" (182:836) on the Conclusion page: ch.6 heading left over from the 2024 design. Remove or replace.
- p17 same sentence twice (body + blue callout "Budget constraints, outdated infrastructure...").
- p46 "SDK (Android / IOS)" -> iOS; "predicted model", "validation messages", "etc." unclear.
- p23 block "FitXpress as a Solution for Weight Loss" links to homepage -> GLP-1 landing.
B. Compliance / canon left
- p22 "precise calculations"; "monitor the effectiveness of treatments like GLP-1 agonists".
- p34 RPM: "track ... muscle mass changes", "optimize chronic disease management"; p24 "chronic condition management".
- p39 "real-time tracking of ... weight changes, muscle-to-fat ratios".
- p6 "addressing small issues before they become major health concerns"; p20 "even movement patterns" (we do not do movement).
- p47 "unparalleled accuracy"; p48 "Accurate body data"; p5 "precise, real-time measurements", "science-backed".
- p16 "smart scales can vary significantly in accuracy" vs our feature name Smart Scales; p41 "smart scales".
- p32 "Telehealth is disrupting healthcare" (no-go word).
C. Stale data (see table sent 12-13): p8 Ipsos/GfK/WEF, p9 Statista chart, p15 Futurescan, p26 $302B, p31 chart (US weight management) does not match text (global preventive $243B), p33 TechReport dead, p37 IFIC 2023, p41 chart no source/year; p10 HBR/Forbes links, quotes p19 (Hosein, Thinkhat) and p35 (Orzechowski, Infermedica): check titles.
D. Lead-gen gaps
- No proof: no customers, no "100+ clients", no case.
- No verification use cases (online pharmacy BMI verification, insurance, employer wellness), which are current ICP priorities; book is fitness-heavy.
- p19 Regulatory section ends without our answer -> one line + link to the trust FAQ.
- CTAs only p23, p40, p49; p49 "drive your revenue growth".
- p46 "initial testing phase" vs real path demo -> contract -> first month for integration.
E. Style: 2024 tone ("seismic shift", "revolutionized", "cutting-edge", "seamless", "leverage" x many, "In today's fast-paced world" p16, em dashes).
F. Design: product screens may be old UI (p22, p23, p29, p40, p49); p29 same Fat/BMI on different dates; PDF metadata title.

## STATUS 2026-12-13: all groups A-F applied (see memory project_ebook_relaunch_2026_11). Open questions for Vadim listed there.
