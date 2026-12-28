# Schema entities

`schema-entities.csv` is a snapshot of Asselya's entity inventory: the Google Sheet
"GEO: Content & Entity inventory" (`1fR3fcveMZe1SLidfa61Can3NsDkQfADvQ2oexDRVtjE`), tab "Entity inventory".
The Sheet is the source of truth. This snapshot was taken on 2026-12-28 (66 entities, 29 columns; the
Sheet's second row with column descriptions is left out), after Asselya merged the 2026-12-16 audit.
Re-pull the Sheet before relying on a row that may have changed.

**Two differences from the Sheet, both in the Finger row** (Vadim, 2026-12-28: for Finger use only what the
new homepage says, because that text is approved with Whitney). The name is "Finger Measurement", as on the
homepage, and the aliases "finger sizing" and "ring sizing" are removed. Asselya was asked to make the same
changes in the Sheet.

The live landing graphs are already built from it. `/for-insurance-underwriting/` and `/wrist-measurement/`
carry a `DefinedTermSet` "3DLOOK Entity Inventory" (`https://3dlook.ai/#entity-inventory`), and every
`DefinedTerm` `@id` on those pages matches the file (checked 2026-10-28).

## Rules for anyone writing JSON-LD (page-builder, seo-publisher, people)

- **Reuse the entity's `@id`, name and definition from the file.** Never mint a second `@id` for an
  entity already listed.
- **Organization is always `https://3dlook.ai/#organization`.** Yoast generates that id on every page, and
  the custom landing graphs reuse it. A second id would split 3DLOOK into two entities.
- **An `@id` never changes once it is published.** When a page moves, only the Canonical URL changes.
- **Finger Measurement schema goes live only together with the new homepage**, with the word "beta".
- **WebSite is `https://3dlook.ai/#website`** (Yoast).
- **Validate in [validator.schema.org](https://validator.schema.org/).** Google dropped FAQ rich results on
  2026-05-07 and removed the docs on 2026-06-15, so the Rich Results Test no longer checks `FAQPage`.
- **FAQ articles** (the whole body is Q&A under H3): use one `FAQPage` in a Custom HTML block, with
  `@id` = page URL + `#faq` and `isPartOf` → the page URL. Don't use the Yoast FAQ block there,
  because it is visible and would repeat the questions. **Regular articles** with a short FAQ at the end:
  use the Yoast FAQ block, which merges into Yoast's graph.

## Open issues in the Sheet

1. The UK GDPR row lists "Online pharmacies" as a related entity, and that entity has no row (2026-12-28).

Fixed since the 2026-10-28 snapshot: the Organization `@id`, and the duplicate "Body progress" row.

## Entity tree (tab "Entity tree", 2026-12-28)

```
3DLOOK https://3dlook.ai/#organization Organization. Canonical page: homepage (company page)
│
├── FitXpress https://3dlook.ai/fitxpress/#service Own page: /fitxpress/
│   ├── Body Progress https://3dlook.ai/fitxpress/#body-progress Product feature (scan comparison)
│   ├── Smart Scales https://3dlook.ai/fitxpress/#smart-scales
│   ├── Future Body https://3dlook.ai/fitxpress/#future-body
│   ├── BMI verification https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/#bmi-verification
│   ├── Anti-fraud live human validation https://3dlook.ai/for-bmi-verification/#anti-fraud-live-human-validation Added 2026-12-24
│   ├── FitXpress Admin Panel https://3dlook.ai/content-hub/fitxpress-admin-panel-launch/#admin-panel Added 2026-12-24
│   ├── Scan ID https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/#scan-id Identifies a scan, not a person; added 2026-12-24
│   ├── Connected and digital fitness https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/#digital-fitness Added 2026-12-24
│   ├── Insurance underwriting https://3dlook.ai/for-insurance-underwriting/#insurance-underwriting Added 2026-12-24
│   └── Health workflows https://3dlook.ai/structured-body-data-for-telehealth-digital-health-programs/#health-workflows
│       ├── Bariatric programs https://3dlook.ai/fitxpress/for-bariatric-programs/#bariatric-programs
│       ├── Clinical trials https://3dlook.ai/fitxpress/for-clinical-trials/#clinical-trials Use case for obesity and metabolic trials; added 2026-12-21
│       ├── Employee wellness programs https://3dlook.ai/fitxpress/for-wellness-programs/#employee-wellness-programs Use case for employer and health plan wellness programs; added 2026-12-23
│       ├── GLP-1 programs https://3dlook.ai/fitxpress/for-glp-1-programs/#glp-1-programs
│       ├── Occupational health screening https://3dlook.ai/content-hub/occupational-health-screening-software/#occupational-health-screening Added 2026-12-24
│       └── Telehealth programs https://3dlook.ai/structured-body-data-for-telehealth-digital-health-programs/#telehealth-programs Added 2026-12-24
│
├── Mobile Tailor https://3dlook.ai/mobile-tailor/#service
│   └── Apparel workflows https://3dlook.ai/mobile-tailor/#apparel-workflows
│       ├── Made-to-measure https://3dlook.ai/mobile-tailor/for-made-to-measure/#made-to-measure
│       ├── On-demand manufacturing https://3dlook.ai/mobile-tailor/for-on-demand-manufacturing/#on-demand-manufacturing Added 2026-12-24
│       └── Uniform programs https://3dlook.ai/mobile-tailor/for-uniforms/#uniform-programs Added 2026-12-24
│
├── 3DLOOK AI Wrist Measurement https://3dlook.ai/wrist-measurement/#ai-wrist-measurement-service
│   ├── wrist measurement https://3dlook.ai/wrist-measurement/#wrist-measurement
│   └── sizing and fit logic https://3dlook.ai/wrist-measurement/#sizing-fit-logic
│
├── Finger Measurement https://3dlook.ai/#finger-measurement-service Beta. Homepage-scoped @id until it has its own page; added 2026-12-24
│
├── API and SDK integration https://3dlook.ai/developers/#api-sdk-integration Delivery method. Publish the schema with /developers/; added 2026-12-24
│
├── Katerina Galich https://3dlook.ai/about-us/#katerina-galich Person. CEO; added 2026-12-24
├── Whitney Cathcart https://3dlook.ai/#/schema/person/ea1b85e5a2791dd89ae5f04e5cb48279 Person. Co-founder and Chief Commercial Officer; added 2026-12-24
├── Ivan Makeev https://3dlook.ai/about-us/#ivan-makeev Person. Co-founder and Chief Science Officer; added 2026-12-24
│
└── Mobile body scanning https://3dlook.ai/technology/#mobile-body-scanning Technology shared by all products
    ├── Two-photo body scanning https://3dlook.ai/content-hub/3dlook-turns-two-photos-structured-body-data/#two-photo-body-scanning
    ├── Capture workflow https://3dlook.ai/technology/#capture-workflow
    ├── Capture conditions https://3dlook.ai/technology/#capture-conditions
    ├── Real-Time Pose Validation https://3dlook.ai/#rtpv Shared by FitXpress and Mobile Tailor; anchored on the company homepage
    ├── Clothing Detector https://3dlook.ai/#clothing-detector Shared by FitXpress and Mobile Tailor; anchored on the company homepage
    ├── 3D body model https://3dlook.ai/technology/#3d-body-model
    ├── Body metrics https://3dlook.ai/#body-metrics Shared concept; anchored on the company homepage
    │   ├── Body measurements https://3dlook.ai/content-hub/virtual-body-measurements/#body-measurements
    │   ├── Body composition https://3dlook.ai/content-hub/body-composition-scale/#body-composition
    │   │   ├── Body-fat percentage https://3dlook.ai/content-hub/body-fat-percentage-men-women-ai-3d-scanning-goals/#body-fat-percentage
    │   │   ├── Fat mass https://3dlook.ai/content-hub/lean-body-mass-vs-muscle-mass/#fat-mass
    │   │   ├── Lean mass https://3dlook.ai/content-hub/lean-body-mass-vs-muscle-mass/#lean-mass
    │   │   └── Muscle mass https://3dlook.ai/content-hub/lean-body-mass-vs-muscle-mass/#muscle-mass FitXpress does not measure muscle directly; added 2026-12-24
    │   ├── BMI https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/#bmi
    │   └── BMR https://3dlook.ai/content-hub/body-scanning-technology-for-weight-loss/#bmr
    └── Measurement quality framework https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/#measurement-quality-framework
        ├── Accuracy https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/#accuracy
        ├── Repeatability https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/#repeatability
        ├── Validation methodology https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/#validation-methodology
        ├── Robustness https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/#robustness
        └── Reference methods https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/#reference-methods
            ├── DXA https://3dlook.ai/content-hub/ai-body-scanners-vs-dexa-scans/#dxa
            ├── BIA https://3dlook.ai/content-hub/bia-scan/#bia
            ├── MRI https://3dlook.ai/fitxpress/for-clinical-trials/#mri Page-scoped @id until a 3DLOOK article owns the term; added 2026-12-21
            └── Tape measurement https://3dlook.ai/content-hub/manual-vs-digital-intake-occupational-health-screening/#tape-measurement Added 2026-12-24

External concepts (not 3DLOOK entities)
├── 3D body scanning https://3dlook.ai/content-hub/3d-body-scanning/#3d-body-scanning General category; mobile body scanning is one type of it; added 2026-12-24
├── GLP-1 receptor agonist https://3dlook.ai/content-hub/glp-1-market/#glp-1-receptor-agonist
├── Bariatric surgery
├── Biometric screening https://3dlook.ai/content-hub/what-is-a-biometric-screening/#biometric-screening FitXpress covers only the body-measurement part; added 2026-12-23
├── HIPAA https://3dlook.ai/#hipaa
├── GDPR https://3dlook.ai/privacy-policy/#gdpr
├── UK GDPR https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/#uk-gdpr Added 2026-12-24
├── CCPA/CPRA https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/#ccpa Added 2026-12-24
└── SOC 2 https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/#soc-2 Attestation standard; added 2026-12-24
```
