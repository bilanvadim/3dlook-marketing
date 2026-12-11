# Log: bariatric landing

## 2026-10-16: page-builder review of Nika's draft (Vadim: «збери всю інфо і запусти аналіз пейдз білдер»)

- Source: Slack #marketing (C0C0TBSM90E), thread 1792072808.121969, 2026-10-15 14:00 UTC. Nika:
  «Посмотрите пожалуйста страницу. Очень нужен ваш фидбек насколько точно я попадаю в боль клиник.»
  File `fitxpress-bariatric-landing (2).html` (F0C9KTH3JHX) → `nika-draft-2026-10-15.html`.
- Same thread, 15:45 UTC: Asselya ran the page through her chat, 17 edits plus an open product question
  (API weight limits 40-200 kg vs validation 38-210 kg). File `fitxpress-bariatric-landing-updated.html`
  (F0C93NFNWTH) → `asselya-updated-2026-10-15.html`. 10-16 09:26 Nika pinged Vadim again; he answered
  «После обеда гляну!».
- Folder slug follows `landing-map.md` (`for-bariatric-clinics`); the draft's own URL is
  `/fitxpress/for-bariatric-programs/`, open in `gate-reports.md`.
- Vadim's decisions during the run: post-op follow-up is the primary pain and the page's emphasis;
  pricing moves to requests instead of scans. Both in `gate-reports.md`.
- Checks run: detector `--channel page` on both versions, kit word count, you/your, FAQ count, schema,
  Yoast lengths, live `/pricing/` (still "scans" on 10-16), public API docs (entered weight 40-200 kg,
  height 145-220 cm), hero at 1280×800 and layout at 375 px (Nika's version), fact check against
  `proof-points.md`, `compliance.md`, `tech-spec.md`, `pricing.md`; primary-source check of the two
  problem statistics and the clinics' pain (research subagent).
- Primary-source check done (`sources-problem-block.md`): 44.6% right but "main reason" overstated
  (29.7%); 40% right but population-level and argues against entered-height/weight BMI → drop. Strong
  post-op facts: MBSAQIP 6.2, NICE NG246, SOReg 46.1%, lean mass ~21-22% of weight lost at 12 months.
- Blind judges round 1: Nika 54, Asselya 53 (threshold 85), both lowest on sales argument.
- Review for Nika in Russian: `review-2026-10-16-nika-ru.md`. Sent 2026-10-16 on Vadim's go («тут можна на російській»): a short Russian reply plus the review and `sources-problem-block.md` as files in her thread (reply ts 1792169577.318879).
- 2026-10-16, v2 build on Vadim's request. Ahrefs pull (~1,900 units) → focus keyphrase `bariatric
  patient tracking`, URL `/fitxpress/for-bariatric-programs/`, folder renamed from `for-bariatric-clinics`.
  Build script on Nika's template; three cut rounds 1,963 → 1,621 words; hero checked at 1280×800,
  layout at 375 px. Vadim mid-run: «1900 теж норм. можливо подвинемо?» (kit ceiling question, open).
- 2026-10-16, v2 judged three times by fresh blind subagents: 71 / 71 / 71 (gate 85 not taken; hard fail
  left = logo placeholder). Final fixes applied after round 3 without rescoring. `TODO.md` lists the three
  blockers (pricing unit, API weight limit, Smart Scales beta).
- 2026-11-30, the Trello HTML is byte-identical to page-v2-2026-10-16.html. The design came back for approval; review
  sent to Vadim only, the design is not ready for dev. Open until Nika confirms: the shorter H1.
- 2026-11-30, Vadim: all figures, in images and text, go to US units; accuracy data stays metric.
  `page-us-units-2026-11-30.html` = v2 with units and dates only (no copy edits); mock 262.4 → 223.5 lb,
  waist 51.8 → 46.5 in, 8.1 kg → 17.9 lb. Per-screen list for the designer: `us-units-2026-11-30.md`.
  Mock height 5 ft 6 in, so BMI 36.1. Not yet in Trello.
- 2026-12-11 · Vadim: «нова сторінка… перевір детально щоб по СЕО ГЕО все чітко було» → live check of https://3dlook.ai/fitxpress/for-bariatric-programs/ (WP 45766, parent fitxpress, published 12-11 ~09:53 UTC): review-2026-12-11-live.md + published-live-2026-12-11.md. Good: approved URL + H1, indexed by Google already (crawl 10:43, canonical match, Breadcrumbs + Videos PASS), AI bots get full SSR text, FAQ schema 4/4, GTM fx_vertical = bariatric, prices = /pricing/. Fix: «2 attempts attempts», comparison block uses the GLP-1 beyond.webp (167→150 lb), check-bmi.webp BMI 24.3 «Proceed to consultation», encryption block (same as GLP-1), title 85 / meta 168. GEO/SEO: 0 in-body inbound links (hub article TODO), no sibling links, not in llms.txt, GEO prompt «remote body data collection before bariatric surgery consultations» has no FAQ, generic fitness video as VideoObject.
- 2026-12-11 · Vadim: «про тайтл пункт скинь мені в слак на російській» → title + meta point (85 → approved 53; meta 168 → approved 144; where: Yoast on page 45766, then WP Rocket purge) posted to Vadim's self-DM D0897FZH5DZ, ts 1796988556.962129, read back OK.
- 2026-12-11 · Vadim: «і пункт про FAQ також скинь в слак» → FAQ/GEO point (5th FAQ for the 6% AEO prompt «Which tools can support remote body data collection before bariatric surgery consultations?», EN answer ready to paste, detector CLEAN; add to FAQ + hand-coded FAQPage JSON-LD on page 45766, then cache purge) posted to Vadim's self-DM D0897FZH5DZ, ts 1796988652.457559, read back OK.
