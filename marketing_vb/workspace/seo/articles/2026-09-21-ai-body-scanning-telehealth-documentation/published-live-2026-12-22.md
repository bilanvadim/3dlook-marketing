---
slug: telehealth-documentation-ai-body-scanning
title: "How AI Body Scanning Supports More Consistent Telehealth Documentation"
status: published
published_url: https://3dlook.ai/content-hub/telehealth-documentation-ai-body-scanning/
article_published_time: 2026-12-16T09:01:00+00:00
article_modified_time: 2026-12-22T15:56:06+00:00
captured_from_live: 2026-12-22
capture_method: "scripts/capture-live.py — curl of the live page, body converted to markdown; images, eBook CTA and author bio dropped"
source_of_truth: live page
---

# How AI Body Scanning Supports More Consistent Telehealth Documentation

See how FitXpress turns remote body scans into structured, timestamped records for telehealth documentation, and how to pilot it.

[By Asselya Sekerova](https://3dlook.ai/author/asselya-sekerova/)

Updated: December 22, 2026

Published: December 16, 2026

## Where telehealth documentation loses consistency

A telehealth record usually collects body data from three places. The person reports a weight at sign-up, a home scale reports a different one later, and a progress photo arrives in a message thread. Each input lands in its own format, on its own day.

Consistency is decided at capture. What a program collects at intake sets what it can retrieve and compare later.

Self-reported weight and height are hard to verify at intake. Staff re-enter values and chase missing fields before a consultation can start. That work sits with the clinical team, and it grows with volume.

The cost shows up later. A care coordinator opens a record before a check-in and finds four entries in three formats. A program lead builds an outcomes summary for a payer partner, and two of the time points have no usable entries.

**Scope note.** FitXpress provides remote body-measurement capture and structured records. The program’s own systems hold the rest of the chart. Clinical review, treatment decisions, and eligibility decisions stay with the program’s clinicians. FitXpress is not a medical device.

For telehealth teams standardizing remote intake, [FitXpress supports structured body-data collection and repeat measurement](https://3dlook.ai/structured-body-data-for-telehealth-digital-health-programs/) through a guided smartphone capture flow, application programming interface and software development kit (API/SDK) integration, and optional scan-management tools.

## Short answer: what a structured body-data record contains

A guided two-photo scan returns structured outputs in under 45 seconds. The entry it produces carries three groups of data.

- **What the person submits.** Front and side photos, gender, height, and optionally weight.
- **What the scan generates.** 80+ body measurements, a 3D model, applicable BMI- and weight-related metrics, body composition estimates, and Body Progress comparisons between two scans the program selects.
- **What the system records technically.** A processing status, a timestamp, and a scan identifier for each capture.

Body measurements are circumferences, lengths, and widths. BMI and basal metabolic rate (BMR) are calculated from the inputs. Body fat percentage, lean mass, and fat mass are estimates of body composition. The distinction matters when a program decides which fields it stores and which ones it compares over time.

## Why record consistency is under pressure now

Remote-first programs grew faster than their intake did. Consultation capacity moved online early, and the record-keeping around it often stayed manual.

Programs are also asked to show their work. Payers, employers, and regulators expect outcomes traceable to a dated, consistent entry. A summary built from mixed inputs is harder to defend than one built from entries that share a format.

Documentation expectations for telehealth keep being revised. Each revision comes down to the same operational question: which fields the program captures and whether it can retrieve them later.

AI reached documentation work first through note-taking tools that draft the visit summary. Body data is a separate input to the same record. It arrives before the consultation and describes the body, while the note describes the conversation.

## Where body data enters a telehealth workflow

Body data is sent to a telehealth program at three points. The workflow around each one decides how much of it lands in the record in usable form. The program controls that workflow: scan scheduling, the integration, which patient a scan belongs to, documentation requirements, and clinical review. [AI in telehealth](https://3dlook.ai/content-hub/the-potential-of-ai-in-telehealth/) covers the wider picture of remote-care workflows, privacy, and patient experience.

### At intake

Remote capture runs before the first consultation. The person completes a guided two-photo scan on a smartphone, and the record exists before anyone opens it for review. Programs that verify BMI as part of eligibility follow a separate path and are covered in the guide to [remote BMI verification for online pharmacies](https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/).

### Between visits

Repeat capture happens at intervals the program chooses. Each capture produces an entry in the same format, with its own timestamp. Body Progress compares two scans that the program selects, using their scan IDs. FitXpress does not keep a patient timeline; the program links each scan ID to its own patient record. 3DLOOK does not determine whether two scans belong to the same person.

### Before clinician review

The clinical team retrieves the record in one place ahead of the consultation. Missing or low-quality captures become visible earlier, while there is still time to repeat them. Testing, physical examination, and clinical judgment stay with the provider.

Documentation of a telehealth physical exam still rests on what the provider observes and writes during the visit. Remote capture changes based on when the measurement data arrives and what shape it arrives in. Telehealth visit documentation requirements are set by the program and its advisors, and remote capture supplies input to them.

## Where FitXpress fits: capture, records, and the Admin Panel

[FitXpress](https://3dlook.ai/) delivers results through two capabilities that work together, and either one leaves a timestamped record the program can retrieve months after capture. API/SDK integration is the primary route, while the Admin Panel serves teams that do not want to build their own dashboard.

### API/SDK integration

The person completes a guided scan inside the program’s own application. Structured outputs are returned via the FitXpress API or SDK. The program decides how those results map into its own record systems. Connecting them to an electronic health record (EHR), or updating a medical record, is the program’s integration work. The page on the FitXpress body-scanning [API for telehealth platforms](https://3dlook.ai/structured-body-data-for-telehealth-digital-health-programs/) describes what an integration includes.

### FitXpress Admin Panel for scan management

The FitXpress Admin Panel is an optional, complementary interface for monitoring and exporting results. It does not replace API/SDK integration or an EHR. The first version, described in the [Admin Panel launch announcement](https://3dlook.ai/content-hub/fitxpress-admin-panel-launch/), includes:

- Centralized access to scans made with the customer’s API keys.
- Scans separated by API-key environment, such as primary and sandbox keys.
- Scan statuses: Success, Failed, and Pending.
- Sorting and filtering of scan records.
- Individual scan details, including measurement information.
- Export of selected records as a comma-separated values (CSV) file.
- API key, scan allowance, and subscription details.

That first version is available to selected FitXpress clients. The 3DLOOK team provides client credentials directly, and there is no public sign-up.

## Fragmented inputs and structured records, side by side

What changes is the shape of the entry. Who reviews it and who decides stay the same.

| **What the record carries** | **Fragmented intake inputs** | **Structured body-data record** |
|---|---|---|
| Fields on each entry | Vary with the source and the visit | Consistent fields when scans use the same successful capture configuration |
| Timestamp | Depends on when someone logged the item | A timestamp associated with each scan record |
| Format | Free text, images, and scale readings | Structured outputs in one shape |
| Availability before review | Assembled during or just before the consultation | Available once the scan completes and the program’s integration or retrieval brings it into the record |
| Manual re-entry | Often needed to move values into the system | Can be reduced where the integration transfers the required fields |
| Comparison across time points | Limited by differing formats | Possible between records the program selects, under a consistent capture protocol |

Consistent fields make records easier to compare across time points. How much less of the record needs rebuilding inside the consultation depends on how much was missing before. Calculated metrics and body composition estimates are recalculated on each scan, and each entry shows the figures from that day. Corrections to an entry are made in the program’s record system.

## What FitXpress does not do

FitXpress supports remote intake and body-measurement capture, body-composition outputs, and comparison of scans selected by the program. It also covers structured data collection for research protocols, and documentation that supports workflows the customer manages.

FitXpress is not a clinical diagnostic tool. It does not independently determine a diagnosis, a treatment or medication recommendation, insurance or clinical-trial eligibility, employment eligibility, or any other high-impact individual decision. Final decisions stay with the program’s clinicians, underwriters, and other designated decision-makers.

Remote capture does not replace clinician review, dual-energy X-ray absorptiometry (DXA), bioelectrical impedance analysis (BIA), or calibrated scales. Those methods answer different questions under different conditions. Where a program needs a reference-method measurement, remote capture sits alongside it. FitXpress is not a medical device.

Using FitXpress does not by itself make a workflow compliant with the Health Insurance Portability and Accountability Act (HIPAA), the General Data Protection Regulation (GDPR), or telehealth documentation rules. The program and its legal advisors remain responsible for compliance.

## Data handling, retention, and access

Photos are deleted immediately after processing or within 30 days, depending on the customer agreement and instructions. Measurements, body composition data, and 3D models are retained on an ongoing basis unless the customer agreement says otherwise or a deletion request applies. Deletion is by scan identifier, on the customer’s request. Scan records are associated with anonymized, randomly generated identifiers, and 3DLOOK cannot identify a specific individual from stored scan records.

FitXpress can support deployments governed by HIPAA. In those deployments, 3DLOOK acts as a business associate under an executed Business Associate Agreement (BAA), where applicable. In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR.

Procurement and security reviews of secure telehealth documentation platforms extend beyond retention and legal roles. The [FitXpress data, privacy, security, and regulatory FAQ](https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/) answers the rest, including storage regions, photo handling, and model training.

## How to evaluate documentation consistency in a pilot

A capture change earns its place where the existing gap is in intake. If records are already complete and comparable, moving the capture step will not return much.

Five measures describe the record before and during a pilot:

- Completion rate of remote capture, by cohort.
- Share of records complete at the point of review.
- How often a value is re-entered manually.
- How often the manual fallback path is used.
- How many entries are comparable across time points.

None of them is a result to expect in advance, which is why the baseline comes first. The pilot follows this order:

- Establish baseline performance.
- Define the pilot cohort and capture protocol.
- Configure result retrieval and documentation handling.
- Measure outcomes within the program’s own systems.
- Compare against the baseline and evaluate operational fit.

One limitation should be included in the pilot design from the start. FitXpress was not specifically trained on data representing people with physical disabilities, and its measurement performance has not been established for this population. This matters when a disability affects the standard standing pose or capture sequence.

### Who this fits

Remote-first programs running repeat check-ins across more than one site or partner. The roles that usually make the decision are the Head of Clinical Operations, the Care Coordination Manager, and the Medical Director. A single-site program with low volume and a complete paper trail has less to gain.

## Next steps

Compare the inputs the program collects today with what the record must carry at review, and identify the fields that arrive inconsistently. Then [book a FitXpress telehealth intake demo](https://3dlook.ai/pricing/#bd-modal-personalized).

Related reading:
- [AI in telehealth: workflows, privacy, patient experience, and remote body data use cases](https://3dlook.ai/content-hub/the-potential-of-ai-in-telehealth/)
- [How mobile body scanning improves patient engagement](https://3dlook.ai/content-hub/mobile-body-scanning-patient-engagement/)

## FAQ

### Can body scan records help a telehealth program meet its documentation requirements?

The program and its advisors determine which telehealth documentation requirements apply and how records are used. FitXpress provides structured, timestamped records that are processed by the program. It does not guarantee compliance or certify a program’s records.

### How is this different from AI tools that draft telehealth visit notes?

Note-taking tools capture what was said during a consultation and turn it into a summary. FitXpress captures body-measurement data before the consultation and returns it as a structured record. Programs that review AI tools for telehealth visit documentation usually address a different part of the chart. The two inputs meet in the same record, from different points in the workflow.

### What happens when a patient cannot complete a remote scan?

Some people lack a suitable device or a stable connection. Others cannot hold the capture pose. The program, therefore, needs a documented manual alternative and a rule for how a measurement taken that way is recorded.

### Do repeat scans produce comparable entries over time?

Comparability depends on a consistent capture protocol and on the receiving system. Each Body Progress comparison uses two entries the program picks by scan ID. Internal repeatability testing used a real-world customer dataset with five scans per participant. For most of the evaluated measurements, typical scan-to-scan differences remained below 1 cm. The [mobile body-scanning accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/) describes the test conditions and distinguishes repeatability from accuracy.

### Does FitXpress replace a telehealth platform’s existing medical record system?

No. FitXpress provides remote body data capture and structured scan outputs via supported integration interfaces. The customer determines how these results are stored, displayed, associated with patients, and incorporated into its existing documentation workflows. The optional Admin Panel supports scan-data management but is not a replacement for an electronic health record system.
