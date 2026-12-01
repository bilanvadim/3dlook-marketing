---
slug: 2026-11-28-biometric-screening-what-it-measures-remote
product: fitxpress
status: published
published_url: https://3dlook.ai/content-hub/what-is-a-biometric-screening/
published_date: 2026-12-01
wp_post_id: 45712
rollback_note: "live 2026-11-29 (post 45713) and 2026-12-01 (post 45726), removed by both site rollbacks of 2026-12-01; republished 2026-12-01 16:42 UTC with identical text"
created: 2026-11-28
generated_by: scripts/article_package.py (mechanics) + seo-publisher meta.md (judgment)
source_final: "final.md (2214 prose words, lint PASS)"
word_count: 2214
stop_rule: OK
pipeline_mode: no-checkpoint
---

# Publish Package — 2026-11-28-biometric-screening-what-it-measures-remote

## Meta

**Title:** What Is a Biometric Screening? What It Measures | 3DLOOK (56/60 chars)
**Description:** A biometric screening checks BMI, waist, blood pressure, cholesterol and glucose. Which parts a phone can capture, and which need a cuff or a blood sample. (155/160 chars)
**Slug:** `what-is-a-biometric-screening`
**Category:** Fitness and Connected Health

## Механический чек-лист (19/19, считал скрипт)

- [x] **lint_verdict** — article_lint: PASS
- [x] **detector_clean** — ai_density 0.36/1000, hard_fails [], house_rules []
- [x] **keyword_h1** — «biometric screening» в H1: «What Is a Biometric Screening? What It Measures and What a Phone Can Capture»
- [x] **keyword_h2** — keyword в 2 H2 (норма 1-2)
- [x] **claims_traceable** — claims_used: ['BIO-BMI', 'BIO-COMP', 'BIO-EMPLOYER-CALL', 'BIO-NO-INTERPRET', 'BIO-OUT-OF-SCOPE', 'BIO-TRUST-FAQ', 'BIO-WAIST', 'FXS-ACCURACY', 'FXS-DELIVERY', 'FXS-GDPR', 'FXS-HIPAA', 'FXS-IDS', 'FXS-LIFECYCLE', 'FXS-MEDICAL', 'FXS-OUTPUTS', 'FXS-POPULATION', 'FXS-REPEAT', 'FXS-SCOPE', 'FXS-SPEED']
- [x] **no_banned_claims** — banned claims + superseded figures gates
- [x] **word_count** — 2214 слов против target 2000 (полоса линтера ±15%; жёсткие ±10% = MISS — отметить в open items)
- [x] **links_4_directions** — направления: {'up': 1, 'sideways': 3, 'down': 1, 'trust': 2}; обязательные по паку: ['up', 'sideways', 'down', 'trust']
- [x] **medical_framing** — «FitXpress is not a medical device.» ×1; «positioned as» ×0
- [x] **no_named_entities** — клиенты/конкуренты: нет
- [x] **no_stale_urls** — устаревшие URL: нет
- [x] **links_live** — 18 ссылок, ❌ 0, ⚠️ 4; ⚠️ https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html → 403 (бот-защита, проверить глазами) · https://www.cdc.gov/cholesterol/testing/index.html → 403 (бот-защита, проверить глазами) · https://www.cdc.gov/diabetes/diabetes-testing/prediabetes-a1c-test.html → 403 (бот-защита, проверить глазами) · https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home → 403 (бот-защита, проверить глазами)
- [x] **accuracy_discipline** — {'accuracy_figures_present': True, 'links_to_framework': True}
- [x] **m1_abbreviations** — gate 8 (M1)
- [x] **sentence_length** — mean 13.5
- [x] **cta_placement** — ссылки на лендинг на [24.3, 99.6]% тела; ранний ≤30%: да; финальный в последней H2: да (blog-style-guide §5, два CTA)
- [x] **faq_present** — FAQ: 3 вопросов
- [x] **boundary_section** — «does not do»-секция: False; scope note сверху: True
- [x] **scope_note_early** — курсивная scope note в первых строках

## Суждение seo-publisher — 8/8 judgment-пунктов ok (meta.md, verbatim без frontmatter)

## Judgment checklist

- [x] intro_hook: opens on the employer scenario (a program asks employees to complete a screening) and names the pain (screening day needs in-person attendance) in the first three sentences.
- [x] cta_type: two CTAs (blog-style-guide §5). Early soft contextual link after the Short answer (~24% of body) to the connected-fitness landing; closing evaluation CTA to the same landing #form. No other CTAs.
- [x] landing_link: down link = «Link now» from landing-map Hub 5 row, `/fitxpress/for-connected-and-digital-fitness/`, anchor «body measurements for employee wellness programs», in first 30%. This is a stand-in for the unlaunched `/fitxpress/for-wellness-programs/`; relink debt is in Open items. Closing CTA goes to `#form` (id="form" confirmed on the landing).
- [x] anchors_sources: anchors are descriptive; sources are KFF, OPM, CDC, NHLBI, AHA, MedlinePlus, not vendor blogs.
- [x] cannibalization: existing_urls is empty; the wellness-apps listicle, rewards sub-hub, hub, rewards-platform listicle and occupational health pages each get one sideways or up link only, with no content overlap. Guardrail from the pack is kept.
- [x] distinct_intent: the article owns "what is a biometric screening, what does it include, which parts can a phone capture". Commercial phrases (remote / at-home biometric screening) stay out of title, H1, meta and H2s (landing-map rule 3).
- [x] vertical_boundary: Wellness vertical. No diagnosis, risk scoring, clearance or reward decision. Blood pressure and blood tests stated out of scope. No ADA, GINA, EEOC or HIPAA compliance claim. "FitXpress is not a medical device" is present.
- [x] terminology_actors: employer, employee and program are named per sense; "customer" appears only as data controller in the GDPR sentence; no loose "buyer" or "organization".

## Meta variants

### Title
1. What Is a Biometric Screening? What It Measures | 3DLOOK (56 chars)
2. What Is a Biometric Screening? What It Measures and Includes (60 chars)

### Description
1. A biometric screening checks BMI, waist, blood pressure, cholesterol and glucose. Which parts a phone can capture, and which need a cuff or a blood sample. (155 chars)

## Open items

- CDC links (BMI, cholesterol, A1C) return 403 to curl from the VPS (bot blocking; the planner fetched them the same day). Check them in a browser before publishing.
- The OPM fact sheet link serves a script page to curl, so its wording could not be rechecked from the VPS. Check in a browser. The fact sheet dates from 2014 and can be dropped (KFF carries the same points).
- Relink both CTAs when `/fitxpress/for-wellness-programs/` goes live: early anchor «body measurements for employee wellness programs» and closing CTA «talk to 3DLOOK about the body-measurement step» go to the new landing (then `{landing}#demo`, rule 4). The early anchor may then switch to «remote biometric screening».
- Waist landmark vs the NHLBI definition is not claimed; the article tells programs to confirm their own waist definition. Product to confirm which tech-spec waist level matches.
- FAQPage schema = the three FAQ questions verbatim.
- Add two AEO prompts in HubSpot: «What does a biometric screening measure?» and «Which parts of a biometric screening can be done from home?».
- Slug: recommended `what-is-a-biometric-screening` (matches the H1 question form); the working dir stays. Publisher or Vadim decides.
- Confirm the hub up link (ai-body-data-wellness-platforms) returns 200 with a self-canonical. Add a sideways link to the wellness-apps listicle once it is live.
- Weight input (product, not this article): FXS-LIFECYCLE says weight is optional, BIO-BMI says BMI is calculated from height and weight.
- Images: upload under the same filenames and swap the relative `images/` URLs. Sources are in `images/src/`.

## Image and alt-text suggestions

1. Cover / featured image, `what-is-a-biometric-screening-phone-scan-results-cuff-kit.webp`, under the H2 "Biometric screening in employer wellness programs". v3 (2026-11-29): the phone screen is the real FitXpress «Check out your results» screen rendered from the 3DLOOK website Figma file (nSO7lnnQqCaTRokR841Ew1, node 5004:4380) and placed with a perspective warp; cuff and home blood kit unchanged. Numbers on the screen are illustrative UI, not claims. Alt: "Phone with FitXpress body scan results next to a blood pressure cuff and home blood test kit"
2. `biometric-screening-waist-bmi-body-fat-phone.webp`, in the section on what a phone can capture. Concept: illustrative 3D model front and side with a waist ring, labels measured, calculated, estimated; the image caption says illustrative, not a scan. Alt: "Illustrative 3D body model, front and side, with a waist ring and labels for measured, calculated and estimated values" (118 chars)

Added 2026-11-28 (coordinator, Vadim «і візуали ж також зроби»), same style, sources in `images/src/bio.html`:
- Section "What a biometric screening includes", above the table: `biometric-screening-components-phone-cuff-blood-sample.webp` (1600×820). Three columns: from a phone at home (height, weight, BMI calculated, waist measured, body composition estimated) · needs a cuff (blood pressure) · needs a blood sample (cholesterol, glucose or A1C). Alt: "Biometric screening components by collection channel"
- Section "How employers combine phone, kit, and onsite steps", after the intro line: `hybrid-biometric-screening-five-steps.webp` (1600×680). Five step cards, step 2 (body measurements by phone) highlighted as FitXpress. Alt: "Five steps of a hybrid biometric screening"

## article_lint.py, verbatim

```
workspace/seo/articles/2026-11-28-biometric-screening-what-it-measures-remote/final.md
mode: article

[ok  ] hard bans (detect-ai-tells)
         . detector_words: 2751
         . ai_density: 0.36
         . verdict: CLEAN
         . rhythm_variation: 0.6
[ok  ] prose length
         prose words 2214 vs target 2000 (band 1700-2300)
         . prose_words: 2214
         . target: 2000
[ok  ] claim traceability
         . claims_used: ['BIO-BMI', 'BIO-COMP', 'BIO-EMPLOYER-CALL', 'BIO-NO-INTERPRET', 'BIO-OUT-OF-SCOPE', 'BIO-TRUST-FAQ', 'BIO-WAIST', 'FXS-ACCURACY', 'FXS-DELIVERY', 'FXS-GDPR', 'FXS-HIPAA', 'FXS-IDS', 'FXS-LIFECYCLE', 'FXS-MEDICAL', 'FXS-OUTPUTS', 'FXS-POPULATION', 'FXS-REPEAT', 'FXS-SCOPE', 'FXS-SPEED']
         . claims_known: 20
[ok  ] banned claims
[ok  ] superseded figures
[ok  ] internal links
         . links_total: 10
         . links_distinct: 8
         . asset_urls: 0
         . directions: {'up': 1, 'sideways': 3, 'down': 1, 'trust': 2}
[ok  ] keyword placement
         . keyword: biometric screening
         . occurrences: 18
         . h2_count: 10
         . in_first_paragraph: False
[ok  ] abbreviations (M1)
[ok  ] accuracy discipline
         . accuracy_figures_present: True
         . links_to_framework: True
[ok  ] sentence length
         . limits: article (mean <= 16, <= 6% over 25, <= 1 over 35)
         . sentences: 133
         . mean_words: 13.5
         . p90_words: 21
         . over_25: 0 (0.0%)
         . over_35: 0
         . near_duplicate_pairs: ['L53~L121 (0.70)', 'L53~L143 (0.60)', 'L53~L58 (0.59)', 'L59~L115 (0.50)']
         . repeated_phrases: ['height and weight x5', 'the screening provider x4', 'and body composition x4', 'a blood sample x4', 'program s clinicians x3', 'from two photos x3']

VERDICT: PASS
Mechanics are clean. Judgment is still open: run quality-controller on whether
the argument holds and whether each section earns its place.
```

## detect-ai-tells.py, verbatim (--summary)

```
SEO / blog article · en · 2751 words
AI density: 0.36/1000 (budget 6.0) -> low
VERDICT: CLEAN — check the positive side (voice, varied rhythm, a stated boundary) and ship.

TOP SOFT MARKERS:
  1x 'serve as' (L167)
```

## Article

Текст НЕ дублируется в пакете: единственный источник — `final.md` (2214 prose words) рядом с этим файлом.
