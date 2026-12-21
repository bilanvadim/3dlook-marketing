---
slug: how-to-measure-body-composition
workspace: body-composition-testing-hub-refresh
product: fitxpress
primary_keyword: body composition test
primary_keyword_volume: "2,700 (Ahrefs US, 2026-12-18)"
primary_keyword_kd: 13
hub: "Hub 9, Body Composition & Measurement (Main hub)"
cluster: "Main hub"
intent: TOFU (Hub / educational)
action_type: refresh-expand-in-place
priority: P1
target_words: 2450
target_words_note: "raised from 2300 on 2026-12-21 for the external review (table column, FAQ 5, FitXpress section); reviewer rated the length acceptable"
h1: "Body Composition Testing: DXA (DEXA), BIA, 3D Scanning, Tape and Calipers Compared"
meta_title: "Body Composition Testing: DEXA, BIA, 3D Scans, Calipers"
meta_description: "Compare body composition test methods: DXA (DEXA), BIA, air displacement, skinfold calipers, tape and 3D scanning. What each estimates and when it fits."
live_url: https://3dlook.ai/content-hub/how-to-measure-body-composition/
author: "Asselya Sekerova (decision 2026-12-21: replaces the live byline Oleksii Kaplanskyi; project default author)"
audit: plan-audit.md
status: approved
approved_by: auto-pipeline (no-checkpoint mode, 2026-09-21); gate override by Asselya's request 2026-12-18
created: 2026-12-18
---

# SEO Plan: how-to-measure-body-composition (refresh into the methods hub)

**Republish at the existing URL. Slug unchanged, no redirect, no net-new page.** The live page
("How to Measure Body Composition", Jul 2025) is rewritten in full: its method list survives as an
argument, no sentence is pasted. Decisions, rejected options and open items: `plan-audit.md`.

## Content Strategy Fit (Phase 0)

- **Row (DXA in our text):** Hub 9 Main hub, "Body Composition Testing: DEXA, BIA, 3D Scanning, Tape and Calipers
  Compared", Refresh / expand into hub, P1. Gate overridden by Asselya's request (project workflow).
- **Owned intent:** how body composition is tested, method by method; what each method estimates,
  what changes a reading, and which method fits a one-off reference, repeat tracking or testing at
  scale. Plus two merged sections: body composition in GLP-1 programs and after bariatric surgery.
- **Reader:** people comparing tests, and fitness, wellness and health program teams choosing a
  method. Educational register; `you` sparingly in practical tips; name the program when it acts.
- **Guardrails:** do not rebuild `body-scanning-technology-comparison` (2-photo vs video vs hardware
  for business): 3D scanning is one method row here, one link out. Accuracy is never answered here:
  link `mobile-body-scanning-accuracy`, no figure about body fat. BIA, DXA, smart-scale and body fat
  % pages each get one link and no repeat. No named competitors or scale brands. "FitXpress is not
  a medical device." once (scope note). Hub 9 rule: FitXpress API block in the first 30%.
- **Links:** up → `ai-body-data-health-hub` (S14) · sideways → DXA comparison (S4), BIA scan (S5),
  tape technique (S8), body fat % levels (S2), lean mass (S3), scanning-technology comparison (S9),
  smart scale (FAQ), GLP-1 hub (S12), GLP-1 tools list (S12), bariatric hub (S13) · down → landing
  `/fitxpress/for-connected-and-digital-fitness/` (FitXpress block at ~12%, S9, Next steps) ·
  trust → accuracy framework (S9, FAQ 1).
- **Demo button:** `https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/#form` (closing CTA only).

## Keyword Analysis

Ahrefs API v3, US, 2026-12-18 (817 units). Pool: `workspace/seo/_keywords/2026-12-18-body-composition-testing-hub-refresh.yaml`.

- **Primary:** `body composition test` 2,700 / KD 13 (row said KD 22; live pull 13). H1 ("Body
  Composition Testing" contains the phrase) and the short-answer H2 and the comparison H2.
- **Secondary:** `body composition analysis` 1,700 / 22 (S3 H2) · `body composition testing` 350 / 7
  (H1) · `how to measure body composition` 350 / 36 (URL phrase; S11 H2) · DXA H2 (S4) targets
  `dexa scan body composition` 500 / 14 · `hydrostatic weighing` 2,600 / 15 and `bod pod vs dexa` 300 / 0
  (S6) · `body fat calipers` 250 / 4 (S7) · `most accurate body fat test` 150 / 20 and `best way to
  measure body fat` 600 / 35 (FAQ 1) · `bia vs dexa` 90 / 3 (S5 sentence).
- **Not targeted:** `how to measure body fat` 33,000 (parent topic body fat percentage, owned by the
  body fat page and the planned calculator; natural mention once), `body composition test near me`
  (local), branded `inbody vs dexa`.
- **AEO:** live pull unavailable (no `marketing.aeo.read`). Fallback prompt "What are the best
  alternatives to DEXA scans for tracking body composition remotely?" (DXA; 7% visibility, 2026-11-28)
  is answered in S8 and S10 answer-first paragraphs. Hypothesis until a VPS pull.

## Outline

Target 2,300 prose words (band 1,955-2,645).

### Section 1. Intro + scope note (~150)
Two readings of the same person from two methods can disagree. Reframe: which method fits the job
(one-off reference, repeat tracking, testing many people). Bold "Scope note." paragraph: educational,
every body composition result is an estimate, not a diagnosis, FitXpress is not a medical device, accuracy link.
Claims: BCT-001, FXS-MEDICAL.

### Section 2. Body composition testing: the short answer (~200)
H2 with primary keyword. One answer sentence, then one bullet per method (DXA, BIA, air
displacement / underwater weighing, skinfold calipers, tape, 3D scanning) with what it estimates.
Close: for tracking, one method used the same way each time, with readings that repeat closely enough for a real change to show. Then the FitXpress API block (Hub 9):
image linking the landing, caption line verbatim, "Book a demo" to the landing (not #form). One
sentence before it with the down link, anchor "body composition tracking for fitness apps".
Link body fat % levels and lean mass once.

### Section 3. What a body composition analysis measures (~170)
H2 "What does a body composition analysis measure?". Compartment models (BCT-002); all methods
indirect, no universal gold standard (BCT-001). Fat mass, fat-free mass, lean mass, bone.

### Section 4. DXA (DEXA) scan body composition (~220)
H2 "How a DXA (DEXA) scan estimates body composition". Expand DXA and BIA at first use in the
body if not earlier. BCT-003. Link `ai-body-scanners-vs-dexa-scans`.

### Section 5. BIA (~200)
H2 "Bioelectrical impedance (BIA): scales and handheld devices". BCT-004, BCT-005. Link `bia-scan`.

### Section 6. Air displacement and underwater weighing (~150)
BCT-006. Bod Pod named once.

### Section 7. Skinfold calipers (~170)
BCT-007. Sum of skinfolds position.

### Section 8. Tape measurements and the US Navy method (~190)
BCT-008, BCT-009. Link `how-to-take-your-body-measurements-at-home`.

### Section 9. 3D body scanning (~260)
Booth and phone; BCT-010. Where FitXpress fits: FXS-SPEED, FXS-OUTPUTS, BCT-012, accuracy link,
down link (contextual), one link to `body-scanning-technology-comparison`.

### Section 10. Body composition test methods compared (~150 + table)
H2 with primary keyword. Table: method · what it estimates · where it runs · what changes a reading.
No accuracy column.

### Section 11. How to measure body composition over time (~170)
Same method, same conditions, separate trend lines; choose by job. Answer-first for the AEO prompt.

### Section 12. Body composition in GLP-1 programs (~160)
BCT-011 (exploratory abstract). Why weight alone hides composition change. Link GLP-1 hub.

### Section 13. Body composition after bariatric surgery (~120)
Qualitative; link bariatric hub. No figures.

### Section 14. What FitXpress does not do (~110)
FXS-SCOPE, BCT-013. Up link to the Main Health hub.

### Section 15. FAQ (~260)
Most accurate test (BCT-001, link DXA page, accuracy link) · smart scales (BCT-004, link
`body-composition-scale`) · how often to test (no numbers) · is a 3D scan the same as DXA (BCT-013).

### Section 16. Next steps (~60)
Soft line + demo link (#form). Italic disclaimer.

## Writer rules

- Claim markers on every paragraph with a figure or a four-digit year.
- DXA in our text; "DXA (also written DEXA)" at first body use. No "gold standard" as our claim.
- No accuracy figures near body composition. No competitor or scale brands (Bod Pod once).
- US spelling, no em dashes, sentences under 16 words on average.
