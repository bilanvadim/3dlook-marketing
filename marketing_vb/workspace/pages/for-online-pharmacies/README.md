---
product: fitxpress
type: handoff-readme
vertical: online-pharmacies
status: gate-not-taken, Asel's 12-04 review applied 2026-12-08 (round 6)
date: 2026-11-23 (edited 2026-12-08)
---

# FitXpress for online pharmacies: handoff

> **2026-12-17: ten blocks.** Business case block added after the comparison (Asel's prototype, kept as an example by Vadim, closes
> with the pilot). Round 8 scored her version 64/85 with a hard fail on the assumed inputs; the edits after it are unscored, and the
> screenshots here still show round 7. Version 2 sent to Asel 2026-12-17. Publishing requires Vadim's explicit decision.

> **2026-12-08, round 7: 70/85, no hard fails, weakest Sales argument (round 6: 67, round 5: 71). Publishing requires
> Vadim's explicit decision.** Asel's 2026-12-04 review: items 1, 2, 4-7 in ed902559; item 3 as Vadim's middle option,
> nine blocks (For patients as a row in How it works, the comparison its own block, the problem block with one job),
> replacing the eight-block 20f81f68. Judge-flagged fixes: "during" an online consultation dropped, no reference added
> to the 3.5% figure (canon has none, open item 1b), BMI unexpanded per house rule. Details: `log.md`, `gate-reports.md`.

> **Gate not taken: 71/85 in round 5 (2026-12-03); earlier 73, 71, 75, 70; weakest axis Search and AI visibility; no
> hard fails. Publishing requires Vadim's explicit decision.** Round 5 scored the page after Vadim's second set of
> 2026-12-03 decisions: two arguments (standardized photos for faster review, then the weight check), weight figure
> back, Admin Panel on every plan, two integration options (`open-items.md` §0b). After round 5, unscored: three
> time-saving lines hedged ("can cut", "can be quicker", meta without "faster"), a claims-discipline correction.
> After round 3, at Vadim's request (2026-11-23), the scan-record block was moved before How it works (value before
> mechanics; this matches round 1's one_fix), and the scan was added as an option during or straight after an online
> consultation. Neither change was re-scored.

A UK-led use-case landing for online pharmacies and digital prescribers that supply weight-loss medication. Angle
(approved by Vadim 2026-11-09): a weight estimate from photos taken live in the order flow, checked by the prescriber
before supplying, with a dated record the pharmacy keeps. Built on the live fitness landing's template, with one
departure Vadim asked for on 2026-11-23 (the scan record before How it works), and kept clear of the BMI verification feature page, the compliance guide and the GLP-1 landing
(non-competition matrix in `gate-reports.md`).

## What is in the box

| File | What it is |
|---|---|
| `page.md` | The copy, block by block, with Yoast fields, visual markers and the JSON-LD. Source of truth for the copy |
| `page.html` | Self-contained prototype of the same copy in the fitness template (CSS from `page-final-2026-10-07.html`, classes namespaced `.fx-op-*`). Open with a double click |
| `wordpress-notes.md` | Yoast fields, schema block, FAQ markup, form embed and anchors, breadcrumb, 301 plan, analytics |
| `TODO.md` | Everything unfinished, blockers first |
| `open-items.md` | Every bent guardrail and every claim waiting for Vadim, product, Whitney, Asel or Katerina |
| `fact-sheet.md` | The source behind every number and named fact, and what was measured versus not |
| `gate-reports.md` | Intake, G-I, G-A, the Phase 3 build record, the non-competition matrix, every judge round and the fixes after it |
| `judge-round-1.json` … `judge-round-6.json` | The blind-judge rounds, verbatim |
| `screenshot-1280.png`, `screenshot-768.png`, `screenshot-375.png` | Full-page renders of the current prototype |
| `log.md` | What was done, when and why |

No `assets/` folder: the page uses no new images. Client logos load from the live theme folder
(`/wp-content/themes/3dlook/assets/img/bmi-evidence/trusted/`), and the hero mock is HTML, captioned "Illustrative
example".

## Page structure (round 7, 2026-12-08: nine blocks, Vadim's middle option on Asel's item 3; two arguments, standardized photos first)

1. Hero: H1 (unchanged, Vadim 2026-12-03), lede with both arguments, "Book a demo", "See what the prescriber receives →",
   strip (2 standardized photos · under 45 sec · order and re-order · no integration fee), order-timeline mock; logo row
2. The problem, one job: GPhC (Great Britain) guidance quoted verbatim with "independently" and its definition, the
   1,307 / 11% figures, a bold one-line takeaway (camera-roll photos reviewed by eye), the bridge to both arguments
   (SDK spelled out), scope sentence, link to the compliance guide
3. What the prescriber receives (`#record`): same evidence to one standard → like-for-like review, the pilot measures
   it; six tiles (standardized photos, weight estimate, mismatch check, calculated BMI, status and timestamps, Admin
   Panel on every plan); full-solution scope line; third-party assurance sentence; boundary sentence; button "See a
   sample record in the demo"
4. How it works: three steps (placement: checkout, re-order or straight after an online consultation · Real-Time Pose
   Validation (RTPV), spelled out and explained here · result per integration option, SDK-only returns no estimate),
   a "For the patient" row of three short points (Asel's item 3), link to the BMI feature page, "Book a demo"
5. Comparison, its own block: FitXpress capture in the order flow vs photos the patient uploads, three rows (anti-fraud
   named once, iOS/Android; web relies on RTPV and live capture), cards under 960 px, Asel's closing line; no button
6. Accuracy and data handling: 3.5% weight figure in the `proof-points.md` wording, tile, "internal validation"
   method sentence, population limitation, full-solution scope line, five data lines, trust-FAQ link, button "Ask for
   the methodology on a demo call"
7. Integration, pilot and pricing: options box (capture SDK only vs full FitXpress solution: what the pharmacy
   receives, where the photos go, weight estimate and BMI, Admin Panel, pricing; cards under 960 px), request and
   support line, three pilot steps, tracking list, "Book a demo"
8. FAQ: four questions (FAQPage schema), related-pages line
9. Form (`#demo`, alias `#form`): shared HubSpot form `FX | LP | Demo`

Visible copy: about 1,780 words in round 7 (comparison and options box counted once; hero mock, logos, form
excluded; round 5: about 1,680, round 6: about 1,750); budget 1,100-1,600, the scorecard deducts above 1,700.
Detector (`detect-ai-tells.py --channel page`): one reserved-word hit, "independently verif" inside the verbatim GPhC
quotation, accepted as an exception (open item 17a); otherwise clean.

## Yoast

| Field | Value |
|---|---|
| SEO title | `Standardized Weight Checks for Online Pharmacies \| FitXpress` (60; 562 px of 600) |
| Meta description | `Weight checks for online pharmacies: FitXpress adds standardized live photos and a weight estimate to each order for the prescriber to review.` (142) |
| Focus keyphrase | `weight checks for online pharmacies` (title and meta description; not in the lede, open item 16d) |
| Canonical | `https://3dlook.ai/for-online-pharmacies/` (self) |
| Breadcrumb | Home → FitXpress for Online Pharmacies |

Both differ from the BMI feature page's and the compliance guide's title and description.

## Tokens

All from `DESIGN.md` through the approved fitness prototype: Satoshi, `#143DFF` single accent, navy `#050F40` bands
with the radial glow, radius 5 / 15 / 20 / 40 px, spacing from the scale, focus ring `#B1BDFF`. Page-specific
additions: a smaller hero H1 size (the H1 is longer than the fitness one), the order-timeline mock, a 3 + 2 tile grid,
and 12 px captions raised from `#808080` to `#666` for contrast (5.74:1).

## Blind judge: three rounds, gate not taken

| Axis | Weight | Round 1 | Round 2 | Round 3 |
|---|---|---|---|---|
| Proof of belonging to the vertical | 15 | 11 | 11 | 12 |
| Claims discipline | 15 | 12 | 12 | 12 |
| Sales argument | 15 | 9 | 11 | 11 |
| Uniqueness against the parent | 10 | 8 | 7 | 7 |
| Conversion | 10 | 8 | 6 | 8 |
| Copy in the buyer's language | 10 | 8 | 7 | 8 |
| Human copy | 10 | 7 | 7 | 7 |
| Search and AI visibility | 10 | 7 | 7 | 7 |
| Place in the site and technical layer | 5 | 3 | 3 | 3 |
| **Total** | **100** | **73** | **71** | **75** |

Where round 3 lost points, in short: the H1 states the product, not the paid-for outcome; the problem block opened
with regulation (fixed after round 3, unscored); the GPhC paraphrase had dropped "independently" (fixed after round 3,
unscored); overlap risk with the BMI feature page and the compliance guide (inherent to the vertical); about 2,500 px
without a button across the accuracy block; US spelling and USD prices on a UK page; brand-phrased FAQ headings;
siblings as a text line; performance, analytics and a keyboard tab-through not verified. Full text in
`judge-round-3.json`.

## What was skipped, in writing

- **Cases and a customer quote** (Kit slots 10 and 11): standing FX waiver, logos only; UK Meds is not named in the
  copy.
- **Sibling-vertical cards** (slot 16): the fitness template has none; two sibling links sit in the body and a
  related-pages line.
- **Block order:** the live fitness order (How it works before the record) was kept through the three judge rounds as
  Vadim's template requirement; after round 3 Vadim asked for the record first (value before mechanics). The live
  fitness page still has the opposite order; the same change could be proposed there.
- **Not measured:** performance, 1440 px, a full keyboard tab-through, validator.schema.org, analytics firing.
- **Not on the page by decision:** Clothing Detector (Q4; clothing
  instruction open for Whitney), MHRA, the CQC by name (the assurance angle is written on the GPhC review's finding), GBP prices (none published), body measurements and composition (GLP-1 and fitness
  territory).
