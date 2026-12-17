---
product: fitxpress
type: use-case
vertical: online-pharmacies
status: gate-not-taken-70-r7 (nine blocks, Vadim's middle option on Asel's item 3, 2026-12-08)
url: https://3dlook.ai/for-online-pharmacies/
canonical: self
moves_to: https://3dlook.ai/fitxpress/for-online-pharmacies/ (301 when /fitxpress/ ships)
language: en (US house spelling, as on the fitness page)
title: "Standardized Weight Checks for Online Pharmacies | FitXpress"
meta_description: "Weight checks for online pharmacies: FitXpress adds standardized live photos and a weight estimate to each order for the prescriber to review."
h1: "FitXpress for online pharmacies: standardized photos and a weight check before weight-loss prescribing"
focus_keyphrase: weight checks for online pharmacies
structure_benchmark: live /fitxpress/for-connected-and-digital-fitness/ (components; block order since 2026-12-08 = nine blocks, Vadim) + page-final-2026-10-07.html
register_benchmark: workspace/pages/for-insurance-underwriting/page-final-2026-10-02.md
facts: fact-sheet.md
date: 2026-11-23 (edited 2026-12-08)
---

<!-- Builder notes are in HTML comments; the copy is everything else. page.html is the prototype of the
     same copy in the fitness template. If the two differ, this file wins until design takes over.
     Round 2 (2026-11-23): judge round 1 = 73, fixes per the coordinator's rulings; block order unchanged.
     Round 3 (2026-11-23): judge round 2 = 71, fixes per the coordinator's rulings; one anchor #demo.
     Round 6 (2026-12-08): Asel's 2026-12-04 review, items 1, 2, 4, 5, 6, 7 (options box, SDK-only scope notes,
     repetition cut, five in-page buttons, copy fixes, schema). Item 3 tried as eight blocks (20f81f68, judge 67).
     Round 7 (2026-12-08): Vadim's middle option, nine blocks. For patients stays a short row in How it works (Asel);
     the comparison is its own block again with Asel's closing line; the problem block has one job. Judge-flagged
     fixes: "during" an online consultation dropped (same-phone capture unconfirmed); no reference added to the 3.5%
     figure (canon gives none); BMI stays unexpanded (terminology-guardrails §1 exception). -->

## Yoast

| Field | Value | Length |
|---|---|---|
| SEO title | `Standardized Weight Checks for Online Pharmacies \| FitXpress` | 60 / 60 · 562 px of 600 (Arial 20 px, measured 2026-12-08) |
| Meta description | `Weight checks for online pharmacies: FitXpress adds standardized live photos and a weight estimate to each order for the prescriber to review.` | 142 / 155 |
| Focus keyphrase | `weight checks for online pharmacies` (title, meta description; kept out of the lede since round 3, which read as keyword-stuffed with it, and the round-6 judge said the same) | |
| Canonical | `https://3dlook.ai/for-online-pharmacies/` (self) | |
| Breadcrumb | Home → FitXpress for Online Pharmacies (no middle level while `/fitxpress/` 301s to `/`) | |

---

<!-- 1 · HERO -->
**Eyebrow:** FitXpress for online pharmacies

# FitXpress for online pharmacies: standardized photos and a weight check before weight-loss prescribing

Each weight-loss order can reach the prescriber with two standardized photos, taken live on the patient's own
phone, and a weight estimate to check against the declared weight. FitXpress adds both to the order flow, and the pharmacy keeps a dated record for inspections and concerns.

**Primary:** [Book a demo](#demo) · **Secondary:** [See what the prescriber receives →](#record)

**Under the button:** A phone walkthrough with a sample record.

**[HERO] mock, order timeline (no body values, no patient data):** header "Order record · weight-loss
treatment". Rows: 10:24:05 Order placed, declared weight entered (pharmacy) · 10:25:12 Scan uploaded
(FitXpress) · 10:25:31 Results ready, weight estimate returned (FitXpress) · 10:25:31 Estimate compared
with declared weight, order flagged (pharmacy rule) · 10:25:32 Sent to prescriber review (pharmacy rule). Highlight line:
"Prescriber decision: pending". Caption: *Illustrative example. Order, routing and decision steps belong
to the pharmacy's system; FitXpress returns the scan status, timestamps and the Smart Scales result.*

**Proof strip:**

| 2 standardized photos | Under 45 sec | Order and re-order | No integration fee |
|---|---|---|---|
| taken live, checked before each shot | from the photos to structured results | the same check at both steps | full-solution plans from $1,000 a month |

**[LOGOS] row:** caption "100+ clients have used 3DLOOK body scanning since 2016, including an online
pharmacy." UK Meds first (logo approved 2026-10-21; no name or metric in the copy), then the shared
client strip of the live use-case pages. Alt text = client name.

---

<!-- 2 · PROBLEM · [CONTEXT] · one job: why declared weight is a risk, with the GPhC context (Vadim 2026-12-08) -->
**Eyebrow:** The problem

## Why does declared weight put online pharmacies at risk?

The General Pharmaceutical Council (GPhC) regulates pharmacies in Great Britain. Since February 2025,
[its guidance](https://assets.pharmacyregulation.org/files/2025-02/gphc-guidance-registered-pharmacies-providing-pharmacy-services-distance-february-2025.pdf) has said that, when supplying medicines used for weight
management, such as glucagon-like peptide-1 (GLP-1) treatments, the prescriber "independently verifies the
person's weight, height and/or body mass index". The guidance defines "independently" as using "a different
way to verify the information provided to them by the person". An order supplied on declared weight alone
is therefore a prescribing decision the pharmacy may have to defend at inspection or in answer to a concern.

| 1,307 | 11% |
|---|---|
| concerns about weight management medicines and services reached the GPhC between January 2024 and December 2025 | of concerns were about inadequate or inappropriate BMI verification, the third most reported area; public examples included photographs that could be easily manipulated |

Source for both: [General Pharmaceutical Council, "Weight management medicines and services: a review of GPhC inspections and concerns"](https://assets.pharmacyregulation.org/files/2026-04/Weight-management-medicines-and-services-a-review-of-GPhC-inspections-and-concerns-April-2026.pdf)

**Where intake relies on a declared weight and photos the patient picks from a camera roll, each order depends
on a reviewer spotting a problem by eye.**

FitXpress changes both: photos taken live in its software development kit (SDK) capture flow, to one standard, and a weight estimate to compare with the declared weight. Whether that meets the pharmacy's process is the pharmacy's decision.

GPhC guidance in depth:
[Online pharmacy BMI verification: a 2026 compliance guide →](https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/)

---

<!-- 3 · WHAT THE PRESCRIBER RECEIVES · id="record" · argument 1 (standardized photos, faster review) then argument 2 (weight check), Vadim 2026-12-03 -->
**Eyebrow:** What the prescriber receives

## Each order reaches the prescriber with standardized photos and a weight check

Each order arrives with the same evidence, captured to one standard. The prescriber compares like with like, which can cut the time spent on each review. The pilot measures time from order to prescriber decision.

- **Standardized photos.** Two photos per order, taken live in the same pose, framing and distance for every
  patient.
- **Weight estimate.** FitXpress Smart Scales estimates weight from the photos and the entered height. The
  prescriber reads it beside the declared weight.
- **Mismatch check.** FitXpress returns the estimate through the application programming interface (API). The pharmacy's system can compare it
  with the declared weight against the pharmacy's own threshold and flag the orders prescribers open first.
- **Calculated BMI.** FitXpress returns BMI already calculated from the estimate and the entered height.
- **Status and timestamps.** Every record carries processing status and timestamps, which show when the check
  ran if an inspector asks.
- **Admin Panel.** The optional FitXpress Admin Panel, available on every plan, shows compliance staff
  failed-scan messages and photo-deletion dates.

The weight estimate, BMI, timestamps and the optional Admin Panel come with the full FitXpress solution.

GPhC inspectors also report inadequate assurance where pharmacies work with third-party prescribing services. Where a third-party service prescribes, the dated record is the pharmacy's own evidence of the weight check behind each order.

FitXpress is not a medical device. It adds evidence to the order; the prescriber decides whether to supply.

**Button:** [See a sample record in the demo](#demo)

---

<!-- 4 · HOW IT WORKS · [WORKFLOW] · with the patient points as a short row (Asel 2026-12-04, item 3, kept in the nine-block order) -->
**Eyebrow:** How it works

## The check runs inside the order flow the pharmacy already has

Pharmacies embed FitXpress through web and mobile SDKs, including supported
iOS and Android integrations.

1. **The patient scans where the pharmacy places the check.** That can be checkout, a re-order, or straight
   after an online consultation, with consent and instruction screens in the pharmacy's own wording.
2. **Real-Time Pose Validation (RTPV) guides the capture.** It checks each patient's position and framing against the capture
   requirements before each photo, and patients follow the on-screen guidance while they take both photos live.
3. **The result reaches the prescriber with the order.** With the full FitXpress solution, the pharmacy's system
   pulls the record through the FitXpress API into its patient medication record (PMR) or order management, linked by scan identifier to the order. With the capture SDK only, the photos stay in the pharmacy's own system and are not sent to 3DLOOK, and no weight estimate is returned. The integration options below compare the two.

<!-- Patient points: a short row of three, no cards -->
**For the patient**

- **No appointment to book.** The check runs during the order.
- **Their own phone.** Inside the pharmacy's website or app, guided on screen.
- **Simpler re-orders.** Fresh evidence at each re-order, without a separate request.

The feature behind the check: [remote BMI verification →](https://3dlook.ai/for-bmi-verification/)

**Button:** [Book a demo](#demo)

---

<!-- 5 · COMPARE · its own block again (Vadim 2026-12-08, nine blocks); table on desktop, one card per option on mobile; no button (Asel item 5) -->
**Eyebrow:** Compare

## Standardized live capture compared with photos patients upload

The GPhC guidance names a video consultation and the person's clinical records as examples of a different way to verify, and the scan can run alongside either. The scan changes the photo evidence patients send themselves.

| Dimension | FitXpress capture in the order flow | Photos the patient uploads |
|---|---|---|
| Where the photos come from | Taken live in the SDK capture flow, with no camera roll picker | Chosen by the patient, including from the camera roll |
| Pose, framing and distance | The same for every patient, checked by RTPV before each photo | Set by the patient |
| Live person check | Anti-fraud live human validation in the iOS and Android SDKs; web capture relies on RTPV and live capture | Left to the reviewer |

Photos taken to one standard can be quicker to review, which the pilot measures, and every order carries the same dated evidence.

---

<!-- 5b · BUSINESS CASE · Asel 2026-12-17, kept as an example by Vadim 2026-12-17; the pilot shows the exact figures -->

**Eyebrow:** The business case

## What standardized photos can save in prescriber time

The GPhC asks the prescriber to verify weight in a different way from what the patient declares. Where that check rests on photos or videos the patient sends, a prescriber reviews each set before deciding. Prescriber time is the most expensive input in that step.

- **£128** cost of one working hour of a general practitioner (GP) in the UK (Unit Costs of Health and Social Care 2025, Table 9.4.2, per hour of General Medical Services activity, 2024/25 prices. Qualification and direct care staff costs excluded)
- **£82** cost of one working hour of a senior National Health Service (NHS) professional at Agenda for Change band 8a, the comparison for a pharmacist prescriber (Unit Costs of Health and Social Care 2025, Table 8.2.1, 2024/25 prices. Qualification costs excluded)

Photos patients take themselves vary in angle, distance, lighting and clothing. In a 2025 inspection, the GPhC found that verifying weight with "a pre-recorded uploaded video is not sufficient". In dermatology, where patients also send their own photos, specialists judged 62.2% of the skin images to be of sufficient quality. Each unclear set costs the prescriber a closer look or a request for new photos.

### The formula

Minutes per order = t + r × tr

Orders reviewed per hour = 60 ÷ minutes per order

Prescriber cost per order = C ÷ 60 × minutes per order

t = minutes to assess one set of photos · r = share of orders that need new photos · tr = extra minutes when they do · C = prescriber cost per hour

### An example calculation

This is an example, not a FitXpress result. Rows marked "assumed" are illustrative inputs, and the other rows follow from them through the formula and the published hourly costs.

| Measure | Photos the patient uploads | Standardized live capture |
|---|---|---|
| Minutes to assess one set (t) [assumed] | 4 | 2 |
| Orders that need new photos (r) [assumed] | 30% | 5% |
| Extra minutes when they do (tr) [assumed] | 4 | 4 |
| Prescriber minutes per order | 5.2 | 2.2 |
| Orders reviewed per 7.5-hour day | 86 | 204 |
| Prescriber cost per order, GP at £128 an hour | £11.09 | £4.69 |
| Prescriber cost per order, band 8a at £82 an hour | £7.11 | £3.01 |
| Prescriber hours per 1,000 orders | 86.7 | 36.7 |

In this example, every 1,000 orders would free about 50 prescriber hours: £6,400 of GP time or £4,100 at band 8a.

**The pilot shows the exact figures.** 3DLOOK and the pharmacy measure prescriber minutes per review and the share of orders that need new photos, and the pharmacy's own numbers replace the assumed ones.

Sources: [Jones K. et al., Unit Costs of Health and Social Care 2025, University of Kent and University of York](https://kar.kent.ac.uk/115569/) · [GPhC inspection action plan, 2025](https://inspections.pharmacyregulation.org/pharmacy/action-plan/9012397-2025-03-26-23549) · [Jiang S.W. et al., "Quality and Perceived Usefulness of Patient-Submitted Store-and-Forward Teledermatology Images", JAMA Dermatology, 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9330374/)

---

<!-- 6 · PROOF + TRUST · [ACCURACY] [COMPLIANCE] -->
**Eyebrow:** Proof and data handling

## How accurate is the weight estimate, and how is patient data handled?

Smart Scales estimates weight with approximately 3.5% mean absolute error under evaluated conditions. A pharmacy that flags mismatches in its own system sets the threshold with that error in
mind. FitXpress is not equivalent to a calibrated scale when the pharmacy's protocol requires one.

| 3.5% |
|---|
| approximate mean absolute error of the Smart Scales weight estimate, under evaluated conditions |

<!-- Weight figure back: Vadim 2026-12-03 «давай точність предікта повернемо» (roadmap.md row overridden); proof-points.md page wording. -->

The figure comes from internal validation. Peer review and third-party clinical certification are not part of
that record, and the full methodology is available under a non-disclosure agreement (NDA).
FitXpress was not specifically trained on data representing people with physical disabilities, and its measurement
performance has not been established for this population. Those patients follow the pharmacy's
alternative route.
[Body scanning accuracy: an enterprise framework →](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/)

These terms apply to the full FitXpress solution. With the capture SDK only, photos stay in the pharmacy's own systems
under its own policies.

- **Photos.** FitXpress deletes photos immediately after processing or within 30 days under a
  customer-specific policy. Retained photos are blurred, and face obfuscation is applied during capture.
- **Identifiers.** Scan records use anonymized, randomly generated identifiers.
- **Data protection.** Where the UK General Data Protection Regulation (UK GDPR) applies, 3DLOOK provides
  a data processing agreement (DPA) that includes Standard Contractual Clauses (SCCs) and the UK
  Addendum. In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as
  the data processor under GDPR.
- **Encryption.** Data is encrypted in transit and at rest.
- **Model training.** 3DLOOK does not use production customer data to train its models without the
  customer's explicit, documented authorization.

The [Data, Privacy, Security & Regulatory FAQ](https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/)
covers medical-device status and System and Organization Controls 2 (SOC 2). Privacy contact:
[privacy@3dlook.me](mailto:privacy@3dlook.me)

**Button (white on navy):** [Ask for the methodology on a demo call](#demo)

---

<!-- 7 · PILOT + PRICE · prices re-read on the live /pricing/ 2026-11-23 -->
**Eyebrow:** Integration, pilot and pricing

## A pilot starts on a share of weight-loss orders, with either integration option

FitXpress runs on
production infrastructure already deployed in remote
[BMI-verification](https://3dlook.ai/for-bmi-verification/) and
[weight-management](https://3dlook.ai/structured-body-data-for-telehealth-digital-health-programs/)
workflows.

Pharmacies can integrate the capture SDK on its own, when they need only the standardized photos, or the full
FitXpress solution.

<!-- Options box: table on desktop, one card per option on mobile (as the comparison). SDK-only column from pricing.md
     «Two integration options» + tech-spec.md (Vadim 2026-12-03: the SDK sends no photos to 3DLOOK). Admin Panel and
     estimates «Not included» follow from that data flow (Asel 2026-12-04, item 1). -->

| Option | Capture SDK only | Full FitXpress solution |
|---|---|---|
| What the pharmacy receives | Two standardized photos per scan | The photos, and through the API a weight estimate, calculated BMI, processing status and timestamps |
| Where the photos go | They stay in the pharmacy's own system and are not sent to 3DLOOK, which counts only the number of photos | FitXpress processes them, then deletes them immediately after processing or within 30 days under a customer-specific policy |
| Weight estimate and BMI | Not included | Smart Scales weight estimate, with BMI calculated from the entered height |
| Admin Panel | Not included | Optional, available on every plan |
| Pricing | Agreed on the demo call | Starter: $1,000 a month for 500 API requests, including the Smart Scales weight estimate. Pro: $1,500 a month for 1,000 API requests |

Each scan is one API request, which means the plan follows the number of checks run. Both plans include guided
implementation support, with no integration fee. Custom plans cover higher volumes.
[See pricing →](https://3dlook.ai/pricing/)

1. **Walkthrough.** 3DLOOK shows the order flow and a sample record, then maps the chosen integration option to
   the existing checkout.
2. **Pilot on a share of orders.** Some weight-loss orders add the scan while a comparable share keeps
   the current flow. Every order keeps its existing verification.
3. **Evaluate and roll out.** Outcomes are measured against criteria agreed with the superintendent
   pharmacist and compliance lead. If they are met, the scan goes live for orders and re-orders.

3DLOOK and the pharmacy track:

- scan completion and retake rates
- checkout completion against the comparison group
- orders flagged for prescriber review
- time from order to prescriber decision
- prescriber minutes per review and the share of orders that need new photos

**Button:** [Book a demo](#demo)

---

<!-- 8 · FAQ · FAQPage schema, answers text-identical in JSON-LD -->
**Eyebrow:** FAQ

## Questions online pharmacy teams ask

### Does FitXpress verify the patient's height?
No. The patient enters height, which FitXpress uses with the two photos to estimate weight and calculate
BMI. Where the prescribing protocol needs more than the patient's own figure, that check sits outside
FitXpress.

### How can online pharmacies check weight before prescribing GLP-1 treatments?
In Great Britain, GPhC guidance asks the prescriber to verify weight, height and/or BMI in a different way
from the information the person provides. Its examples include a video consultation, an in-person check, the
person's clinical records and contact with their general practitioner (GP). FitXpress adds standardized live photos and a weight
estimate to the order. The pharmacy can run the scan alongside those checks, including straight after
an online consultation.

### How does FitXpress connect to the pharmacy's checkout?
The pharmacy's developers add the SDK capture step to the checkout; with the full FitXpress solution, the back end also calls the FitXpress API. Integration details are covered in the [FitXpress API
documentation](https://docs.fitxpress.3dlook.me/).

### Where is patient data hosted, and how long are results kept?
FitXpress data is hosted on Amazon Web Services (AWS), primarily in the US-West-2 region and partially in
US-East-1. Scan outputs are retained on an ongoing basis unless the agreement says otherwise, and the
compliance team can request deletion by scan identifier.

Related pages: [remote BMI verification](https://3dlook.ai/for-bmi-verification/) ·
[remote body measurement for telehealth](https://3dlook.ai/structured-body-data-for-telehealth-digital-health-programs/)

---

<!-- 9 · FORM · id="demo" (Kit and landing-map anchor; every button points here) with a #form alias for the live template · shared HubSpot form FX | LP | Demo
     (portalId 6014382, formId 11acb23a-e81c-46ee-bb23-4d47a0ef0125), GTM fx_vertical = online-pharmacies -->
**Eyebrow:** Book a demo

## The demo shows FitXpress in the order flow

3DLOOK walks through the order flow with a sample record and scopes a pilot.

Not ready for a call? [Start with the online pharmacy compliance guide](https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/).

**Form:** shared `FX | LP | Demo` (work email, company, job title, optional "Expected monthly scan
volume", consent). No page-specific fields.

**Footer:** FitXpress for online pharmacies · Procurement and security documentation:
[legal@3dlook.me](mailto:legal@3dlook.me)

---

---

## Schema markup

<!-- Yoast supplies WebPage, WebSite, Organization and BreadcrumbList; add Service and FAQPage on top and
     check the Yoast breadcrumb matches the two-level list below. The WebPage node here only wires
     about / mainEntity / hasPart / mentions to Yoast's WebPage @id. FAQ answers are text-identical to the
     page. Entity @ids reused from docs/schema-entities.csv; every @id in "mentions" is defined in this graph as a
     DefinedTerm in the 3DLOOK Entity Inventory set, as on the live insurance and fitness landings (2026-11-23 check:
     those @ids are not defined on their own URLs, so they must be defined here). -->

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebPage",
      "@id": "https://3dlook.ai/for-online-pharmacies/",
      "url": "https://3dlook.ai/for-online-pharmacies/",
      "name": "Standardized Weight Checks for Online Pharmacies | FitXpress",
      "description": "Weight checks for online pharmacies: FitXpress adds standardized live photos and a weight estimate to each order for the prescriber to review.",
      "isPartOf": {
        "@id": "https://3dlook.ai/#website"
      },
      "publisher": {
        "@id": "https://3dlook.ai/#organization"
      },
      "inLanguage": "en",
      "about": {
        "@id": "https://3dlook.ai/for-online-pharmacies/#fitxpress-online-pharmacy-service"
      },
      "mainEntity": {
        "@id": "https://3dlook.ai/for-online-pharmacies/#fitxpress-online-pharmacy-service"
      },
      "hasPart": {
        "@id": "https://3dlook.ai/for-online-pharmacies/#faq"
      },
      "breadcrumb": {
        "@id": "https://3dlook.ai/for-online-pharmacies/#breadcrumb"
      },
      "mentions": [
        {
          "@id": "https://3dlook.ai/#smart-scales"
        },
        {
          "@id": "https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/#bmi"
        },
        {
          "@id": "https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/#bmi-verification"
        },
        {
          "@id": "https://3dlook.ai/#rtpv"
        },
        {
          "@id": "https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/#accuracy"
        }
      ]
    },
    {
      "@type": "Service",
      "@id": "https://3dlook.ai/for-online-pharmacies/#fitxpress-online-pharmacy-service",
      "name": "FitXpress for online pharmacies",
      "url": "https://3dlook.ai/for-online-pharmacies/",
      "provider": {
        "@id": "https://3dlook.ai/#organization"
      },
      "brand": {
        "@type": "Brand",
        "name": "FitXpress"
      },
      "serviceType": "Standardized photo capture and weight estimate for online pharmacy order flows",
      "category": [
        "Online pharmacy",
        "Weight-loss medication supply",
        "Weight check before prescribing",
        "Mobile body scanning"
      ],
      "description": "FitXpress adds two standardized smartphone photos, taken live with Real-Time Pose Validation, and a Smart Scales weight estimate calculated with the height the patient enters to an online pharmacy's order flow, returned through the API for comparison with the declared weight, BMI calculated from the entered height, and processing status and timestamps, as evidence for the prescriber's review.",
      "audience": {
        "@type": "BusinessAudience",
        "audienceType": "Online pharmacies and digital prescribing services supplying weight-loss medication"
      },
      "areaServed": {
        "@type": "Country",
        "name": "United Kingdom"
      },
      "serviceOutput": [
        "Two standardized live photos",
        "Smart Scales weight estimate",
        "Weight estimate for comparison with the declared weight",
        "BMI calculated from the entered height",
        "Processing status and timestamps"
      ]
    },
    {
      "@type": "FAQPage",
      "@id": "https://3dlook.ai/for-online-pharmacies/#faq",
      "url": "https://3dlook.ai/for-online-pharmacies/#faq",
      "name": "Questions online pharmacy teams ask",
      "isPartOf": {
        "@id": "https://3dlook.ai/for-online-pharmacies/"
      },
      "about": {
        "@id": "https://3dlook.ai/for-online-pharmacies/#fitxpress-online-pharmacy-service"
      },
      "mainEntity": [
        {
          "@type": "Question",
          "name": "Does FitXpress verify the patient's height?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "No. The patient enters height, which FitXpress uses with the two photos to estimate weight and calculate BMI. Where the prescribing protocol needs more than the patient's own figure, that check sits outside FitXpress."
          }
        },
        {
          "@type": "Question",
          "name": "How can online pharmacies check weight before prescribing GLP-1 treatments?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "In Great Britain, GPhC guidance asks the prescriber to verify weight, height and/or BMI in a different way from the information the person provides. Its examples include a video consultation, an in-person check, the person's clinical records and contact with their general practitioner (GP). FitXpress adds standardized live photos and a weight estimate to the order. The pharmacy can run the scan alongside those checks, including straight after an online consultation."
          }
        },
        {
          "@type": "Question",
          "name": "How does FitXpress connect to the pharmacy's checkout?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "The pharmacy's developers add the SDK capture step to the checkout; with the full FitXpress solution, the back end also calls the FitXpress API. Integration details are covered in the FitXpress API documentation."
          }
        },
        {
          "@type": "Question",
          "name": "Where is patient data hosted, and how long are results kept?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "FitXpress data is hosted on Amazon Web Services (AWS), primarily in the US-West-2 region and partially in US-East-1. Scan outputs are retained on an ongoing basis unless the agreement says otherwise, and the compliance team can request deletion by scan identifier."
          }
        }
      ]
    },
    {
      "@type": "BreadcrumbList",
      "@id": "https://3dlook.ai/for-online-pharmacies/#breadcrumb",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "name": "Home",
          "item": "https://3dlook.ai/"
        },
        {
          "@type": "ListItem",
          "position": 2,
          "name": "FitXpress for Online Pharmacies",
          "item": "https://3dlook.ai/for-online-pharmacies/"
        }
      ]
    },
    {
      "@type": "DefinedTermSet",
      "@id": "https://3dlook.ai/#entity-inventory",
      "name": "3DLOOK Entity Inventory",
      "publisher": {
        "@id": "https://3dlook.ai/#organization"
      }
    },
    {
      "@type": "DefinedTerm",
      "@id": "https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/#bmi-verification",
      "name": "BMI verification",
      "description": "BMI verification is a workflow that uses body data inputs to support verification of BMI-related information in digital programs.",
      "url": "https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/",
      "inDefinedTermSet": {
        "@id": "https://3dlook.ai/#entity-inventory"
      }
    },
    {
      "@type": "DefinedTerm",
      "@id": "https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/#bmi",
      "name": "BMI",
      "description": "BMI (Body Mass Index) is a calculated ratio based on height and weight used as a general body-size indicator.",
      "url": "https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/",
      "inDefinedTermSet": {
        "@id": "https://3dlook.ai/#entity-inventory"
      }
    },
    {
      "@type": "DefinedTerm",
      "@id": "https://3dlook.ai/#smart-scales",
      "name": "Smart Scales",
      "description": "Smart Scales is a FitXpress feature that provides estimated weight data within the FitXpress body-data workflow.",
      "url": "https://3dlook.ai/",
      "inDefinedTermSet": {
        "@id": "https://3dlook.ai/#entity-inventory"
      }
    },
    {
      "@type": "DefinedTerm",
      "@id": "https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/#accuracy",
      "name": "accuracy",
      "description": "Measurement accuracy is the difference between the system's output and the chosen reference's estimate of the true value, which is never directly observable.",
      "url": "https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/",
      "inDefinedTermSet": {
        "@id": "https://3dlook.ai/#entity-inventory"
      }
    },
    {
      "@type": "DefinedTerm",
      "@id": "https://3dlook.ai/#rtpv",
      "name": "Real-Time Pose Validation",
      "description": "Real-Time Pose Validation is a capture-quality feature that checks user positioning and framing during image capture to support successful scanning.",
      "url": "https://3dlook.ai/",
      "inDefinedTermSet": {
        "@id": "https://3dlook.ai/#entity-inventory"
      }
    }
  ]
}
```
