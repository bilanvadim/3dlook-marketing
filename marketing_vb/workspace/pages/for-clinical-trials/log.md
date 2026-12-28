# Log: clinical trials landing

## 2026-10-28: page-builder review of three drafts (Vadim: «в слаці маркетинг Ніка скинула драфт клінікал тріалс. почитай та запусти пейдж білдера з оцінкою»)

- Source: Slack #marketing (C0C0TBSM90E), thread 1793092031.104189, 2026-10-27 09:07 UTC. Nika: first draft of
  the clinical trials landing, two versions, no clinical trial clients in the CRM, "one of the weakest pages for
  me". Files `fitxpress-clinical-trials-landing-v3.html` (F0CC9DQFXLK) → `nika-v3-2026-10-27.html` and
  `fitxpress-clinical-trials-landing-v2.html` (F0CC9DQFN75) → `nika-v2-2026-10-27.html`.
- Same thread, 09:11 UTC: Vadim posted the hub article link.
- Same thread, 15:17 UTC: Asselya ran both through ChatGPT with the keyword map and guardrails, picked v2, ten
  changes. File `fitxpress-clinical-trials-landing-v4.html` (F0CCCQ1JMJP) → `asselya-v4-2026-10-27.html`.
- Text extracts: the `.txt` files beside each HTML.
- Checks run: kit word count, FAQ count, you/your, Yoast lengths, schema, detector `--channel page`, live
  `/pricing/` (still "scans" on 10-28), live hub title, form id, hero at 1280×800 and layout at 375 px (v2, v4),
  fact check against `proof-points.md`, `compliance.md`, `tech-spec.md`, content plan Hub 7, keyword map §8.
- `gate-reports.md`, `fact-sheet.md` written. Primary-source check of the third-party figures by a research
  subagent → `sources-problem-block.md`.
- Primary-source check done (`sources-problem-block.md`): FDA "not standardized" verbatim but only one of FDA's
  three reasons; DXA/MRI "expensive" correct but joined from two sections ("representative sample", "DXA or a
  suitable alternative"); "calibrated scale" not in the guidance; 30-45% attrition correct (Khera 2016, five older
  drugs) but not linked to visits, STEP 1 94.3% completed; BELIEVE 92.8 / 71.8 superseded by Nature Medicine 2026
  (92.3 / 71.1, DXA, phase 2); DHT guidance final Dec 2023 ("fit-for-purpose"); ICH E6(R3) adopted Jan 2025.
  Usable pain for the between-visits angle: home weight accepted with V&V (FDA DHT §IV.D.2), waist a secondary
  endpoint (EMA 2016), self-measured waist overestimated by 5.98 cm (Contardo Ayala 2014, n = 622).
- Blind judges round 1 (fresh subagents, one per draft): A (Nika v3) 48, B (Nika v2) 52, C (Asselya v4) 46.
  Hard fails: A and B unsourced iOS 15 / "2 cm" + placeholders; C placeholder + no "not a medical device".
  Lowest: sales argument (A, C), claims discipline (B). JSONs `judge-round-1-*.json`.
- Review for Nika in Russian: `review-2026-10-28-nika-ru.md` (base = B + Asselya's edits, new problem block in
  EN, structure to 1,100-1,600 words, 5 FAQ). Not sent: waits for Vadim's go and his calls on the hero buyer
  (DCT platform vs sponsor) and on rewriting `fx-clinical-trials.md`.
- 2026-10-28, Vadim's answers: «1. для платформ 2. ні 3. так». Hero for DCT platforms; `fx-clinical-trials.md`
  stays as is; send the review and commit. Review, `gate-reports.md` and the landing-map row updated.
- 2026-10-28, sent on Vadim's «відправ»: Russian reply in Nika's thread (ts 1793184940.493989, mentions Nika and
  Asselya) plus `review-2026-10-28-nika-ru.md` (F0CCSBV4Y6A) and `sources-problem-block.md` (F0CCU583V3L) as files.
- 2026-10-28, correction after sending: the wellness source check found Dekkers 2008 (self-measured waist +1.1 cm,
  1,298 employees). Card 2 of the problem block relied on one study (Contardo Ayala, +5.98 cm); replaced with a
  1-6 cm range, direction varies (Ross 2020, Contardo Ayala 2014, Dekkers 2008). Review and sources file updated;
  the thread still carries the old 5.98 cm card and the summary line.
- 2026-10-28, correction posted in the thread (ts 1793187426.171739): card 2 → "1 to 6 cm", direction varies.

## 2026-11-05: round 2, Nika's v3 of 2026-11-03 (Vadim: «подивись канал в слаці по маркетингу. Ніка там скинула 2 лендінга на затвердження»)

- Source: #marketing (C0C0TBSM90E), top-level post ts 1793706421.008019, 2026-11-03 11:47 UTC, Nika (U0BSD11QFFX):
  updated version, "if all edits are in place, let's pass it to design"; one question: keep the review's H1 "FitXpress
  for DCT platforms: …" which says nothing about the industry? The file already carries her H1 "FitXpress for clinical
  trials: add remote body measurements to the participant app". File `fitxpress-clinical-trials-landing-v3.html`
  (F0CEH6N6Z9P) → `nika-v3b-2026-11-03.html` (+ `.txt`). No thread replies as of 11-05.
- Checks: review §3 items done (React Native, offline, webhooks, iOS, 2 cm, gender, blinding, audit-ready, pre-check,
  placeholders gone; GDPR, MDR, FDA, accuracy population + NDA canon; title 55 / description 144; 5 FAQ as H3; price line
  with no integration fee; problem block from the review). Detector `--channel page`: no hard bans.
- Left: form still `f227f5ce` (/contact-us/; shared FX | LP | Demo = `11acb23a-…`, public JSON has `fx_vertical`);
  "No personal identifiers are processed on the 3DLOOK side" (retired by compliance.md); "96 to 97%" / "1.5 to 2.0 cm"
  (house format hyphens); logo caption tail after "since 2016"; ~1,990 visible words (budget 1,100-1,600).
  Nika's "150-205 cm" note is stale: 150-220 confirmed 2026-09-02.
- `fact-sheet-2026-11-05.md` written. Blind judge round 2: **59** (round 1 B 52), no hard fails, lowest sales argument;
  `judge-round-2-nika-v3b.json`. Judge's one fix (delete the white-label integration block) not taken as is: for the
  platform buyer it is the main block, so merge it into How it works instead.
- Vadim 11-05: new /pricing/ (redesign + requests) goes live within days. The CT page names no unit, so no change.
- 2026-11-05, sent on Vadim's «відправ і коміт та пуш»: Russian reply (ts 1793872584.645639) in the original thread
  1793092031.104189. Nika's 11-03 post was a reply there, broadcast to the channel. Five fixes (form `11acb23a`,
  personal-identifiers line, 96-97% format, caption ends at "since 2016", merge white-label into How it works to cut
  length), her H1 kept, minor items listed.

## 2026-12-18: round 3, Kristina's design (Vadim: «крістіна скинула дизайн лендоса. подивись детально чи все ок»)

- Source: Kristina's DM to Vadim (ts 1797597420.382209), Figma `nSO7lnnQqCaTRokR841Ew1` section 5983:5650
  (1440 5983:9974, 1920 6017:6371, iPad 6021:6670, iPhone 6030:6689). She reworked Slava's layout and made the
  adaptives; next step is the developers. The text was compared with `nika-v3b-2026-11-03.txt` plus the 11-05 fixes.
- Verdict: the visuals and adaptives are good; the page is not ready for the developers. Of the 5 round-2 fixes,
  only `96-97%` was applied. Full list: `design-review-2026-12-18-kristina.md`.
- Sent to Kristina on Vadim's «4 6 7 відправ Крістіні щоб вона внесла»: three DMs (ts 1797600205.914629,
  1797600207.731479, 1797600209.513179) covering:
  - the «The Scan Record» header (copied from connected fitness) and its replacement text;
  - the FAQ answers (all 5 are placeholders; v3b answers given, Q1 with the canonical FDA sentence);
  - the 3-phone mock (impossible fat maths, typos, hidden disclaimer) with new values.
- Not sent yet, awaiting Vadim:
  - the «No personal identifiers» line;
  - «$1,000» without «From»;
  - «45 sec»;
  - the Encryption card;
  - 3 iPhone bugs;
  - the HIPAA COMPLIANT footer badge;
  - the Pilot image;
  - the format/wording items;
  - the form notes (`fx_vertical` has no clinical trials option).

## 2026-12-28: live check (Vadim: «тут разраби. подивись все детально», the devs' Telegram: the page is on prod)

- Live at https://3dlook.ai/fitxpress/for-clinical-trials/ since 14:01 UTC (WP 45889, parent 36425, theme template
  page-obesity.php). Captured `published-live-2026-12-28.md`; review `review-2026-12-28-live.md`.
- OK: indexable, canonical, sitemap, title = keyword map, form 11acb23a, `fx_vertical` clinical_trials in HubSpot and
  GTM v240, the 12-18 Scan Record header and the v3b FAQ answers are in.
- Still open: the «No personal identifiers» line, the Encryption card, the 3-phone image (unchanged since 12-18; new
  values proposed: 35% / 29.5% / 27%), «45 sec» without «Under», «$1,000» without «From», «1.5 to 2.0 cm»,
  «the deciding property», the logo caption tail.
- Sent to Vadim's Slack self-DM on «також бажано виправити та обовʼязково напиши детально і теж мені в слак»
  (ts 1798469621.756249, Slack split it, second part .773649). Not forwarded to the devs by us.
- Relink debt added to landing-map: the hub article's «FitXpress» link goes to the homepage.
