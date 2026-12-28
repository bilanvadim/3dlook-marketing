---
product: fitxpress
type: published-live
vertical: clinical_trials
url: https://3dlook.ai/fitxpress/for-clinical-trials/
captured: 2026-12-28 14:38 UTC (anonymous curl, scripts/capture-live.py; images dropped)
wp_page_id: 45889
wp_parent: 36425 (fitxpress)
published: 2026-12-28 (page datePublished 14:01 UTC clinical trials / 14:10 UTC wellness)
---
# FitXpress for clinical trials: add remote body measurements to the participant app

Collect waist, hip and 80+ body measurements from two phone photos, at home or on site. FitXpress runs white-label in the DCT platform or participant app the study already uses, and returns each scan as a timestamped study record. [Book a Demo](#form)

- 2 smartphone photos
- $1,000 per month, with guided
implementation support
- 45sec from scan to results

100+ clients have used 3DLOOK body scanning since 2016, including digital health and weight management programs.

For DCT and participant-app platforms

## Add a body measurement to the study without adding a device or an app

One guided scan on a phone works at the site visit and at home, inside the study’s existing technology.

-

### A data point
between visits

Participants add waist, hip and 80+
body measurements from home
between site and imaging visits.
-

### Inside the
study’s app

White-label capture runs in the
participant app or trial platform
already in use, under its branding
and consent flow.
-

### No hardware to ship

Capture uses the participant’s phone or
a study-provided device. Sites and
participants need no analyzer or
scanner.
-

### A record for the data
pipeline

Each scan carries a timestamp and a
scan identifier, ready to map to the
study database.

The Problem

## What do remote check-ins miss in obesity and metabolic trials?

Remote check-ins already return body weight. Waist and hip still need a site visit and a trained measurer, so between visits the study has no body measurements.

- Secondary
endpoint The European Medicines Agency expects waist circumference as a secondary endpoint in weight-management trials. [Guideline on clinical evaluation of medicinal products used in weight management.](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-clinical-evaluation-medicinal-products-used-weight-management_en.pdf)
- 1 to 6 cm Self-measured waist misses a trained measurer’s reading by 1 to 6 cm on average, in either direction. Sources: [IAS/ICCR consensus statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC7027970/) [Validity study of self-measured waist](https://pubmed.ncbi.nlm.nih.gov/25274418/) [Dutch self-report accuracy study](https://pubmed.ncbi.nlm.nih.gov/18957077/)

FitXpress adds waist, hip and 80+ body measurements to the home check-in, from two phone photos inside the study’s own app.

Outputs and capabilities

## One record format at baseline and at every later scan

FitXpress returns each scan as a timestamped record through the API, with the same fields at every scan. The study’s data management team or platform vendor maps these fields to the study database.

White-label integration

## Run body scans inside the participant app the study already uses

Participants scan in the same app they use for diaries and questionnaires, under the platform’s branding and consent flow. There is no separate app to install.

Results return to the platform’s backend through the application programming interface (API). The platform team maps them to the electronic data capture (EDC) system. FitXpress does not provide a prebuilt EDC integration.

**Kits for each stack.** Web and mobile software development kits (SDKs), including supported iOS and Android integrations. [See the integration in the demo](#form)

The Scan Record

## What each scan record contains

Every scan returns the same fields with a timestamp and a scan identifier. The study platform decides which results participants and sites see.

Data delivery

### Formats for the study database

JavaScript Object Notation (JSON) through the API, comma-separated values (CSV) export from the FitXpress Admin Panel and 3D model export.

The field mapping is built once and covers every later scan.

Body composition

### Body composition estimates

Body-fat percentage, fat mass and lean mass estimates. BMI and basal metabolic rate (BMR) are calculated metrics.

The study sees composition estimates between imaging visits. Imaging stays the reference.

80+

### Measurements

Waist, hip, chest, thigh and other dimensions in centimeters, produced by the same processing at every scan.

The study gets waist and hip data at home check-ins, not only at site visits.

Traceability

### Timestamp and scan identifier

Each record shows when the values were produced. Scan records use randomly generated identifiers, which the study maps to its own participant numbers.

No personal identifiers are processed on the 3DLOOK side.

- Scan uploaded Aug 18, 10:24:05 AM
- Processing scan Aug 18, 10:24:15 AM
- Results ready Aug 18, 10:24:35 AM

FitXpress is not a medical device. It captures and documents body measurements as additional study data; endpoint selection, endpoint validation and protocol compliance remain with the sponsor and the investigator. [See a sample record in the demo](#form)

How It Works

## Embed body scans in the trial technology the study already runs

The platform team embeds FitXpress through the SDKs and retrieves results through the API. The FitXpress Admin Panel gives a central view of scan results with CSV export, for teams that do not build their own dashboard.

1

Embed guided capture

Add the scan as a task in the participant app, with the platform’s branding, consent language and schedule. The coordinator runs the baseline scan at the site.

2

Participants scan on schedule

Participants complete front and side capture at home on the schedule the protocol sets. Real-Time Pose Validation guides pose and framing during each scan.

3

Results to the platform
backend

Results return through the API. The data management team maps each field and timestamp to the EDC system.

3DLOOK provides

### Capture and processing

- Guided capture with pose and clothing checks
- Photo processing and body modeling
- Structured results through the API
- Integration documentation and guided implementation support

The study platform controls

### The participant experience and the data

- Branding, task schedule and participant journey
- Consent language and privacy messaging
- Which results participants and sites see
- Where records go in the study database

The recommended integration combines the SDK’s guided capture with the API for results retrieval.
[3DLOOK’s mobile body scanning technology](https://3dlook.ai/technology/) explains the capture and processing approach.

Compare Approaches

## Choose where each body measurement enters the protocol

FitXpress sits alongside tape measurement, bioelectrical impedance analysis (BIA), dual-energy X-ray absorptiometry (DXA) and magnetic resonance imaging (MRI), not in place of them.

[How anthropometric measurement workflows operate in obesity trials ↗](https://3dlook.ai/content-hub/clinical-trial-anthropometric-measurement-software-obesity-trials/)

|  | FitXpress | Tape measure at a site visit | Clinic BIA | DXA or MRI |
|---|---|---|---|---|
| Timing | Site visits and between visits | Scheduled site visits | Site visits | Imaging visits, often for a subset of participants |
| Output | 80+ body measurements, body composition estimates, a 3D model | Selected circumferences | Body composition estimates | Body composition and regional fat. DXA also measures bone. |
| Requires | A smartphone | Trained site staff | An analyzer at the site | An imaging facility and central reading |
| Role in the trial | Additional data between visits | Protocol-defined measurement | Protocol-defined checkpoints | Reference method where the protocol requires it |

FitXpress adds anthropometric data between visits, with no dedicated hardware.

Validation and Data Handling

## How repeatable is FitXpress, and how is study data handled?

For a measurement repeated between visits, repeatability is the deciding property. It determines whether a baseline scan and a week 12 scan can be compared. FitXpress’s internal validation evaluates repeated scans and comparisons with expert manual measurements.

- < 1cm Typical scan-to-scan difference
for most evaluated body
measurements.
- 96-97% Body-measurement accuracy against
expert manual measurement, with typical
absolute error of 1.5 to 2.0 cm.

These figures come from internal validation and have not been peer-reviewed. The validation population covered ages 16 to 78, weights of 38 to 210 kg and heights of 150 to 220 cm, from the US and Europe; performance outside this range has not been characterized. Accuracy is not published by body shape or skin tone. Body composition values are estimates. Supporting methodology is available under a non-disclosure agreement (NDA). [Body scanning accuracy, repeatability and validation methodology ↗](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/)

### Photos

Deleted after processing or retained for up to 30 days, with retained photos blurred and faces obfuscated during capture.

### Identifiers

Scan records use randomly generated identifiers. The study links these identifiers to its participant records.

### HIPAA & GDPR

FitXpress supports HIPAA-governed deployments under a BAA, while under GDPR, customers are typically controllers and 3DLOOK is the processor.

### Encryption

We use TLS encryption to maintain the highest security and data protection standards. We regularly verify encryption algorithms to keep your data safe.

### Training

3DLOOK does not use production customer data to train its models.
Any training use requires explicit, documented authorization.

See the [Data, Privacy, Security & Regulatory FAQ.](https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/) It covers storage, retention, SOC 2, and FDA information.

Pilot and Pricing

## Start with one study or one platform integration

Sponsors and contract research organizations can add FitXpress as an additional exploratory measurement in one study. Trial platforms can start with an integration pilot in a test study. Agree the scope, the data flow and the success criteria before launch.

Plans start at $1,000 a month, with no integration fee. [View FitXpress plans and pricing ↗](https://3dlook.ai/pricing/)

### How the pilot runs

1. 01

#### Review the
integration

The demo covers white-label capture on a phone, a sample study record, the data export and the integration options for the participant app or platform.
2. 02

#### Define the pilot

Select the study or test environment, the participant cohort, the scan schedule and the data flow. Agree the evaluation period and the success criteria before launch.
3. 03

#### Evaluate the results

Review the agreed measures with the study or platform team and decide on the scope for later studies.
[Discuss a pilot](#form)

FAQ

##  Questions from clinical operations, data management and platform teams  General questions

### Is FitXpress a medical device?

No. An independent regulatory assessment concluded that FitXpress does not meet the definition of a medical device under UK MDR or EU MDR for its current intended purpose. FitXpress is not cleared, authorized or approved by the FDA. 3DLOOK makes no representation as to whether clearance is required for a particular use case. The sponsor assesses the regulatory status of the complete study workflow, including how the outputs are used.

### How can obesity trials collect body measurements between site visits?

Participants complete a guided two-photo scan at home in the study’s participant app, and FitXpress returns waist, hip and 80+ body measurements to the study’s backend through the API. The sponsor decides how the data is used, for example as an exploratory endpoint, in a substudy or for participant follow-up between visits. The [FDA guidance on digital health technologies for remote data acquisition](https://www.fda.gov/media/155022/download) (December 2023) recommends that sponsors use fit-for-purpose technologies and address verification and validation, whether or not the technology is a device. Protocol-defined methods, such as a calibrated scale, tape measurement, DXA or MRI, keep their role.

### Can FitXpress run white-label inside a DCT platform?

Yes. The platform team embeds guided capture through web and mobile SDKs, including supported iOS and Android integrations, and configures the interface, flow, branding, consent text and privacy links. Participants stay inside the platform’s app throughout the scan.

### Can scan results stay hidden from participants and site staff?

Yes. Capture runs in the participant app, and results go to the study’s backend through the API. The study team decides which results, if any, participants and site staff see.

### Does FitXpress measure muscle?

FitXpress reports fat mass and lean mass estimates. Lean mass includes organs, bone and water along with muscle; it is not a direct measurement of skeletal muscle. Trials that assess muscle preservation use DXA, MRI or another method the protocol defines.

Last updated: December 2026

