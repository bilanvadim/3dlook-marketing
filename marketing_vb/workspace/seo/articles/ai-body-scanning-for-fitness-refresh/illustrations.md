# Illustrations: AI Body Scanning for Fitness (refresh), round 2, 2026-12-10

**This brief replaces round 1 (2026-12-08, commit 25c13ce7).** Round 1 files are listed at the end as
superseded. The article is LIVE since 2026-12-10 (`published-live-2026-12-10.md`), so every changed
image has a NEW file name: the WordPress upload script reuses Media Library files by filename stem.

Source of the changes: Asel's review of the live page, DM thread 1796748216.994699, 2026-12-10 15:40.
Sources and build: `../_visual-src-2026-12-08/` (fit-cover, fit-cover-og, fit-journey, fit-journey-mobile,
`warp_waist.py`).

## Files

| # | File | Size | Placement | Alt |
|---|---|---|---|---|
| Cover | `fitness-app-body-scan-baseline-and-check-in-waist-cover.webp` | 1774×1158, 95 KB | Featured image (replaces `ai-body-scanning-fitness-baseline-check-in-cover.webp`) | Two illustrative 3D body figures labeled Baseline, week 0, and Check-in, week 6, with a marker at the waist, which is slightly narrower at the check-in |
| og | `fitness-app-body-scan-baseline-and-check-in-og.jpg` | 1200×630, 85 KB | Yoast → Social → Facebook and X image (og:image / twitter:image). JPG on purpose: LinkedIn does not reliably read WebP og images | same as cover |
| 1 | `fitness-app-body-scan-placements-example-journey.webp` | 1774×1158, 107 KB | Section «Where does a body scan sit in a fitness app's member journey?», after «In every placement…» (replaces `fitness-app-member-journey-body-scan-placements.webp`) | Example member journey with four placements a product team can choose for a body scan: a baseline scan at onboarding, a second scan at a check-in, a coach review of two scans, and a 3D progress view on the Pro plan |
| 1m | `fitness-app-body-scan-placements-example-journey-mobile.webp` | 1080×1920, 121 KB | Same spot, phones only. The site is Gutenberg on the custom `3dlook` theme (no Elementor, no per-device image block): replace the Image block with a Custom HTML block holding `<picture>` with `<source media="(max-width: 600px)">` for this file and the desktop file as `<img>`. Optional: the desktop file alone is still easier to read than round 1 | same as 1 |

Live page on 2026-12-10 (before round 2): featured + og:image =
`/wp-content/uploads/2026/12/ai-body-scanning-fitness-baseline-check-in-cover.webp`
(alt «Two illustrative 3D body figures labeled Baseline, week 0, and Check-in, week 6, with a marker at the waist»),
journey = `/wp-content/uploads/2026/12/fitness-app-member-journey-body-scan-placements.webp`
(alt «Four-step timeline from first scan to check-in, coach review and a premium progress view»). og:image
width 1774, so LinkedIn and X crop it.

## Review decisions (Asel, 2026-12-10)

| # | Item | Verdict | What changed / why |
|---|---|---|---|
| C1 | Cover: the change between the figures is invisible at feed size | applied | Check-in figure's waist narrowed by a row-wise warp of the torso only (`warp_waist.py`, peak 7.5% at the waist line, arms untouched). Waist now 243 px vs 280 px at baseline in source px, about 17 px apart on the cover. No numbers, still reads as a small change, not a before/after |
| C2 | Social crop cuts the disclaimer and the labels | applied | Separate 1200×630 og version; disclaimer and both labels sit ≥40 px inside the 1.91:1 and 2:1 crops |
| C3 | Disclaimer hard to read | applied | 19 → 25 px, #8A9CFF → #ECEFFF |
| C4 | One body type on both figures | pushed back for this cover, noted for the series | Both figures are the same member at week 0 and week 6; a different build would break the image's point. For future covers in the series: vary build and gender |
| J1 | Reads as one fixed sequence | applied | Eyebrow «Member journey · example», sub-line from the article («A product team chooses among four placements»), no 01–04 numbers, no connecting line; card 1 adds «It can also come at the first check-in» |
| J2 | Pro card gets the most visual weight | applied | Same white card as the others + a small «Pro plan» tag |
| J3 | Mobile readability | applied with a change | Larger type and less text on the desktop file (title 46 px, text 30 px). At a 343 px phone column it is still small (checked), so a vertical 1080×1920 version is added for phones |
| J4 | Footer repeats the paragraph above | applied | Footer removed. J5 (Oxford comma) and J6 (footer contrast) are gone with it |
| J7 | Timeline labels («Scan record created / Uses existing records») | kept, moved | Now a chip inside each card: «Creates a scan record» (onboarding, check-in) or «Uses existing records» (coach review, premium) |

## Pre-delivery checklist (Asel's 11 points), per image

| Point | Cover + og | Journey (+ mobile) |
|---|---|---|
| 1 Brief | Cover concept from Version 3 (baseline vs check-in, waist callout, no numbers); phone left out, see round 1 note | «Image 1: member-journey line» from Version 3; now an example, not a fixed line |
| 2 Claims | None | Only article sentences: chooses among four placements; app shows the change; coach checks without a visit; 3D Body Progress tracking and 3D Goal Visualization on the Pro plan |
| 3 Roadmap | No UI | 3D Body Progress / Goal Visualization = Live (pricing page, Pro plan) |
| 4 Data logic | n/a | Scan records created only by scans (onboarding, check-in); review and 3D view reuse them |
| 5 Example data | No values; «Illustrative AI-generated 3D figures, not scans.» | No values |
| 6 Terminology | OK | Product names as on /pricing/ |
| 7 Consistency | Week 0 / Week 6 | Parallel cards: label, title, one sentence, chip on all four |
| 8 Representation | Same person twice on purpose (C4) | No bodies |
| 9 Availability | n/a | Pro plan tag states the tier |
| 10 Text and image agree | Yes | Yes (no repeated footer) |
| 11 Files | 1774×1158 WebP 95 KB; og JPG 1200×630 85 KB; new names | 107 KB / 121 KB; new names |

## Round 1 (2026-12-08), superseded

`ai-body-scanning-fitness-baseline-check-in-cover.webp` (cover + og) and
`fitness-app-member-journey-body-scan-placements.webp`. Both are live on the page as of 2026-12-10 and
should be swapped for the round 2 files. Round 1 notes that still hold: no phone on the cover (a phone
would need a generated app UI or a real FitXpress screen, which breaks «no 3DLOOK interface»); Version 3
typo «changes in body weight» was fixed before publishing (live text says «body measurements»).
