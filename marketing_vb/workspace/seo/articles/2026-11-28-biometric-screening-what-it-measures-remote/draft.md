---
slug: biometric-screening-what-it-measures-remote
product: fitxpress
section: full
status: draft
author: Assel Sekerova
primary_keyword: biometric screening
hub: Hub 5 Wellness Platforms
cluster: Biometric screening
intent: TOFU
target_words: 2000
word_count: 2243
claims_used: [BIO-WAIST, BIO-BMI, BIO-COMP, BIO-OUT-OF-SCOPE, BIO-NO-INTERPRET, BIO-EMPLOYER-CALL, FXS-MEDICAL, FXS-LIFECYCLE, FXS-OUTPUTS, FXS-POPULATION, FXS-SPEED, FXS-DELIVERY, FXS-SCOPE, FXS-HIPAA, FXS-GDPR, FXS-IDS, BIO-TRUST-FAQ, FXS-REPEAT, FXS-ACCURACY]
---

# What Is a Biometric Screening? What It Measures and What a Phone Can Capture

By Assel Sekerova

## Biometric screening in employer wellness programs

(Cover) - Concept <!-- visual: a kitchen table at home with three objects side by side: a phone on a stand showing front and side body-outline guides, an upper-arm blood pressure cuff, and a sealed, unbranded home blood-collection kit. The phone carries the brand blue accent; the cuff and kit are neutral grey. It shows the hybrid screening in one frame. No brands, no people. -->

An employer wellness program asks its employees to complete a biometric screening. The familiar format is a screening day with a scale, a tape measure, a blood pressure cuff, and a blood draw.

KFF, the health policy research organization, describes a biometric screening as a health examination that looks at a person's key health metrics. Its [Employer Health Benefits Survey](https://www.kff.org/health-costs/report/2025-employer-health-benefits-survey/) names cholesterol, BMI, blood pressure, and blood glucose. The aim is to assess general health and to identify risk factors. A [US Office of Personnel Management (OPM) fact sheet](https://www.opm.gov/policy-data-oversight/worklife/health-wellness/fact-sheets/workplace-health-screenings-fact-sheet/) describes worksite biometric testing as a screen for potential medical concerns.

Among firms offering health benefits in 2025, KFF found that 22% of firms with 10 to 199 workers offered a biometric screening. The share among larger firms was 43%. Among firms that offer one, 61% allow employees to complete it remotely. The survey does not say how. Since 2023, its question has included take-home kits. <!-- claim: external, source: KFF 2025 Employer Health Benefits Survey, published 2025-10-22, fetched 2026-11-28 (22% / 43% among firms offering health benefits; 61% remote, Figure 12.4; 2023 question change to include take-home kits) -->

Which parts can move to a phone depends on what each component needs: the body itself, a cuff, or a blood sample. [AI body data for wellness platforms](https://3dlook.ai/content-hub/ai-body-data-wellness-platforms/) covers how wellness programs use body data more broadly.

**Scope note.** FitXpress covers the body-measurement part of a biometric screening. Waist circumference is measured from two photos, BMI is calculated from height and weight, and body composition comes as estimates. <!-- claim: BIO-WAIST --> <!-- claim: BIO-BMI --> <!-- claim: BIO-COMP --> Blood pressure and all blood tests, including cholesterol and glucose, are out of scope. <!-- claim: BIO-OUT-OF-SCOPE --> FitXpress does not interpret results, assign health risk, or automate a reward or eligibility decision. <!-- claim: BIO-NO-INTERPRET --> Wellness-program compliance and incentive design stay with the employer and its counsel. <!-- claim: BIO-EMPLOYER-CALL --> FitXpress is not a medical device. <!-- claim: FXS-MEDICAL -->

## Short answer

- **What does a biometric screening consist of?** A screening usually records height, weight, BMI, and blood pressure. It also covers blood values such as cholesterol, glucose, or hemoglobin A1C (A1C). Some programs add waist circumference or tobacco status, and KFF's survey does not count smoking status as biometric screening.
- **Which parts can a phone capture?** The body measurements and the values built on them. Height is typed in, and weight comes from a home scale or self-report. A two-photo scan captures waist circumference, BMI follows from height and weight, and body composition arrives as estimates. <!-- claim: BIO-WAIST --> <!-- claim: BIO-BMI --> <!-- claim: BIO-COMP -->
- **Which parts need something else?** Blood pressure needs a cuff. Cholesterol, glucose, and A1C need a blood sample. The sample is drawn at a lab or a screening event, or taken by finger prick with a home kit for some tests.
- **How can employers run biometric screening remotely?** As a hybrid. Body measurements run on the employee's phone with body-scanning software such as FitXpress (3DLOOK). Blood pressure comes from an automatic upper-arm cuff at home or at a screening event. Blood work goes through a lab visit, a home collection kit, or an onsite event.
- **Who interprets the results?** The screening provider or the program's clinicians. FitXpress returns measurements and estimates to the program and does not interpret them or assign health risk. <!-- claim: BIO-NO-INTERPRET -->

If you are planning the body-measurement step, see how FitXpress supports [body measurements for employee wellness programs](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/).

## What a biometric screening includes, component by component

What is included in a biometric screening varies by program. OPM lists blood pressure, cholesterol, diabetes, and obesity measured as BMI. Some programs add waist circumference, body composition, or tobacco status, and each component has its own usual collection method.

| **Component** | **How it is usually collected** | **From a phone at home?** | **Notes** |
|---|---|---|---|
| Height | Measured by staff at an event or clinic | Entered by the person | FitXpress takes height as an input and does not measure it |
| Weight | Scale at the event or clinic | Entered from a home scale or self-report | Used with height to calculate BMI |
| BMI | Calculated from height and weight | Yes, calculated | The [Centers for Disease Control and Prevention (CDC)](https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html) calls BMI a screening measure, read with other factors |
| Waist circumference | Tape just above the hip bones, read after breathing out ([National Heart, Lung, and Blood Institute, NHLBI](https://www.nhlbi.nih.gov/health/heart-healthy-living/healthy-weight)) | Yes: a self-measured tape, or two photos with FitXpress | The program confirms its waist definition |
| Body composition (body fat percentage, lean mass) | Not in the KFF or OPM definitions | Yes, as estimates from two photos with FitXpress | A protocol that names a reference method keeps it |
| Blood pressure | Cuff reading at the event or clinic | Not from a photo; a home reading needs an automatic upper-arm cuff ([American Heart Association, AHA](https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home)) | Outside FitXpress |
| Cholesterol (lipid profile) | Blood draw ([CDC](https://www.cdc.gov/cholesterol/testing/index.html)) | Only with a home kit that uses a finger prick ([MedlinePlus](https://medlineplus.gov/lab-tests/cholesterol-levels/)) | May require fasting. Outside FitXpress |
| Glucose or A1C | Blood sample from a vein ([MedlinePlus](https://medlineplus.gov/lab-tests/blood-glucose-test/)) | Finger-prick meters exist for glucose | A1C reflects average blood sugar over the past 3 months and needs no fasting ([CDC](https://www.cdc.gov/diabetes/diabetes-testing/prediabetes-a1c-test.html)). Outside FitXpress |
| Tobacco status | A questionnaire item or a separate test | An answer can be given online | Not counted as biometric screening in KFF's survey. Outside FitXpress |

Height, weight, BMI, waist circumference, and body composition all describe the body itself, measured, calculated, or estimated. Blood pressure needs a cuff, blood values need a sample, and tobacco status needs a question or a separate test. That split determines which steps of a screening can move to a phone.

## What a phone can capture: measurements, calculated metrics, and estimates

Five components can move to a phone at home, and each has its own limit.

### Height and weight

At a screening event, staff measure height and weigh the person on a scale. At home, the person enters height, along with a weight from a home scale or from memory. BMI is only as good as those two inputs. FitXpress uses the height and weight the person enters, together with front and side photos. <!-- claim: FXS-LIFECYCLE --> A program that requires a weight taken by staff keeps that step in its protocol.

### BMI

BMI is calculated from height and weight, onsite or at home. <!-- claim: BIO-BMI --> The [CDC](https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html) calls BMI a screening measure and says it should be considered with other factors when assessing health. FitXpress returns BMI as a calculated metric, the same output used in [BMI verification](https://3dlook.ai/for-bmi-verification/). <!-- claim: FXS-OUTPUTS --> The program and its clinicians decide what a value means for the person being screened.

### Waist circumference

The [NHLBI](https://www.nhlbi.nih.gov/health/heart-healthy-living/healthy-weight) links a larger waist to a higher risk of heart disease and type 2 diabetes, which is one reason programs measure it. Its protocol is short. The person stands, the tape goes around the middle just above the hip bones, and the reading is taken just after breathing out. At home, a self-measured tape depends on where the person places it.

FitXpress measures waist circumference from two photos, front and side. <!-- claim: BIO-WAIST --> It is one of 80+ body measurements, which include circumferences, lengths, and widths. <!-- claim: FXS-OUTPUTS --> Before comparing scan values with tape readings, the program confirms that the waist definition matches its own protocol.

(Image 1) - Concept <!-- visual: front and side silhouettes with a horizontal ring at waist level, and three short labels: "waist circumference: measured", "BMI: calculated from height and weight", "body fat %: estimate". It shows where on the body the phone measures and which outputs are calculated or estimated. No numbers. -->

### Body composition estimates

Body composition is not in the KFF or OPM definitions, and some programs add it. FitXpress returns basal metabolic rate (BMR) as a calculated metric. Body fat percentage, lean mass, and fat mass come as estimates. <!-- claim: BIO-COMP --> <!-- claim: FXS-OUTPUTS --> A program whose protocol names a reference method keeps that method. The business case for looking past a single number is set out in [beyond BMI](https://3dlook.ai/content-hub/beyond-bmi-business/).

## What still needs a cuff, a lab, or a kit

For home readings, the [AHA](https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home) recommends an automatic, cuff-style, upper-arm monitor that has been validated. It does not recommend wrist or finger monitors, which it says give less reliable readings. A home program can collect a cuff reading from the employee. Photos cannot produce one.

Cholesterol is checked with a lipid profile. According to the [CDC](https://www.cdc.gov/cholesterol/testing/index.html), the test needs a blood draw and may require fasting. Glucose and A1C also need a blood sample, and the CDC notes that the [A1C test](https://www.cdc.gov/diabetes/diabetes-testing/prediabetes-a1c-test.html) needs no fasting.

Some of these tests have home versions. [MedlinePlus](https://medlineplus.gov/lab-tests/cholesterol-levels/) describes at-home cholesterol kits that collect a drop of blood with a finger prick. Home [glucose meters](https://medlineplus.gov/lab-tests/blood-glucose-test/) also work from a finger prick.

Tobacco status is a questionnaire item or a separate test, where the program includes it. An online form can carry the answer. A test is a separate step outside the phone scan.

Blood pressure, cholesterol, glucose, and other blood tests are out of scope for FitXpress. <!-- claim: BIO-OUT-OF-SCOPE --> A program that includes them keeps a lab, kit, or onsite step.

## How employers combine phone, kit, and onsite steps

A remote screening is usually a hybrid. The body-measurement step runs on a phone, while blood pressure and blood work run through a cuff, a kit, a lab, or an onsite event. A hybrid program can run in five steps.

- **Invitation and consent.** The program tells employees what is collected, why, and who sees the results. It also explains which steps happen at home.
- **Body measurements by phone.** The employee completes a guided two-photo scan and enters height and weight. Results go to the program's own system.
- **Blood pressure.** The employee enters a home cuff reading, or staff take one at an onsite event.
- **Blood work.** The employee visits a lab, uses a home collection kit, or attends an onsite biometric screening event.
- **Review and follow-up.** The screening provider or the program's clinicians review results and handle follow-up. FitXpress is not part of that step.

FitXpress was not specifically trained on data representing people with physical disabilities, and its measurement performance has not been established for this population. This matters when a disability affects the standard standing pose or capture sequence. In those cases, the program needs a documented alternative measurement path. <!-- claim: FXS-POPULATION -->

For those employees, the path can be an onsite or staff-taken measurement.

## Where FitXpress fits

FitXpress captures the body-measurement step from two photos, front and side, and returns structured outputs in under 45 seconds. <!-- claim: FXS-SPEED --> The program receives body measurements and body composition estimates as structured, timestamped records. Delivery runs through the application programming interface (API) and software development kit (SDK) into the employer's or wellness vendor's own platform. The FitXpress Admin Panel is an optional interface for monitoring and exporting results, and it does not replace integration. <!-- claim: FXS-DELIVERY -->

Interpretation stays with the screening provider and the program's clinicians. <!-- claim: BIO-NO-INTERPRET --> FitXpress does not independently determine a diagnosis, employment eligibility, insurance eligibility, or any other high-impact individual decision. <!-- claim: FXS-SCOPE --> Programs that use body data in rewards can find that workflow under [wellness rewards verification](https://3dlook.ai/content-hub/wellness-rewards-verification-employers-insurers-using-ai-3d-body-scanning/).

FitXpress makes no wellness-program compliance claim under the Americans with Disabilities Act (ADA) or the Genetic Information Nondiscrimination Act (GINA). The same holds for Equal Employment Opportunity Commission (EEOC) rules and the Health Insurance Portability and Accountability Act (HIPAA). Incentive design for a wellness program is the employer's call, made with counsel. <!-- claim: BIO-EMPLOYER-CALL -->

FitXpress can support HIPAA-governed deployments where 3DLOOK acts as a business associate under an executed business associate agreement (BAA), where applicable. <!-- claim: FXS-HIPAA --> In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under the General Data Protection Regulation (GDPR). <!-- claim: FXS-GDPR --> Scan records are associated with anonymized, randomly generated IDs; 3DLOOK cannot identify a specific individual from stored scan records. <!-- claim: FXS-IDS --> Storage, retention, and deletion answers are in the [FitXpress data, privacy, security and regulatory FAQ](https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/). <!-- claim: BIO-TRUST-FAQ -->

## Before moving the body-measurement step to a phone

Home conditions differ from a screening room. Lighting, clothing, and phone angle vary from one employee to the next, and each can affect a scan.

A pilot can start with a small group of employees scanning on their own phones. The program then compares the waist definition and the returned outputs with its protocol. The screening provider and the program also agree how body measurements and blood results reach the same record.

With FitXpress, a demo call and a demo page come first. The contract follows, then an integration and testing period before the plan starts.

## FAQ

### Is a biometric screening the same as a physical?

No. A biometric screening, as KFF defines it, looks at a set of key health metrics. In a [physical examination](https://medlineplus.gov/ency/article/002274.htm), a health care provider checks the body to determine whether there is a physical problem. Pre-employment and fitness-for-duty exams are a separate process again, covered in [pre-employment and fitness-for-duty screening](https://3dlook.ai/content-hub/occupational-health-screening-software/).

### Does a biometric screening test for drugs?

Not by the common definitions. The KFF definition and the OPM fact sheet both leave drug tests out, and KFF's survey excludes smoking status too. Drug testing, where an employer uses it, runs as a separate program.

### How accurate are body measurements taken from phone photos?

What counts as adequate performance depends on how the measurements will be used. 3DLOOK's published figures compare FitXpress with expert tape measurements, which serve as the reference. The relevant question is whether the reported error and repeatability are suitable for the intended workflow.

Repeatability testing used a real-world customer dataset with five scans per participant. For most of the evaluated measurements, typical scan-to-scan differences remained below 1 cm. The [3DLOOK body-scanning accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/) describes the test conditions. <!-- claim: FXS-REPEAT -->

A separate validation compared FitXpress measurements with expert pattern-maker tape measurements. Across the evaluated body measurements, reported accuracy was approximately 96-97%, with a typical absolute error of 1.5-2.0 cm depending on the body part. Detailed methodology is available under a non-disclosure agreement, and the [accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/) sets out the reference and conditions. <!-- claim: FXS-ACCURACY -->

## Next steps

List the components the program needs, and mark which ones need a cuff or a blood sample. Then [talk to 3DLOOK about the body-measurement step](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/#form).
