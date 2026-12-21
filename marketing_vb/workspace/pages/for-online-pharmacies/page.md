---
product: fitxpress
type: use-case
vertical: online-pharmacies
status: gate-not-taken-79-r13 (short version, Vadim 2026-12-18; synced from page.html 2026-12-21)
url: https://3dlook.ai/for-online-pharmacies/
canonical: self
moves_to: https://3dlook.ai/fitxpress/for-online-pharmacies/ (301 when /fitxpress/ ships)
language: en (US house spelling, as on the fitness page)
title: "Standardized Weight Checks for Online Pharmacies | FitXpress"
meta_description: "Weight checks for online pharmacies: FitXpress adds standardized live photos and a weight estimate to each order for the prescriber to review."
h1: "FitXpress for online pharmacies: weight-loss prescribing decisions backed by live photos and a weight check"
focus_keyphrase: weight checks for online pharmacies
structure_benchmark: live /fitxpress/for-connected-and-digital-fitness/ (components) + page-final-2026-10-07.html; nine blocks
register_benchmark: workspace/pages/for-insurance-underwriting/page-final-2026-10-02.md
facts: fact-sheet.md
date: 2026-11-23 (edited 2026-12-08, 2026-12-17, 2026-12-18; synced 2026-12-21)
---

<!-- Builder notes are in HTML comments; the copy is everything else. page.html is the prototype of the
     same copy in the fitness template. If the two differ, this file wins until design takes over.
     Round 2 (2026-11-23): judge round 1 = 73, fixes per the coordinator's rulings; block order unchanged.
     Round 3 (2026-11-23): judge round 2 = 71, fixes per the coordinator's rulings; one anchor #demo.
     Round 6 (2026-12-08): Asel's 2026-12-04 review, items 1, 2, 4, 5, 6, 7 (options box, SDK-only scope notes,
     repetition cut, five in-page buttons, copy fixes, schema). Item 3 tried as eight blocks (20f81f68, judge 67).
     Round 7 (2026-12-08): Vadim's middle option, nine blocks. Judge-flagged fixes: "during" an online consultation
     dropped (same-phone capture unconfirmed); no reference added to the 3.5% figure (canon gives none); BMI stays
     unexpanded (terminology-guardrails §1 exception).
     2026-12-17: business case as an example (Asel; Vadim keeps it as an example, closed by the pilot line), round 8.
     2026-12-18: short version (Vadim): product image in the hero, outcome H1 naming both purchasable parts, eyebrow
     carries the focus keyphrase, ITV sentence moved to the problem block, one cost row (pharmacist prescriber, £82),
     options table cut to three rows, one button label. Judge rounds 9-13: 72, 70, 72, 72, 79, no hard fails.
     2026-12-21: this file synced to page.html (Asel). -->

## Yoast

| Field | Value | Length |
|---|---|---|
| SEO title | `Standardized Weight Checks for Online Pharmacies \| FitXpress` | 60 / 60 · 562 px of 600 (Arial 20 px, measured 2026-12-08) |
| Meta description | `Weight checks for online pharmacies: FitXpress adds standardized live photos and a weight estimate to each order for the prescriber to review.` | 142 / 155 |
| Focus keyphrase | `weight checks for online pharmacies` (title, meta description, hero eyebrow; kept out of the lede, which read as keyword-stuffed with it in rounds 3 and 6) | |
| Canonical | `https://3dlook.ai/for-online-pharmacies/` (self) | |
| Breadcrumb | Home → FitXpress for Online Pharmacies (no middle level while `/fitxpress/` 301s to `/`) | |

---

<!-- 1 · HERO · 2026-12-18 (Vadim): product capture image instead of the order-record mock. Image: live asset
     https://3dlook.ai/wp-content/uploads/2026/07/fit-works-two.webp (repo: fitxpress/capture-person-and-phone.webp), 1028×970, fetchpriority high -->
**Eyebrow:** Weight checks for online pharmacies

# FitXpress for online pharmacies: weight-loss prescribing decisions backed by live photos and a weight check

Each weight-loss order can reach the prescriber with two standardized photos, taken live on the patient's phone with no camera roll picker. The full FitXpress solution adds a weight estimate to check against the declared weight, and a dated record.

**Primary:** [Book a demo](#demo) · **Secondary:** [See what the prescriber receives →](#record)

**Under the button:** The demo call includes a sample record.

**[HERO] image:** FitXpress guided capture on a phone. Alt text: "FitXpress guided capture on a phone: a patient standing for the front photo with on-screen pose guidance, next to her side pose". Caption: *FitXpress guided capture: a front and a side photo, taken live with on-screen pose guidance.*

**Proof strip:**

| 2 standardized photos | Under 45 sec | Order and re-order | No integration fee |
|---|---|---|---|
| taken live, checked before each shot | from the photos to structured results | the same check at both steps | full-solution plans from $1,000 a month |

**[LOGOS] row:** caption "100+ clients have used 3DLOOK body scanning since 2016, including an online
pharmacy." UK Meds first (logo approved 2026-10-21; no name or metric in the copy), then the shared
client strip of the live use-case pages. Alt text = client name.

---

<!-- 2 · PROBLEM · [CONTEXT] · one job: why declared weight is a risk, with the GPhC context (Vadim 2026-12-08); ITV sentence moved here 2026-12-18 -->
**Eyebrow:** The problem

## Why does declared weight put online pharmacies at risk?

Since February 2025, [guidance](https://assets.pharmacyregulation.org/files/2025-02/gphc-guidance-registered-pharmacies-providing-pharmacy-services-distance-february-2025.pdf) from the General Pharmaceutical Council (GPhC), the pharmacy regulator in Great Britain, has said that the prescriber of a weight-management medicine "independently verifies the person's weight, height and/or body mass index", meaning "a different way to verify the information provided to them by the person". An order supplied on declared weight alone is a decision the pharmacy may have to defend at inspection.

| 1,307 | 11% |
|---|---|
| concerns about weight management medicines and services reached the GPhC between January 2024 and December 2025 | of concerns were about inadequate or inappropriate BMI verification; public examples included photographs that could be easily manipulated |

Source for both: [General Pharmaceutical Council, "Weight management medicines and services: a review of GPhC inspections and concerns"](https://assets.pharmacyregulation.org/files/2026-04/Weight-management-medicines-and-services-a-review-of-GPhC-inspections-and-concerns-April-2026.pdf)

[ITV News reported in January 2026](https://www.itv.com/news/2026-01-02/people-with-healthy-bmi-using-ai-to-get-weight-loss-jabs-itv-news-finds) that three online sellers approved photos its reporter had edited with basic software. FitXpress adds photos taken live to one standard and a weight estimate; whether that meets the pharmacy's process is the pharmacy's decision. **With a declared weight and photos from a camera roll, each order depends on a reviewer spotting a problem by eye.**

---

<!-- 3 · WHAT THE PRESCRIBER RECEIVES · id="record" · six tiles · argument 1 (standardized photos) then argument 2 (weight check), Vadim 2026-12-03 -->
**Eyebrow:** What the prescriber receives

## Each order reaches the prescriber with standardized photos and, with the full solution, a weight check

The prescriber compares like with like, which can cut the time spent on each review.

- **Standardized photos.** Two live photos per order, in the same pose, framing and distance for every patient.
- **Weight estimate.** FitXpress Smart Scales estimates weight from the photos and the entered height, for the prescriber to read beside the declared weight.
- **Mismatch check.** The pharmacy's system compares the estimate with the declared weight against its own threshold and flags orders to open first.
- **Calculated BMI.** Already calculated from the weight estimate and the entered height, ready to check against the pharmacy's BMI criteria.
- **Status and timestamps.** Each record shows when the check ran, if an inspector asks.
- **Admin Panel.** Optional on every plan: failed-scan messages and photo-deletion dates for compliance staff.

Everything except the photos comes with the full FitXpress solution.

FitXpress is not a medical device. It adds evidence to the order; the prescriber decides whether to prescribe.

**Button:** [Book a demo](#demo)

---

<!-- 4 · HOW IT WORKS · [WORKFLOW] · patient points as a short row (Asel 2026-12-04); "replaces the photo upload" per Vadim 2026-12-18 -->
**Eyebrow:** How it works

## The check runs inside the order flow the pharmacy already has

1. **The patient scans where the pharmacy places the check.** At checkout, at a re-order, or straight after an online consultation.
2. **Real-Time Pose Validation (RTPV) guides the capture.** It checks position and framing before each photo, and the patient takes both photos live.
3. **The result reaches the prescriber with the order.** With the full FitXpress solution, the pharmacy's system pulls the record through the application programming interface (API) into its patient medication record (PMR) or order management. With the capture software development kit (SDK) only, the photos stay in the pharmacy's system. [Compare the two options →](#options)

<!-- Patient points: a short row of three, no cards -->
**For the patient**

- **No extra step.** The scan replaces the photo upload patients already do.
- **Simpler re-orders.** No separate request for new photos.
- **A fallback.** A patient who cannot complete the scan follows the pharmacy's existing route.

**Button:** [Book a demo](#demo)

---

<!-- 5 · COMPARE + BUSINESS CASE · id="business-case" · one table, two row groups (Asel 2026-12-18); short version keeps one cost
     row (pharmacist prescriber, £82, Unit Costs of Health and Social Care 2025, Table 8.2.1, band 8a, excluding qualifications,
     2024/25 prices). Rows marked "assumed" are illustrative, with no source in canon: kept as a labelled example (Vadim 2026-12-17),
     closed by the pilot line. Live person check: roadmap.md row 17 confirms iOS/Android; web unconfirmed (tech-spec.md). -->
**Eyebrow:** Compare

## What does standardized live capture change, and what can it save?

Photos patients upload vary in angle, distance and lighting, and they can be edited. A video consultation or clinical records, which the GPhC guidance names, still apply alongside the scan.

*The time and cost rows are an example, not a FitXpress result. Rows marked "assumed" are illustrative inputs.*

| Measure | Photos the patient uploads | Standardized live capture |
|---|---|---|
| **How the photos are captured** | | |
| Where the photos come from | Chosen by the patient, including from the camera roll | Taken live, with no camera roll picker |
| Pose, framing and distance | Set by the patient | The same for every patient, checked by RTPV |
| Live person check | Left to the reviewer | Anti-fraud live human validation in iOS and Android apps. For capture on a website, ask on the demo call |
| **Prescriber time and cost: an example** | | |
| Minutes to assess one set of photos [assumed] | 4 | 2 |
| Orders that need new photos [assumed] | 30% | 5% |
| Extra minutes when they do [assumed] | 4 | 4 |
| Prescriber minutes per order | 5.2 | 2.2 |
| Cost per order, pharmacist prescriber at £82 an hour | £7.11 | £3.01 |

With live, standardized photos, the prescriber judges every order on the same evidence. **In this example, standardized live photos could cut prescriber time from 5.2 to 2.2 minutes per order.** That is about £4.10 per order, or 50 prescriber hours per 1,000 orders, before a plan cost of $1.50 to $2.00 per included scan. The pilot shows the exact figures, measured on the pharmacy's own orders.

Hourly cost: [Unit Costs of Health and Social Care 2025](https://kar.kent.ac.uk/115569/), 2024/25 prices, qualification costs excluded; £82 is National Health Service band 8a, the comparison for a pharmacist prescriber.

**Button:** [Book a demo](#demo)

---

<!-- 6 · PROOF + TRUST · [ACCURACY] [COMPLIANCE] · 3.5% wording unchanged (proof-points.md page wording) -->
**Eyebrow:** Proof and data handling

## How accurate is the weight estimate, and how is patient data handled?

| 3.5% |
|---|
| approximate mean absolute error of the Smart Scales weight estimate, under evaluated conditions |

A pharmacy that flags mismatches sets its threshold with this error in mind. FitXpress is not equivalent to a calibrated scale when the pharmacy's protocol requires one.

The figure comes from internal validation. Peer review and third-party clinical certification are not part of that record, and the full methodology is available under a non-disclosure agreement (NDA). Performance has not been established for people with physical disabilities, who follow the pharmacy's alternative route. [Body scanning accuracy: an enterprise framework →](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/)

For the full FitXpress solution:

- **Photos.** The pharmacy keeps the photos in its own system. FitXpress deletes its copy immediately after processing or within 30 days under a customer-specific policy. Retained photos are blurred, and face obfuscation is applied during capture.
- **Identifiers.** Scan records use anonymized, randomly generated identifiers.
- **Data protection.** Where the UK General Data Protection Regulation (UK GDPR) applies, 3DLOOK provides a data processing agreement (DPA) that includes Standard Contractual Clauses (SCCs) and the UK Addendum.
- **Encryption.** Data is encrypted in transit and at rest.
- **Model training.** 3DLOOK does not use production customer data to train its models without the customer's explicit, documented authorization.

The [Data, Privacy, Security & Regulatory FAQ](https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/) covers medical-device status and System and Organization Controls 2 (SOC 2). Privacy contact: [privacy@3dlook.me](mailto:privacy@3dlook.me)

---

<!-- 7 · PILOT + PRICE · id="options" · prices re-read on the live /pricing/ 2026-11-23 · options table three rows (Vadim 2026-12-18);
     table on desktop, one card per option on mobile. Photos stay with the pharmacy in both options (Vadim 2026-12-18). -->
**Eyebrow:** Integration, pilot and pricing

## A pilot starts on a share of weight-loss orders, with either integration option

Pharmacies integrate the capture SDK on its own, when they need only the standardized photos, or the full FitXpress solution. The SDK alone suits a pharmacy that keeps photos in-house; the full solution suits one that wants the weight estimate and a dated record.

| Option | Capture SDK only | Full FitXpress solution |
|---|---|---|
| What the pharmacy receives | Two standardized photos per scan | The photos, a weight estimate, calculated BMI, status and timestamps, and the optional Admin Panel |
| Where the photos go | They stay in the pharmacy's own system and are not sent to 3DLOOK | The pharmacy keeps them in its own system. FitXpress processes its copy, then deletes it immediately or within 30 days after processing |
| Pricing | Agreed on the demo call | Starter: $1,000 a month for 500 API requests. Pro: $1,500 a month for 1,000 API requests |

Each scan is one API request. Both plans include guided implementation support, with no integration fee.
[See pricing →](https://3dlook.ai/pricing/)

1. **Walkthrough.** 3DLOOK shows the order flow and a sample record.
2. **Pilot on a share of orders.** On some weight-loss orders, the scan replaces the photo upload. Every order keeps the pharmacy's other checks.
3. **Evaluate and roll out.** Results are measured against criteria agreed with the superintendent pharmacist.

3DLOOK and the pharmacy track:

- scan completion and retake rates
- checkout completion
- orders flagged for prescriber review
- prescriber minutes per review
- share of orders that need new photos

**Button:** [Book a demo](#demo)

---

<!-- 8 · FAQ · FAQPage schema, answers text-identical in JSON-LD -->
**Eyebrow:** FAQ

## Questions online pharmacy teams ask

### Does FitXpress verify the patient's height?
No. The patient enters height, which FitXpress uses with the two photos to estimate weight and calculate BMI. A separate height check sits outside FitXpress.

### How can online pharmacies check weight before prescribing glucagon-like peptide-1 (GLP-1) treatments?
GPhC guidance in Great Britain asks the prescriber to verify weight, height and/or BMI in a different way from what the person declares, for example by video consultation or from clinical records. FitXpress adds standardized live photos and a weight estimate to the order alongside those checks.

### How does FitXpress connect to the pharmacy's checkout?
The pharmacy's developers add the SDK capture step to the checkout; with the full FitXpress solution, the back end also calls the FitXpress API. Integration details are covered in the [FitXpress API documentation](https://docs.fitxpress.3dlook.me/).

### Where is patient data hosted, and how long are results kept?
FitXpress data is hosted on Amazon Web Services (AWS), primarily in the US-West-2 region and partially in US-East-1. Scan outputs are retained unless the agreement says otherwise, and the compliance team can request deletion by scan identifier.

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
            "text": "No. The patient enters height, which FitXpress uses with the two photos to estimate weight and calculate BMI. A separate height check sits outside FitXpress."
          }
        },
        {
          "@type": "Question",
          "name": "How can online pharmacies check weight before prescribing glucagon-like peptide-1 (GLP-1) treatments?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "GPhC guidance in Great Britain asks the prescriber to verify weight, height and/or BMI in a different way from what the person declares, for example by video consultation or from clinical records. FitXpress adds standardized live photos and a weight estimate to the order alongside those checks."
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
            "text": "FitXpress data is hosted on Amazon Web Services (AWS), primarily in the US-West-2 region and partially in US-East-1. Scan outputs are retained unless the agreement says otherwise, and the compliance team can request deletion by scan identifier."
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
