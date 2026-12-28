# Log: wellness landing

## 2026-10-28: page-builder review of three drafts (Vadim: «давай теперь все тоже по велнесу», after the clinical trials review)

- Source: Slack #marketing (C0C0TBSM90E), thread 1793092164.544279, 2026-10-27 09:09 UTC. Nika: "next page on the
  list was WELLNESS PLATFORMS", overlaps the fitness landing, the difference between the two ICPs is unclear. File
  `fitxpress-wellness-platforms.html` (F0CCK9BV2G4) → `nika-v1-2026-10-27.html`.
- 09:13 UTC: Vadim posted the wellness rewards article link. 09:24 UTC: Nika, "Updated version":
  `fitxpress-wellness-rewards.html` (F0CCDPARTV4) → `nika-v2-2026-10-27.html`.
- 15:42 UTC: Asselya, same approach as on clinical trials: repositioned on remote biometric screening for employee
  wellness programs, rewards as one use case, "use v3 as the new working version". `fitxpress-wellness-programs-v3.html`
  (F0CCP2LGC04) → `asselya-v3-2026-10-27.html`.
- Text extracts: the `.txt` files beside each HTML.
- Checks run: kit word count, FAQ, you/your, Yoast, schema, detector `--channel page`, form id, links, hero at 1280×800
  and layout at 375 px (v2, v3), live hub titles, fact check against `proof-points.md`, `accuracy-formulations.md`,
  `compliance.md`, `tech-spec.md`, use-case file, content plan Hub 5, keyword map §6, landing-map rule 7.
- `gate-reports.md`, `fact-sheet.md` written. Primary-source check of B's statistics by a research subagent →
  `sources-problem-block.md`. Blind judges on A and C launched first (no third-party figures), B after the check.
- Primary-source check done (`sources-problem-block.md`): CDC 40% = population prevalence gap and argues against
  entered height/weight → drop; KFF 2025 43% (200+ workers, offer screening) correct, "HR workload" not in source; KFF
  62% = incentives for completing, only 14% reward results; Gallup 78% = remote-capable only (May 2026); KFF 2025:
  50% of large firms with screening already allow remote completion; KFF defines screening as an in-person exam;
  Dekkers 2008: self-reported BMI −0.7, waist +1.1 cm; EEOC 30% limit vacated from 2019, no new rule.
- Blind judges round 1: A (Nika v1) 43, B (Nika v2) 41, C (Asselya v3) 46. Hard fails: A and B unsourced iOS 15 /
  "2 cm" / gender inputs (A also "4 to 12 weeks") + placeholders, B a punch triad; C none. Lowest: search (A), claims
  (B), sales argument (C). JSONs `judge-round-1-*.json`.
- Review for Nika in Russian: `review-2026-10-28-nika-ru.md`. Base = C on the approved URL and angle; from B: reward
  threshold above scan-to-scan variation, fraud block, pilot measures; A is the fitness buyer. New problem block in EN.
  Not sent yet: waits for Vadim's go.
- Side effect: Dekkers 2008 corrected the clinical trials problem card (5.98 cm → 1-6 cm range), see that log.
- 2026-10-28, sent on Vadim's «так відправ обидва»: Russian reply in Nika's thread (ts 1793187403.118109, mentions Nika
  and Asselya) plus `review-2026-10-28-nika-ru.md` (F0CCD915P9V) and `sources-problem-block.md` (F0CDP1PT524).

## 2026-11-05: round 2, Nika's v4 of 2026-11-03 (same request as clinical trials)

- Source: #marketing (C0C0TBSM90E), top-level post ts 1793707093.599559, 2026-11-03 11:58 UTC, Nika (U0BSD11QFFX):
  "rewrote the page per the edits, please have a look". File `fitxpress-wellness-programs-v4.html` (F0CEH9APUDP) →
  `nika-v4-2026-11-03.html` (+ `.txt`). No thread replies as of 11-05.
- Checks: review structure applied (H1, title 58, description 150, problem block, "what it changes" lines in scope,
  one line per audience, 3 steps with FitXpress / your platform, reward threshold above scan-to-scan variation,
  integrity block, pilot with 4 measures and a comparison group, 5 FAQ as H3, 100+ clients since 2016, photo and
  accuracy canon, Smart Scales without beta, Service audience + areaServed). ~1,520 visible words. Detector: no hard bans.
- Left: form `f227f5ce` → `11acb23a-…`; camera-only / no gallery upload and "standing capture flow" not in tech-spec
  (voice prompts are, fitness final wording); three "so + benefit"; data block not canonical (encryption line, no hosting,
  no privacy contact); "weight-source verification" overstates Smart Scales (estimate + mismatch flag).
- Pricing: page says requests. Vadim 11-05: new /pricing/ (redesign + requests) goes live within days, so keep requests
  and publish together.
- `fact-sheet-2026-11-05.md` written. Blind judge round 2: **57** (round 1 C 46), no hard fails, lowest sales argument;
  `judge-round-2-nika-v4.json`.
- 2026-11-05, sent on Vadim's «відправ і коміт та пуш»: Russian reply (ts 1793872585.773159) in the original thread
  1793092164.544279 (Nika's 11-03 post was a broadcast reply there). Five fixes (form `11acb23a`, gallery / standing to
  confirm or cut, three "so", canonical data lines, Smart Scales wording), requests kept for the new /pricing/.

## 2026-12-28: live check (same request as clinical trials)

- Live at https://3dlook.ai/fitxpress/for-wellness-programs/ since 14:10 UTC (WP 45893, parent 36425, theme template
  page-remote-screening.php; /for-wellness-programs/ 301s here). Captured `published-live-2026-12-28.md`; review
  `review-2026-12-28-live.md`.
- OK: indexable, canonical, sitemap, title = keyword map, form 11acb23a, `fx_vertical` wellness, prices = /pricing/,
  accuracy in canon format.
- Still open: the Encryption card, «Weight-source verification is available through Smart Scales» (the 11-05 fix),
  «45 sec» without «Under».
- Sent to Vadim's Slack self-DM with the clinical trials list (ts 1798469621.756249 + .773649).
- Relink debt added to landing-map: 3 articles (biometric screening, wellness apps, the wellness hub).
