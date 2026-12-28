# FitXpress landing map: which page every article links down to

> **Decided by Vadim, 2026-09-29.** Articles bring the traffic, and each one links to its vertical's FitXpress landing page, where the reader converts. Each hub in `content-plan.md` has one landing. Every FX landing embeds one shared demo form (`FX | LP | Demo`; the anchor on every live landing is `#form`, not `#demo`, checked 2026-12-22); GTM tags the lead with `fx_vertical`.
> **Read by:** `seo-planner` (plans the down link), `seo-writer` (places it), `seo-editor` (checks it), `seo-publisher` (checklist line `landing_link`).
> **Updated by:** the `page-builder` handoff, when a landing ships: its row flips to `live`, and "Link now" becomes the landing URL.
> **Sources:** keywords in `workspace/research/seo-fitxpress-2026-09/2026-09-29-landing-keywords.md`; tracking in `…/2026-09-27-tz-tracking-hubspot-ga4.md`.

## The map

"Link now" is the URL an article uses today. While a landing is `planned`, that column holds the closest live FitXpress page, and the article records the relink in its Open items. Never link a `planned` URL: it does not exist yet.

| Hub | Landing (target URL) | Status | Link now | Demo button now | Anchors (use one, as written or lightly inflected) |
|---|---|---|---|---|---|
| Hub 0 (Main Health) and FitXpress in general | `/fitxpress/` | planned (draft `workspace/pages/fitxpress/`) | `/` | none, link only | FitXpress · AI body scanner · body scanning API |
| BMI / weight verification, in any hub | `/fitxpress/bmi-verification/` | planned (live today at `/for-bmi-verification/`). **A feature page (Vadim, 2026-11-09):** it explains the feature and routes to the use-case landings below; it does not sell to one vertical | `/for-bmi-verification/` | `/for-bmi-verification/` | BMI verification · remote BMI verification · weight and BMI verification |
| Online pharmacies (pharmacy BMI-verification articles, in any hub) | `/fitxpress/for-online-pharmacies/` | planned (Vadim, 2026-11-09: a UK-led selling landing, separate from the BMI feature page; at the root `/for-online-pharmacies/` until `/fitxpress/` ships). Work in `workspace/pages/for-online-pharmacies/` | `/for-bmi-verification/` | `/for-bmi-verification/` | to be set at G-A; "online pharmacy BMI verification" is the published compliance guide's title, so the landing takes a different commercial phrase |
| Hub 1 Fitness, and proposed Hub 9 Body Composition | `/fitxpress/for-connected-and-digital-fitness/` | **live** | `/fitxpress/for-connected-and-digital-fitness/` | same page | body scanning for fitness apps · mobile alternative to a gym body scanner · body composition tracking for fitness apps |
| Hub 2 Telehealth | `/fitxpress/for-telehealth/` | planned (live today at `/structured-body-data-for-telehealth-digital-health-programs/`) | `/structured-body-data-for-telehealth-digital-health-programs/` | same page | remote patient monitoring for weight loss · body scanning API for telehealth platforms · remote body measurement for telehealth |
| Hub 3 GLP-1 | `/fitxpress/for-glp-1-programs/` | **live** (WP 45733, moved to this URL 2026-12-11 with a 301 from `/glp-1-programs/`; H1 "FitXpress for GLP-1 programs: body composition tracking between clinic visits"). Snapshot: `workspace/pages/for-glp-1-programs/published-live-2026-12-10.md` | `/fitxpress/for-glp-1-programs/` | same page + `#form` | body composition tracking for GLP-1 programs · remote progress tracking for GLP-1 clinics |
| Hub 4 Insurance underwriting | `/fitxpress/for-insurance-underwriting/` | **live, temporarily at the root.** Published 2026-10-21 at `/for-insurance-underwriting/`: while `/fitxpress/` does not exist, a child page under it would carry a breadcrumb to a 404 (Asselya). Vadim, 2026-10-21: it moves to `/fitxpress/for-insurance-underwriting/` with a 301 when `/fitxpress/` itself ships. Until the move, an article links the root URL and records in Open items: `Relink when the insurance landing moves to /fitxpress/for-insurance-underwriting/`. Snapshot: `workspace/pages/for-insurance-underwriting/published-live-2026-10-21.md` | `/for-insurance-underwriting/` until the move, then `/fitxpress/for-insurance-underwriting/` | the "Link now" URL + `#form` (the page has no `#demo` anchor; its buttons scroll to `#form`) | accelerated underwriting · build and BMI evidence for underwriting |
| Hub 5 Wellness | `/fitxpress/for-wellness-programs/` | **live** (WP 45893, published 2026-12-28; angle = at-home biometric screening, body measurements only). Snapshot: `workspace/pages/for-wellness-programs/published-live-2026-12-28.md` | `/fitxpress/for-wellness-programs/` | same page + `#form` | remote biometric screening · at-home biometric screening · body measurements for employee wellness programs |
| Hub 6 Bariatrics | `/fitxpress/for-bariatric-programs/` | **live** (WP 45766, checked 2026-12-11 and 2026-12-22; post-op follow-up first, pre-qualification secondary). Snapshot: `workspace/pages/for-bariatric-programs/published-live-2026-12-11.md` | `/fitxpress/for-bariatric-programs/` | same page + `#form` | bariatric patient tracking · bariatric tracking software · body data between bariatric follow-up visits · bariatric pre-authorization documentation |
| Hub 7 Clinical trials | `/fitxpress/for-clinical-trials/` | **live** (WP 45889, published 2026-12-28; hero for DCT platforms, the page is a measurement module between site visits, not cross-site standardization). Snapshot: `workspace/pages/for-clinical-trials/published-live-2026-12-28.md` | `/fitxpress/for-clinical-trials/` | same page + `#form` | remote anthropometric measurement for clinical trials · body measurement for DCT platforms |
| Hub 8 Occupational health | `/fitxpress/for-occupational-health/` | planned | `/` | none, link only | occupational health screening software · occupational health software |

## Rules

1. **One down link to the hub's landing (the "Link now" column), placed within the first 30% of the article body.** Put it in the short answer, the first two H2 sections or the first "Where FitXpress fits" mention. Clarity shows health articles are read to only 5–35% depth, so a link placed near the end is never seen. Anything the article says about BMI or weight verification also links to the BMI verification row, whatever the hub. The early CTA (`blog-style-guide.md` §5, two CTAs per article since 2026-11-23) also sits in the first 30% and goes to the same landing; the down link may sit inside it.
2. **The anchor comes from the row's anchor list** and reads as part of the sentence. Never "click here", "learn more" or a bare URL. The anchor is a keyword the landing owns, which is how the landing holds its position.
3. **The article's title, H1 and meta title never use the landing's primary keyword** (the first anchor in the row, or the primary in the keyword map). The article takes the informational version: "what is…", "how to…", "…process". For example, a telehealth article may be titled "How remote weight checks work in telehealth programs", but not "Remote patient monitoring for weight loss".
4. **CTA by intent still decides whether a demo CTA appears** (TOFU soft, MOFU evaluation, BOFU direct). When it does, the "Book a demo" button links to `{landing}#form` once the landing is `live` with the shared form, unless the "Demo button now" column gives a different anchor for that page. Until then it links to the "Demo button now" page. It never links to `/contact-us/` or a form made for the article, and there is no demo button where that column says "none". TOFU keeps its down link (rule 1) as a plain contextual link, not a demo push.
5. **A second conversion for readers who are not ready** is allowed: the eBook or a checklist, as the plan specifies. It is a different offer with its own form, and it never replaces the down link.
6. **Planned-landing debt.** When "Link now" is a stand-in, the publisher adds this line to Open items: `Relink when /fitxpress/for-{vertical}/ goes live: <anchor> → <current link>`. When a landing flips to `live`, the page-builder handoff lists the published articles of that hub that still point to the stand-in (SEO plan §1.5).
7. **Biometric screening boundary (Hub 5).** FitXpress covers the body-measurement part of a biometric screening: waist circumference is measured from two photos, BMI is calculated from height and weight (Smart Scales, in beta, cross-checks a self-reported weight), and body composition comes as estimates. Blood pressure, cholesterol, glucose and other blood tests are out of scope, and any article or landing says so plainly. It makes no ADA, GINA, EEOC or HIPAA wellness-program compliance claim: incentive design is the employer's call, made with counsel. The page does not interpret results or assign health risk.

## Relink debt

**Open since 2026-12-28** (wellness and clinical trials went live that day; checked by curl, in-body links only):

| Article | Link now | Relink to |
|---|---|---|
| `what-is-a-biometric-screening` | «body measurements for employee wellness programs» → `/fitxpress/for-connected-and-digital-fitness/`; «talk to 3DLOOK about the body-measurement step» → same page `#form` | `/fitxpress/for-wellness-programs/` and its `#form` |
| `mobile-body-scanning-software-wellness-apps` | «body measurements for employee wellness programs» → `/fitxpress/for-connected-and-digital-fitness/`; «book a FitXpress demo» → same page `#form` | `/fitxpress/for-wellness-programs/` and its `#form` |
| `wellness-rewards-verification-employers-insurers-using-ai-3d-body-scanning` (Hub 5 hub) | «3D body-scanning solutions» → `https://3dlook.ai`; «Request a demo» → `/contact-us/` | down link to `/fitxpress/for-wellness-programs/`; demo → its `#form` |
| `clinical-trial-anthropometric-measurement-software-obesity-trials` (Hub 7 hub) | «FitXpress» → `https://3dlook.ai/` | `/fitxpress/for-clinical-trials/` |

Left as is: `ai-body-data-wellness-platforms` links «FitXpress for connected and digital fitness» to that landing by name. Neither new landing is in the header menu yet.

**Closed 2026-12-22.** The live crawl that day found eight articles that did not link to their live landing. All were fixed in WordPress the same day and checked by curl against the copies saved before the edit.

| Landing | Articles that link to it now |
|---|---|
| `/fitxpress/for-glp-1-programs/` | `glp-1-market`, `top-7-remote-body-composition-tools-glp-1-clinics`, `visual-progress-tracking-glp1-adherence-retention`, `weight-loss-industry-overview`, `top-10-weight-loss-clinic-marketing-tips`, `glp-1-compliance-challenge`, `beyond-bmi-business`, `glp-1-patient-progress-record-body-data` |
| `/fitxpress/for-bariatric-programs/` | `bariatric-pre-qualification-mobile-3d-body-scanning` |
| `/for-insurance-underwriting/` | `mobile-body-scanning-insurance-underwriting` |

When the next landing goes live, list the articles to relink here (rule 6).
