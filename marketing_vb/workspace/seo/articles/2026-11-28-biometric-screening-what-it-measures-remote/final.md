---
slug: biometric-screening-what-it-measures-remote
product: fitxpress
section: full
status: edited
author: Assel Sekerova
primary_keyword: biometric screening
hub: Hub 5 Wellness Platforms
cluster: Biometric screening
intent: TOFU
target_words: 2000
word_count: 2201
editing_passes: 5
ai_density_before: 0.35
ai_density_after: 0.37
claims_used: [BIO-WAIST, BIO-BMI, BIO-COMP, BIO-OUT-OF-SCOPE, BIO-NO-INTERPRET, BIO-EMPLOYER-CALL, FXS-MEDICAL, FXS-LIFECYCLE, FXS-OUTPUTS, FXS-POPULATION, FXS-SPEED, FXS-DELIVERY, FXS-SCOPE, FXS-HIPAA, FXS-GDPR, FXS-IDS, BIO-TRUST-FAQ, FXS-REPEAT, FXS-ACCURACY]
claims_verified: [BIO-WAIST, BIO-BMI, BIO-COMP, BIO-OUT-OF-SCOPE, BIO-NO-INTERPRET, BIO-EMPLOYER-CALL, FXS-MEDICAL, FXS-LIFECYCLE, FXS-OUTPUTS, FXS-POPULATION, FXS-SPEED, FXS-DELIVERY, FXS-SCOPE, FXS-HIPAA, FXS-GDPR, FXS-IDS, BIO-TRUST-FAQ, FXS-REPEAT, FXS-ACCURACY]
changes_summary: |
  - Pass 1, citation dedup. Seven external sources were linked twice, once in a table cell and again in the body sentence that uses them (CDC BMI, NHLBI, AHA, CDC cholesterol, CDC A1C, MedlinePlus cholesterol, MedlinePlus glucose). Each now has one link, at the body sentence where the attribution is spelled out; the cells keep the source name as plain text. KFF, OPM and the MedlinePlus physical-exam page were already single. The accuracy framework stays linked in both FAQ 3 figure paragraphs on purpose (accuracy rule: every paragraph with a figure links the framework).
  - Source markers. The KFF marker now carries the 10 to 199 workers base and "method not reported". A new marker after the table covers the CDC A1C 3 months figure and dates every cell source (plan.md Sources table, fetched 2026-11-28).
  - KFF 61 percent (coordinator note 2). The paragraph ends "KFF does not report the method. Since 2023, though, its survey question has included take-home kits." The next one opens "Remote completion can mean a home blood kit or a home cuff reading as much as a phone scan", so the remote figure cannot read as phone scans.
  - Pass 2, flow. The intro gains its pain line (a screening day depends on in-person attendance, which remote and multi-site workforces make harder to arrange). Section 5 opens on a bridge from Section 4 ("At home, blood pressure still needs a cuff."). The privacy paragraph opens "Data handling is a separate question from program compliance.", which keeps the BAA sentence from reading against the no-HIPAA-compliance-claim sentence above it.
  - Pass 3 and 3d, voice and repetition. The table reading was a near duplicate of the intro reframe and the scope note; it now says which five components move to a phone and what the rest need. FAQ 1 no longer pastes the intro's KFF definition (the intro-to-FAQ-1 pair is gone). The pointer sentence "The business case ... is set out in beyond BMI" became a content sentence carrying the link. "BMI is only as good as those two inputs" (aphorism) became "Any error in either input carries into BMI." Section 8 states a position: the record join often takes more planning than the scan, because the results arrive from different systems; the pilot also shows how many employees need the alternative path. Cuts for length and repeats: the consent bullet's second sentence, the tobacco paragraph to one sentence, the two MedlinePlus sentences merged, one "height and weight".
  - Terminology 2.13, extended from the writer's H2 fix. The scope note said FitXpress "covers the body-measurement part" before listing BMI and composition; it now says "covers the body metrics" (the umbrella). The records sentence in "Where FitXpress fits" names body measurements, calculated metrics such as BMI, and body composition estimates; Short answer bullet 5 says measurements, calculated metrics, and estimates. OPM "obesity measured as BMI" became "obesity, assessed with BMI".
  - Table. The blood pressure cell gives the AHA's own terms ("recommends a validated, automatic upper-arm cuff"); the writer's "needs" overstated a recommendation. The body composition cell reads "Where a protocol names a reference method, that method stays" (the writer's "keeps it" had no clear referent). Expansions are written "per the National Heart, Lung, and Blood Institute (NHLBI)" in place of a comma inside brackets. The lead-in's third sentence is about collection methods and no longer repeats bullet 1's add-ons.
  - Writer departures, judged. (1) Section 4 H2 rename: kept, terminology 2.13. (2) Scope note without "This article": kept, the product-subject form is stronger. (3) OPM clause cut: kept. A positive restoration ("distinguishes that screen from diagnosis and treatment") hard-failed the detector's claims_discipline category on that word, and FAQ 1 already carries the screening-versus-exam distinction. (4) Table tightening: kept (LDL and HDL out, which avoids two unexpanded acronyms; the corrective "Estimates, not a reference method" replaced), with the fixes above. (5) Bullet 4: kept. The waist claim is stated four times elsewhere, FitXpress (3DLOOK) is still named inside the AEO answer, and the AHA wording lives in the table and Section 5. (6) Positive boundary "Interpretation stays with ...": kept, it avoids a third negative BIO-NO-INTERPRET.
  - Pass 4. Banned words 0. Every abbreviation is expanded at first use (OPM, A1C, CDC, NHLBI, AHA, BMR, API, SDK, ADA, GINA, EEOC, HIPAA, BAA, GDPR); BMI and US stay bare. FAQ 2 is rebuilt as one "Neither ... nor" sentence and a separate smoking-status sentence. Every number traces: KFF 22, 43, 61, 2023, 2025; CDC 3 months; FXS-SPEED; FXS-OUTPUTS 80+; FXS-REPEAT and FXS-ACCURACY in the accuracy-formulations 5 short forms. The primary keyword is in the H1 and two H2s.
  - Links, curl 2026-11-28. 15 of 18 URLs return 200. The three CDC pages return 403 to curl from the VPS (bot block; the planner fetched them the same day). The OPM page returns 200 but serves a script shell with no text, so its wording could not be rechecked from here. The landing carries id="form". The AHA wording was checked live ("less reliable readings", "has been validated").
  - QC fix pass (seo-qc 19/20, coordinator 2026-11-28). (1) Boundary repeats cut. BIO-OUT-OF-SCOPE is stated plainly once in the body, as one sentence at the end of Section 5 (its second sentence went). The scope note and the Section 7 boundary are unchanged. Cut as repeats: the no-interpretation clause in Short answer bullet 5 (the bullet is now one clause), the four "Outside FitXpress" table cells, the BMI H3 line on who decides what a value means, "FitXpress is not part of that step" in the review bullet, and "photos cannot produce one" in Section 5. The blood pressure row moves the AHA recommendation into Notes, and its phone cell says a home cuff reading can be entered. (2) The opening leads with the problem ("A single biometric screening day assumes every employee can attend, which remote and multi-site employees often cannot."), then the KFF definition; the KFF source marker is unchanged. (3) The Section 8 sales-path lines are removed, so the section ends on the record-join position. (4) word_count synced to the lint count, 2,201. The two image lines the coordinator added are untouched.
self_check: |
  - What still read as machine text after the first rewrite: Section 4 opened on a line that said nothing ("Each body component changes in its own way at home"); the table reading closed on a clipped triple ("Each of the rest keeps its own device, sample, or question"); two neighbouring Section 5 paragraphs opened on "Blood pressure"; and the page described everything and judged nothing.
  - Fixed: the Section 4 opener now says which components become typed entries and which come from the scan or a calculation; the reading names a cuff, a sample, or a question; Section 5 opens "At home, blood pressure still needs a cuff"; Section 8 takes a position on where a hybrid pilot needs the most planning.
  - After the QC pass: the boundary sits in three places by design, the scope note, one sentence at the end of Section 5, and the Section 7 paragraph. The remaining near-duplicate pairs (L52~L118 0.70, L52~L138 0.60) are exactly those three. Short answer bullet 2 still pairs with the scope note (0.59), because the bullet has to stand alone as an extractable answer.
  - Gate numbers (after the QC fix pass): article_lint PASS 10/10; sentence length mean_words 13.5, p90 21, over_25 0 (0.0%), over_35 0; detector CLEAN, density 0.37 per 1,000 words (one soft "serve as" inside the approved accuracy FAQ form), rhythm_variation 0.59; prose words 2,201 by the lint count including the table and image alts, about 1,944 without the table, against a target of 2,000; early CTA at 24.6% of body words.
---

# What Is a Biometric Screening? What It Measures and What a Phone Can Capture

By Assel Sekerova

## Biometric screening in employer wellness programs

![Phone with FitXpress body scan results next to a blood pressure cuff and home blood test kit](images/what-is-a-biometric-screening-phone-scan-results-cuff-kit.webp)

A single biometric screening day assumes every employee can attend, which remote and multi-site employees often cannot. The usual format puts a scale, a tape measure, a blood pressure cuff, and a blood draw in one place on one date.

KFF, the health policy research organization, defines a biometric screening as a health examination that looks at a person's key health metrics. Its [Employer Health Benefits Survey](https://www.kff.org/health-costs/report/2025-employer-health-benefits-survey/) names cholesterol, BMI, blood pressure, and blood glucose. The aim is to assess general health and to identify risk factors. A [US Office of Personnel Management (OPM) fact sheet](https://www.opm.gov/policy-data-oversight/worklife/health-wellness/fact-sheets/workplace-health-screenings-fact-sheet/) describes worksite biometric testing as a screen for potential medical concerns.

Among firms offering health benefits in 2025, KFF found that 22% of firms with 10 to 199 workers offered a biometric screening. Among larger firms, the share was 43%. Of the firms that offer one, 61% allow employees to complete it remotely. KFF does not report the method. Since 2023, though, its survey question has included take-home kits. <!-- claim: external, source: KFF 2025 Employer Health Benefits Survey, published 2025-10-22, fetched 2026-11-28 (22% of firms with 10 to 199 workers and 43% of larger firms, among firms offering health benefits; 61% remote among firms offering a screening, Figure 12.4, method not reported; 2023 question change to include take-home kits) -->

Remote completion can mean a home blood kit or a home cuff reading as much as a phone scan. Which method fits depends on what each component needs: the body itself, a cuff, or a blood sample. [AI body data for wellness platforms](https://3dlook.ai/content-hub/ai-body-data-wellness-platforms/) covers how wellness programs use body data beyond screening.

**Scope note.** FitXpress covers the body metrics in a biometric screening. Waist circumference is measured from two photos, BMI is calculated from height and weight, and body composition comes as estimates. <!-- claim: BIO-WAIST --> <!-- claim: BIO-BMI --> <!-- claim: BIO-COMP --> Blood pressure and all blood tests, including cholesterol and glucose, are out of scope. <!-- claim: BIO-OUT-OF-SCOPE --> FitXpress does not interpret results, assign health risk, or automate a reward or eligibility decision. <!-- claim: BIO-NO-INTERPRET --> Wellness-program compliance and incentive design stay with the employer and its counsel. <!-- claim: BIO-EMPLOYER-CALL --> FitXpress is not a medical device. <!-- claim: FXS-MEDICAL -->

## Short answer

- **What does a biometric screening consist of?** A screening usually covers height, weight, BMI, and blood pressure. It also includes blood values such as cholesterol, glucose, or hemoglobin A1C (A1C). Some programs add waist circumference or a tobacco question. KFF's survey does not count smoking status as biometric screening.
- **Which parts can a phone capture?** The body measurements and the values built on them. Height is typed in, and weight comes from a home scale or self-report. A two-photo scan captures waist circumference, BMI follows from height and weight, and body composition arrives as estimates. <!-- claim: BIO-WAIST --> <!-- claim: BIO-BMI --> <!-- claim: BIO-COMP -->
- **Which parts need something else?** Blood pressure needs a cuff. Cholesterol, glucose, and A1C need a blood sample. The sample is drawn at a lab or a screening event, or taken by finger prick with a home kit for some tests.
- **How can employers run biometric screening remotely?** As a hybrid. Body measurements run on the employee's phone with body-scanning software such as FitXpress (3DLOOK). Blood pressure comes from an automatic upper-arm cuff at home or at a screening event. Blood work goes through a lab visit, a home collection kit, or an onsite event.
- **Who interprets the results?** The screening provider or the program's clinicians.

If you are planning the body-measurement step, see how FitXpress supports [body measurements for employee wellness programs](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/).

## What a biometric screening includes, component by component

What is included in a biometric screening varies by program. OPM lists blood pressure, cholesterol, diabetes, and obesity, assessed with BMI. Each component has a usual collection method, and some of those methods also work at home.

![Biometric screening components by collection channel](images/biometric-screening-components-phone-cuff-blood-sample.webp)

| **Component** | **How it is usually collected** | **From a phone at home?** | **Notes** |
|---|---|---|---|
| Height | Measured by staff at an event or clinic | Entered by the person | FitXpress takes height as an input and does not measure it |
| Weight | Scale at the event or clinic | Entered from a home scale or self-report | Used with height to calculate BMI |
| BMI | Calculated from height and weight | Yes, calculated | The Centers for Disease Control and Prevention (CDC) calls BMI a screening measure, read with other factors |
| Waist circumference | Tape just above the hip bones, read after breathing out, per the National Heart, Lung, and Blood Institute (NHLBI) | Yes: a self-measured tape, or two photos with FitXpress | The program confirms its waist definition |
| Body composition (body fat percentage, lean mass) | Not in the KFF or OPM definitions; added by some programs | Yes, as estimates from two photos with FitXpress | Where a protocol names a reference method, that method stays |
| Blood pressure | Cuff reading at the event or clinic | Not from a photo; a home cuff reading can be entered | The American Heart Association (AHA) recommends a validated, automatic upper-arm cuff |
| Cholesterol (lipid profile) | Blood draw (CDC) | Only with a home kit that uses a finger prick (MedlinePlus) | May require fasting (CDC) |
| Glucose or A1C | Blood sample from a vein (MedlinePlus) | Finger-prick meters exist for glucose | A1C reflects average blood sugar over the past 3 months and needs no fasting (CDC) |
| Tobacco status | A questionnaire item or a separate test | An answer can be given online | Not counted as biometric screening in KFF's survey |

<!-- claim: external, source: CDC A1C Test for Diabetes and Prediabetes, page dated 2024-05-15, fetched 2026-11-28 (A1C reflects average blood sugar over the past 3 months; no fasting needed). Other cells: CDC Adult BMI Categories 2024-03-19; NHLBI Aim for a Healthy Weight updated 2025-12-11; AHA Home Blood Pressure Monitoring reviewed 2025-08-14; CDC Testing for Cholesterol 2024-05-15; MedlinePlus Cholesterol Levels 2024-10-15; MedlinePlus Blood Glucose Test 2024-12-30; KFF 2025 EHBS; all fetched 2026-11-28, linked at the body sentences below -->

Height, weight, BMI, waist circumference, and body composition describe the body itself, and all five can move to a phone at home. The remaining components each need a cuff, a sample, or a question.

## What a phone can capture: measurements, calculated metrics, and estimates

At home, height and weight become typed entries; the other three come from the scan or a calculation.

### Height and weight

At a screening event, staff measure height and weigh the person on a scale. At home, the person enters height, along with a weight from a home scale or from memory. Any error in either input carries into BMI. FitXpress uses those entered values, together with the two photos. <!-- claim: FXS-LIFECYCLE --> A program that requires a weight taken by staff keeps that step in its protocol.

### BMI

BMI is calculated from height and weight, onsite or at home. <!-- claim: BIO-BMI --> The [CDC](https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html) calls BMI a screening measure and says it should be considered with other factors when assessing health. FitXpress returns BMI as a calculated metric, the same output used in [BMI verification](https://3dlook.ai/for-bmi-verification/). <!-- claim: FXS-OUTPUTS -->

### Waist circumference

The [NHLBI](https://www.nhlbi.nih.gov/health/heart-healthy-living/healthy-weight) links a larger waist to a higher risk of heart disease and type 2 diabetes, which is one reason programs measure it. Its protocol is short. The person stands, the tape goes around the middle just above the hip bones, and the reading is taken just after breathing out. At home, a self-measured reading depends on where the person places the tape.

FitXpress measures waist circumference from two photos, front and side. <!-- claim: BIO-WAIST --> It is one of 80+ body measurements, which include circumferences, lengths, and widths. <!-- claim: FXS-OUTPUTS --> Before comparing scan values with tape readings, the program confirms that the waist definition matches its own protocol.

![Waist measured, BMI calculated, body fat estimated on a 3D model](images/biometric-screening-waist-bmi-body-fat-phone.webp)

### Body composition estimates

Body composition is not in the KFF or OPM definitions. Some programs add it to look [beyond BMI](https://3dlook.ai/content-hub/beyond-bmi-business/) at how body weight divides between fat and lean mass. FitXpress returns body fat percentage, lean mass, and fat mass as estimates, and basal metabolic rate (BMR) as a calculated metric. <!-- claim: BIO-COMP --> <!-- claim: FXS-OUTPUTS --> A program whose protocol names a reference method for body composition keeps that method.

## What still needs a cuff, a lab, or a kit

At home, blood pressure still needs a cuff. The [AHA](https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home) recommends an automatic, cuff-style, upper-arm monitor that has been validated. It does not recommend wrist or finger monitors, which it says give less reliable readings. The program collects the employee's reading from that cuff.

Cholesterol is checked with a lipid profile. According to the [CDC](https://www.cdc.gov/cholesterol/testing/index.html), the test needs a blood draw and may require fasting. Glucose and A1C also need a blood sample, and the CDC notes that the [A1C test](https://www.cdc.gov/diabetes/diabetes-testing/prediabetes-a1c-test.html) needs no fasting.

Some of these tests have home versions. [MedlinePlus](https://medlineplus.gov/lab-tests/cholesterol-levels/) describes at-home cholesterol kits that collect a drop of blood with a finger prick, and home [glucose meters](https://medlineplus.gov/lab-tests/blood-glucose-test/) work the same way.

Tobacco status, where a program includes it, is an online questionnaire answer or a separate test.

Blood pressure, cholesterol, glucose, and other blood tests are out of scope for FitXpress. <!-- claim: BIO-OUT-OF-SCOPE -->

## How employers combine phone, kit, and onsite steps

A remote screening is usually a hybrid, with each component sent to the channel that can collect it. A program can run it in five steps.

![Five steps of a hybrid biometric screening](images/hybrid-biometric-screening-five-steps.webp)

- **Invitation and consent.** The program tells employees what is collected, why, and who sees the results.
- **Body measurements by phone.** The employee completes a guided two-photo scan and enters height and weight. Results go to the program's own system.
- **Blood pressure.** The employee enters a home cuff reading, or staff take one at an onsite event.
- **Blood work.** The employee visits a lab, uses a home collection kit, or attends an onsite biometric screening event.
- **Review and follow-up.** The screening provider or the program's clinicians review results and handle follow-up.

FitXpress was not specifically trained on data representing people with physical disabilities, and its measurement performance has not been established for this population. This matters when a disability affects the standard standing pose or capture sequence. In those cases, the program needs a documented alternative measurement path. <!-- claim: FXS-POPULATION --> For those employees, the path can be an onsite or staff-taken measurement.

## Where FitXpress fits

FitXpress runs the scan from two photos, front and side, and returns structured outputs in under 45 seconds. <!-- claim: FXS-SPEED --> The program receives body measurements, calculated metrics such as BMI, and body composition estimates as timestamped records. Delivery runs through the application programming interface (API) and software development kit (SDK) into the employer's or wellness vendor's own platform. The FitXpress Admin Panel is an optional interface for monitoring and exporting results, and it does not replace integration. <!-- claim: FXS-DELIVERY -->

Interpretation stays with the screening provider and the program's clinicians. <!-- claim: BIO-NO-INTERPRET --> FitXpress does not independently determine a diagnosis, employment eligibility, insurance eligibility, or any other high-impact individual decision. <!-- claim: FXS-SCOPE --> Rewards tied to body data run as a separate workflow, [wellness rewards verification](https://3dlook.ai/content-hub/wellness-rewards-verification-employers-insurers-using-ai-3d-body-scanning/).

FitXpress makes no wellness-program compliance claim under the Americans with Disabilities Act (ADA) or the Genetic Information Nondiscrimination Act (GINA). The same holds for Equal Employment Opportunity Commission (EEOC) rules and the Health Insurance Portability and Accountability Act (HIPAA). Incentive design for a wellness program is the employer's call, made with counsel. <!-- claim: BIO-EMPLOYER-CALL -->

Data handling is a separate question from program compliance. FitXpress can support HIPAA-governed deployments where 3DLOOK acts as a business associate under an executed business associate agreement (BAA), where applicable. <!-- claim: FXS-HIPAA --> In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under the General Data Protection Regulation (GDPR). <!-- claim: FXS-GDPR --> Scan records are associated with anonymized, randomly generated IDs; 3DLOOK cannot identify a specific individual from stored scan records. <!-- claim: FXS-IDS --> Storage, retention, and deletion answers are in the [FitXpress data, privacy, security and regulatory FAQ](https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/). <!-- claim: BIO-TRUST-FAQ -->

## Before moving the body-measurement step to a phone

Home conditions differ from a screening room. Lighting, clothing, and phone angle vary from one employee to the next, and each can affect a scan.

A pilot can start with a small group of employees scanning on their own phones. The program then compares the waist definition and the returned outputs with its protocol. The pilot also shows how many employees need the alternative measurement path.

The screening provider and the program agree how body measurements and blood results reach the same employee record. In a hybrid screening, that join often takes more planning than the scan itself, because the two sets of results arrive from different systems.

## FAQ

### Is a biometric screening the same as a physical?

No. In KFF's definition, a biometric screening records a set list of health metrics, such as blood pressure and cholesterol. In a [physical examination](https://medlineplus.gov/ency/article/002274.htm), a health care provider checks the body to determine whether there is a physical problem. Pre-employment and fitness-for-duty exams are a separate process again, covered in [pre-employment and fitness-for-duty screening](https://3dlook.ai/content-hub/occupational-health-screening-software/).

### Does a biometric screening test for drugs?

Not by the common definitions. Neither the KFF definition nor the OPM fact sheet lists drug tests. KFF's survey also leaves smoking status out. Drug testing, where an employer uses it, runs as a separate program.

### How accurate are body measurements taken from phone photos?

What counts as adequate performance depends on how the measurements will be used. 3DLOOK's published figures compare FitXpress with expert tape measurements, which serve as the reference. The relevant question is whether the reported error and repeatability are suitable for the intended workflow.

Repeatability testing used a real-world customer dataset with five scans per participant. For most of the evaluated measurements, typical scan-to-scan differences remained below 1 cm. The [3DLOOK body-scanning accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/) describes the test conditions. <!-- claim: FXS-REPEAT -->

A separate validation compared FitXpress measurements with expert pattern-maker tape measurements. Across the evaluated body measurements, reported accuracy was approximately 96-97%, with a typical absolute error of 1.5-2.0 cm depending on the body part. Detailed methodology is available under a non-disclosure agreement, and the [accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/) sets out the reference and conditions. <!-- claim: FXS-ACCURACY -->

## Next steps

List the components the program needs, and mark which ones need a cuff or a blood sample. Then [talk to 3DLOOK about the body-measurement step](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/#form).
