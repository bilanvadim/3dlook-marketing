---
meta_title: "What Is a Biometric Screening? What It Measures | 3DLOOK"
meta_description: "A biometric screening checks BMI, waist, blood pressure, cholesterol and glucose. Which parts a phone can capture, and which need a cuff or a blood sample."
url_slug: what-is-a-biometric-screening
category: Fitness and Connected Health
---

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
