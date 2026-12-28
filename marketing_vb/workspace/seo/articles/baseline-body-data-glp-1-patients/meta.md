---
meta_title: "Baseline Body Data for GLP-1 Patients: A Clinic Protocol"
meta_description: "Set a baseline protocol for GLP-1 patients: when to measure, which method and source to use, how to capture at home or in clinic, and what counts as complete."
url_slug: baseline-body-data-glp-1-patients
category: GLP-1
---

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
9. **Review, 2026-12-24.** Six text edits were proposed in proposed-edits-2026-12-24.md. Asselya accepted all six on 2026-12-28; they are in final.md and in the Google Doc (Version 2). Both Statistics Canada links open in a browser (checked by Asselya). All four external sources were checked against PubMed and Europe PMC records: the figures match. Still open for Product: is "pauses capture until" correct for Real-Time Pose Validation? The live weight-loss article has that wording.

## Image and alt-text suggestions

1. Cover, under the first H2. Alt: "Phone, tape measure, and scale beside a baseline record card for GLP-1 patient intake"
2. Image 1, after the table in "Choose one method and one source for each data point". Alt: "Torso diagram of two waist tape positions: WHO at the midpoint between rib and hip bone, NIH at the top of the hip bone"
