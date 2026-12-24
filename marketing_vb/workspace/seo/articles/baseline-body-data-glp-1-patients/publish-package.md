---
slug: baseline-body-data-glp-1-patients
product: fitxpress
status: ready_for_review
created: 2026-12-24
generated_by: scripts/article_package.py (mechanics) + seo-publisher meta.md (judgment)
source_final: "final.md (2581 prose words, lint FAIL)"
word_count: 2581
stop_rule: STOP  # 2 ❌ суммарно (порог 2)
---

# Publish Package — baseline-body-data-glp-1-patients

## Meta

**Title:** Baseline Body Data for GLP-1 Patients: A Clinic Protocol (56/60 chars)
**Description:** Set a baseline protocol for GLP-1 patients: when to measure, which method and source to use, how to capture at home or in clinic, and what counts as complete. (158/160 chars)
**Slug:** `baseline-body-data-glp-1-patients`
**Category:** GLP-1

⚠️ Механические замечания к мете:
- keyword в description ×0 (норма 1)

## Механический чек-лист (17/19, считал скрипт)

- [✗] **lint_verdict** — article_lint: FAIL (FAIL только из документированного M1-титульного кейса, gate_m1_note во frontmatter)
- [✗] **detector_clean** — ai_density 1.02/1000, hard_fails [{'category': 'punch_triads', 'count': 1, 'hits': [{'marker': 'Measured, self-reported, calculated', 'line': 35, 'example': ''}]}], house_rules []
- [x] **keyword_h1** — «baseline body data for GLP-1 patients» в H1: «How Weight-Loss Clinics Can Standardize Baseline Body Data for GLP-1 Patients»
- [x] **keyword_h2** — keyword в 1 H2 (норма 1-2)
- [x] **claims_traceable** — claims_used: ['BBD-INPUTS', 'BBD-RANGES', 'EXT-ADVISORY', 'EXT-SELFREPORT', 'EXT-STEP4', 'EXT-WAIST', 'FIT-BODY-PROGRESS', 'FIT-CAPTURE', 'FIT-EVIDENCE-LIMIT', 'FIT-OUTPUTS-NOTE', 'FIT-PLAN', 'FIT-RTPV', 'FXS-ACCURACY', 'FXS-DELIVERY', 'FXS-HIPAA', 'FXS-IDS', 'FXS-LIFECYCLE', 'FXS-MEDICAL', 'FXS-OUTPUTS', 'FXS-PHOTOS', 'FXS-POPULATION', 'FXS-REPEAT', 'FXS-SCOPE', 'FXS-SPEED', 'PPS-HEIGHT']
- [x] **no_banned_claims** — banned claims + superseded figures gates
- [x] **word_count** — 2581 слов против target 2400 (полоса линтера ±15%; жёсткие ±10% = ok)
- [x] **links_4_directions** — направления: {'up': 1, 'sideways': 6, 'down': 1, 'trust': 3}; обязательные по паку: ['up', 'sideways', 'down', 'trust']
- [x] **medical_framing** — «FitXpress is not a medical device.» ×1; «positioned as» ×0
- [x] **no_named_entities** — клиенты/конкуренты: нет
- [x] **no_stale_urls** — устаревшие URL: нет
- [x] **links_live** — 16 ссылок, ❌ 0, ⚠️ 2; ⚠️ https://www150.statcan.gc.ca/n1/pub/82-003-x/2012003/article/11707-eng.htm → 403 (бот-защита, проверить глазами) · https://www150.statcan.gc.ca/pub/82-003-x/2008002/article/10569-eng.htm → 403 (бот-защита, проверить глазами)
- [x] **accuracy_discipline** — {'accuracy_figures_present': True, 'links_to_framework': True}
- [x] **m1_abbreviations** — gate 8 (M1) — известный титульный кейс (H1, gate_m1_note), прецедент 2026-09-19; в open items дайджеста
- [x] **sentence_length** — mean 13.3
- [x] **cta_placement** — ссылки на лендинг на [17.0, 18.4, 96.8]% тела; ранний ≤30%: да; финальный в последней H2: да (blog-style-guide §5, два CTA)
- [x] **faq_present** — FAQ: 4 вопросов
- [x] **boundary_section** — «does not do»-секция: False; scope note сверху: True
- [x] **scope_note_early** — курсивная scope note в первых строках

## Суждение seo-publisher — 8/8 judgment-пунктов ok (meta.md, verbatim без frontmatter)

## Judgment checklist

- [x] intro_hook: two patients with two different kinds of "starting weight", then one sourced figure.
- [x] cta_type: two CTAs. Early evaluation CTA after the short answer, demo CTA in Next steps.
- [x] landing_link: /fitxpress/for-glp-1-programs/, anchor "body composition tracking for GLP-1 programs", about 18% into the text.
- [x] anchors_sources: four external sources, linked on their names. No vendor blogs.
- [x] cannibalization: eligibility, surgical intake, record fields, and market context are one link each.
- [x] distinct_intent: how to standardize the first capture.
- [x] vertical_boundary: clinic operations only. No dosing, eligibility, or treatment advice.
- [x] terminology_actors: clinic, patient, staff, clinical lead. BMI and BMR are calculated metrics; body composition values are estimates.

## Claims and sources

Each source was opened by web fetch on 2026-12-24.

- **Self-reported weight.** Women under-reported by 2.5 kg and men by 1.8 kg on average. Statistics Canada, 2005 survey, 4,567 respondents.
- **Late baseline.** Mean loss of 10.6% during the 20-week run-in among the 803 randomized participants. STEP 4, JAMA 2021. Adults without diabetes.
- **Waist protocols.** NIH values higher than WHO by 2.2 cm in women and 0.8 cm in men. Statistics Canada, 2009 to 2011 survey. These are the adult averages; the full sample was 6,306 people aged 3 to 79.
- **Baseline exam.** Muscle strength, function, and body composition assessment. Joint advisory, 2025. The advisory says "consider" for muscle mass measurement, and the article keeps that strength.
- **FitXpress figures.** Accuracy, repeatability, and population ranges match the live accuracy framework page. Canon sentences are copied from the approved progress photos and weight-loss articles.

## Meta variants

- **Title 2:** Standardizing Baseline Body Data for GLP-1 Patients
- **Description 2:** A GLP-1 baseline is only useful if every patient is measured the same way. Five decisions for clinics: timing, method, source, conditions, and acceptance.

## Open items

1. **Repo gates.** Done 2026-12-24 at packaging: context pack, claim markers, keyword file, lint and checklist. Results are in publish-package.md. The plan had no word target; 2,400 was set at packaging, after the text was written.
2. **Clinic capture, for product.** Version 2 names staff-assisted capture only as a fallback. The live capture quality FAQ lists assisted capture as a fallback only. Settled from the live pages on 2026-12-24: no page describes it as a routine clinic flow, and the wording stays.
3. **Scan inputs.** Height and gender are required, weight and age are optional (API documentation, read by Asselya). The live privacy FAQ confirms gender, height, and optional weight, and says that weight is used to produce body composition outputs. Two live pages still differ: the GLP-1 record article lists gender, height, and optional weight, and the capture quality FAQ lists height, weight, age, and sex.
4. **Example rules.** The table and the acceptance check are operational suggestions with no external source. A clinician may want to read them.
5. **BMI verification landing.** Its live headings use wording that our current rules ban. The link follows the landing map rule.
6. **AEO:** unavailable, the HubSpot connector lacks marketing.aeo.read.
7. **After publishing:** link here from the GLP-1 record article ("standardizing that first capture is its own piece of work"), the GLP-1 hub, and the tools article.
8. **Links.** Checked from our server on 2026-12-24: no broken links. The two Statistics Canada pages refuse automated requests (403) and need one click in a browser. The #form anchor is on the live landing, and Asselya tested the form.
9. **Review, 2026-12-24.** Six text edits are proposed in proposed-edits-2026-12-24.md; Asselya decides. final.md keeps her text, and final-with-proposed-edits.md has all six applied. Until edit 1 or another wording is in, the detector fails one sentence and the package shows STOP. All four external sources were checked against PubMed and Europe PMC records: the figures match.

## Image and alt-text suggestions

1. Cover, under the first H2. Alt: "Phone, tape measure, and scale beside a baseline record card for GLP-1 patient intake"
2. Image 1, after the table in "Choose one method and one source for each data point". Alt: "Torso diagram of two waist tape positions: WHO at the midpoint between rib and hip bone, NIH at the top of the hip bone"

## article_lint.py, verbatim

```
workspace/seo/articles/baseline-body-data-glp-1-patients/final.md
mode: article

[FAIL] hard bans (detect-ai-tells)
         hard fail: punch_triads x1  e.g. 'Measured, self-reported, calculated'
         . detector_words: 2936
         . ai_density: 1.02
         . verdict: HARD FAILS (1)
         . rhythm_variation: 0.42
[ok  ] prose length
         prose words 2581 vs target 2400 (band 2040-2760)
         . prose_words: 2581
         . target: 2400
[ok  ] claim traceability
         . claims_used: ['BBD-INPUTS', 'BBD-RANGES', 'EXT-ADVISORY', 'EXT-SELFREPORT', 'EXT-STEP4', 'EXT-WAIST', 'FIT-BODY-PROGRESS', 'FIT-CAPTURE', 'FIT-EVIDENCE-LIMIT', 'FIT-OUTPUTS-NOTE', 'FIT-PLAN', 'FIT-RTPV', 'FXS-ACCURACY', 'FXS-DELIVERY', 'FXS-HIPAA', 'FXS-IDS', 'FXS-LIFECYCLE', 'FXS-MEDICAL', 'FXS-OUTPUTS', 'FXS-PHOTOS', 'FXS-POPULATION', 'FXS-REPEAT', 'FXS-SCOPE', 'FXS-SPEED', 'PPS-HEIGHT']
         . claims_known: 25
[ok  ] banned claims
[ok  ] superseded figures
[ok  ] internal links
         . links_total: 15
         . links_distinct: 12
         . asset_urls: 0
         . directions: {'up': 1, 'sideways': 6, 'down': 1, 'trust': 3}
[ok  ] keyword placement
         . keyword: baseline body data for GLP-1 patients
         . occurrences: 2
         . h2_count: 10
         . in_first_paragraph: False
[FAIL] abbreviations (M1)
         line 2: GLP-1 used before being expanded as 'glucagon-like peptide-1' (guardrail M1)
[ok  ] accuracy discipline
         . accuracy_figures_present: True
         . links_to_framework: True
[ok  ] sentence length
         . limits: article (mean <= 16, <= 6% over 25, <= 1 over 35)
         . sentences: 167
         . mean_words: 13.3
         . p90_words: 21
         . over_25: 2 (1.2%)
         . over_35: 0
         . near_duplicate_pairs: none
         . repeated_phrases: ['the first dose x8', 'glp 1 patient x3', 'for glp 1 x3']

VERDICT: FAIL  (2 gate(s) failed)
```

## detect-ai-tells.py, verbatim (--summary)

```
SEO / blog article · en · 2936 words
AI density: 1.02/1000 (budget 6.0) -> low
VERDICT: HARD FAILS (1) — fix every hard_fails entry and the house-rule violations; the rest of the draft is sound (density 1.0/1000 (budget 6.0)).

HARD FAILS:
  [punch_triads] x1: 'Measured, self-reported, calculated' (L35)

TOP SOFT MARKERS:
  2x 'serve as' (L41)
```

## Article

Текст НЕ дублируется в пакете: единственный источник — `final.md` (2581 prose words) рядом с этим файлом.
