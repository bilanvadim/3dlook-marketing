# How Weight-Loss Clinics Can Standardize Baseline Body Data for GLP-1 Patients

## Why baseline body data for GLP-1 patients varies

*(Cover) Concept: an intake card marked "Baseline" with a date and three labeled sources (scale, tape, phone scan), beside a flat, neutral body outline. Headline: "One Baseline Protocol for Every Patient". No figures, no before-and-after pair, no product screen.*

Two patients join the same weight-loss clinic in the same week. One is weighed at the front desk in shoes and a jacket. The other types a remembered weight into an online form. Both numbers are saved as "starting weight", and every later result will be measured against them.

The gap between those two entries can be larger than it looks. In a [2005 Canadian survey of 4,567 respondents](https://www150.statcan.gc.ca/pub/82-003-x/2008002/article/10569-eng.htm), women under-reported their weight by an average of 2.5 kg and men by 1.8 kg. Under-reporting was greatest among respondents with obesity.

Glucagon-like peptide-1 (GLP-1) treatment makes the starting point matter more, because the body can change quickly once medication begins. A missed baseline cannot be recreated later. The clinic needs one written protocol that states when the baseline is taken, how, and by whom.

**Scope note.** The topic is the first set of body measurements a clinic records for a GLP-1 patient. Eligibility checks are a separate process, covered in the guide to [online pharmacy BMI verification](https://3dlook.ai/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/). Surgical intake has its own requirements, described in [bariatric pre-qualification](https://3dlook.ai/content-hub/bariatric-pre-qualification-mobile-3d-body-scanning/). Prescribing, lab work, and clinical assessment remain with the clinic's clinicians. FitXpress is not a medical device.

## Short answer: what a standard baseline defines

A clinic can standardize baseline body data by fixing five decisions before the first patient is measured:

- **Timing.** The baseline is captured in a set window before the first dose.
- **Method.** Each data point has one approved method, used again at follow-up.
- **Source.** Measured, self-reported, calculated, and estimated values carry different labels.
- **Conditions.** Clothing, equipment, and position are written down for clinic and home captures.
- **Acceptance.** A named person confirms that the baseline is usable or requests a repeat.

3DLOOK's FitXpress can supply the scan part of that baseline. It provides [body composition tracking for GLP-1 programs](https://3dlook.ai/fitxpress/for-glp-1-programs/) from two guided smartphone photos, taken by the patient at home or with help from staff. Results arrive through an application programming interface (API) or a software development kit (SDK).

See how a baseline scan and later check-ins would fit the clinic's schedule. [Explore FitXpress for GLP-1 programs](https://3dlook.ai/fitxpress/for-glp-1-programs/)

## Set the baseline window before the first dose

A baseline describes the patient before treatment. Once doses begin, the same measurements describe a patient who is already changing.

The [STEP 4 trial of semaglutide](https://pmc.ncbi.nlm.nih.gov/articles/PMC7988425/) shows the scale of the problem. Its 803 randomized participants had already lost a mean of 10.6% of their body weight during a 20-week run-in on the medication. A first measurement at week 20 would have left that change out of the record. Results in routine care differ from trial results, but the risk of a late baseline is the same.

The window needs a start and an end. The clinical lead decides how many days before the first dose a measurement stays valid. If the medication is delayed beyond that window, the baseline is repeated.

One event should trigger the capture. Useful options are the completed intake form, the prescriber's approval, or the shipping of the first dose. The trigger should be a step that every patient passes through, at every site and online.

### Patients who arrive already on a GLP-1 medication

Some patients transfer from another provider, and their true starting point is in the past. The clinic can record two separate entries:

- **Pre-treatment values from an earlier provider,** with the date, the source, and the method, if known.
- **The clinic's own first capture,** labeled "on-treatment starting point", with the date treatment began.

Outcome reports should keep these patients in their own group. Mixing them with pre-dose baselines makes the average change harder to interpret.

## Choose one method and one source for each data point

Two correct measurements can still disagree. Waist circumference is the clearest case, because recognized protocols place the tape at different points. The World Health Organization (WHO) protocol uses the midpoint between the last rib and the top of the hip bone. The National Institutes of Health (NIH) protocol uses the top of the hip bone.

[Statistics Canada compared the two](https://www150.statcan.gc.ca/n1/pub/82-003-x/2012003/article/11707-eng.htm) on the same people in a 2009 to 2011 survey. The NIH values were higher by an average of 2.2 cm in women and 0.8 cm in men. A clinic that changes protocol between intake and month three could record that difference as progress or as a setback.

The clinic can prevent this with one written rule per data point. The rules here are examples to adapt.

| Data point | What the clinic decides | Example of a written rule |
|---|---|---|
| Weight | Which scale, and what the patient wears | Clinic scale, light clothing, no shoes, empty pockets |
| Height | Who measures it, and when it is checked again | Measured once by staff; a self-reported height is labeled |
| Waist by tape | Which landmark is used | One named protocol at every site, with the tape level |
| Waist by scan | Whether it is kept apart from tape values | Stored in its own field and compared only with later scans |
| Body composition | Which method follows the patient over time | The same method at baseline and follow-up, labeled as an estimate where it is one |
| BMI | Which height and weight feed the calculation | Calculated from the values in the same baseline entry |

Height deserves particular care. It feeds the BMI calculation and the outputs of a phone scan, and FitXpress does not verify the height a patient enters. One wrong entry at intake can carry through every later comparison.

Body composition is also where clinical guidance reaches beyond weight. A [2025 joint advisory from four medical and nutrition societies](https://pmc.ncbi.nlm.nih.gov/articles/PMC12125019/) includes muscle strength, function, and body composition in the assessment for GLP-1 patients. For muscle mass, it suggests that clinicians consider methods such as bioelectrical impedance analysis (BIA) or dual-energy X-ray absorptiometry (DXA). A phone scan does not test strength or function, and those checks stay in the clinical exam.

Readings from different methods need separate trend lines. The full set of fields for later check-ins is covered in [what body data belongs in a GLP-1 patient progress record](https://3dlook.ai/content-hub/glp-1-patient-progress-record-body-data/).

## Write one capture protocol for the clinic and the home

A hybrid program measures some patients in person and others remotely. Both groups need the same instructions, in words that a new staff member or a patient can follow without help.

The protocol can fit on one page:

1. **Prepare.** Close-fitting clothing and no shoes.
2. **Set up.** Enough clear floor space, even indoor light, and a phone on a stable surface.
3. **Enter details.** Height and other required details, checked against the chart before capture.
4. **Capture.** Front and side photos, following the on-screen guidance.
5. **Weigh.** A scale reading on the same day, with its source noted.
6. **Record.** The date, the location, and the version of the instructions used.

The version number matters when the instructions change. Baselines taken under version one and check-ins taken under version two may not be directly comparable, and the record should show it.

Some patients will need another route. The options include a second guided attempt, a capture assisted by staff, or an in-clinic measurement. The [capture quality and user experience FAQ](https://3dlook.ai/content-hub/fitxpress-capture-quality-user-experience-faq/) describes how the guided flow handles position and framing.

## Decide when a baseline is accepted

An incomplete baseline often goes unnoticed until the first follow-up, when it is too late to repeat. A short acceptance check closes that gap. Before the first dose, a named staff member confirms four points:

- Every required field is filled, and each value has a source label.
- The capture date falls inside the window.
- The entered height matches the chart.
- The weight is plausible beside the intake form, and any large mismatch has been discussed with the patient.

A mismatch is a reason to measure again. It does not show that the patient reported something wrongly on purpose. Clinics that need a second source for a self-reported weight can add [weight and BMI verification](https://3dlook.ai/for-bmi-verification/) as its own step.

Once accepted, the baseline should be locked. A correction gets a new entry with a reason, and the original stays visible. This protects later reports from a starting point that was changed without a trace.

Staff also need to know how much of a later change can be read. That depends on the size of the change and on repeatability. In 3DLOOK's internal repeatability testing on a real-world customer dataset, each participant had five scans. For most of the evaluated measurements, typical scan-to-scan differences remained below 1 cm. The [mobile body scanning accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/) describes the test conditions, and detailed methodology is available under a non-disclosure agreement.

## Where FitXpress fits in the baseline

FitXpress gives clinic and home patients the same guided capture. Real-Time Pose Validation provides pose and framing guidance while the photos are taken. A scan takes under 45 seconds from the photos to structured results.

Each scan returns 80+ body measurements, a 3D body model, and body composition estimates. BMI and basal metabolic rate (BMR) are calculated metrics. A timestamp and a scan ID come with the record, and the clinic links that ID to its own patient file.

At follow-up, the clinic picks the later scan to read against the baseline. On the FitXpress Pro plan, Body Progress tracking compares the two as 3D models. The optional FitXpress Admin Panel gives teams without their own dashboard a place to view and export results.

A separate internal validation compared FitXpress measurements with expert pattern-maker tape measurements. Across the evaluated body measurements, reported accuracy was approximately 96-97%, with a typical absolute error of 1.5-2.0 cm depending on the body part. These figures describe body measurements only. The [accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/) explains how to judge whether that is adequate for a given use. 3DLOOK's accuracy claims have not been peer-reviewed or externally validated through a third-party clinical study.

### What FitXpress does not do

- It does not decide eligibility, treatment, or medication.
- It does not determine whether two scans belong to the same person. The clinic confirms identity.
- It is not equivalent to DXA, BIA, or a calibrated scale when the workflow, protocol, or regulatory standard requires those methods.
- It does not show how much of a weight change was muscle. Its lean mass value is an estimate.

The evaluated population covered ages 16 to 78, heights of 150 to 220 cm, and weights of 38 to 210 kg. Performance outside those ranges has not been characterized. FitXpress was also not specifically trained on data representing people with physical disabilities, and its measurement performance has not been established for this population. In these cases, the clinic needs a documented alternative measurement path.

## Roll out the protocol across sites

A protocol works when every site applies it the same way. One site and one patient group are enough for a first test:

- **Name an owner.** One person approves the instructions and every new version.
- **Train on real captures.** Two staff members measure the same volunteer separately and compare the results.
- **Set consent and access.** Patients are told what is captured, who can see it, and what the alternative is.
- **Track three numbers.** Count the share of patients with an accepted baseline before the first dose, the share that needed a repeat, and the most common missing field.

Body photos and measurements can be personal health data. FitXpress can support deployments governed by the Health Insurance Portability and Accountability Act (HIPAA) where 3DLOOK acts as a business associate under an executed business associate agreement (BAA), where applicable. 3DLOOK deletes scan photos immediately after processing, or within 30 days under a customer-specific policy. A clinic that keeps its own copies sets its own retention rule. The [FitXpress data, privacy, and security FAQ](https://3dlook.ai/content-hub/fitxpress-data-privacy-security-regulatory-faq/) covers storage and deletion.

The wider case for structured tracking in medication-supported programs is set out in the [GLP-1 market overview](https://3dlook.ai/content-hub/glp-1-market/).

## FAQ

### What should a clinic do if the baseline was missed?

Record the first available measurement as an on-treatment starting point, with the number of weeks since the first dose. Ask the patient or the referring provider for earlier documented values, and keep those in a separate entry. The clinic should not estimate a baseline from memory.

### Can a self-reported weight serve as the baseline?

It can be kept as a labeled value when nothing else is available. A scale reading taken under the clinic's protocol is a stronger reference. If a patient has no scale at home, a pharmacy or clinic visit before the first dose can supply one.

### Does a change of medication or dose need a new baseline?

The original baseline stays in place as the reference for the whole course of care. A clinic can add a dated milestone capture at the change and report both comparisons. The clinical lead decides which changes call for one.

### Can a phone scan be compared with a tape measurement from intake?

They should be kept apart. The two methods locate and calculate a circumference differently. A clinic that moves from tape to scan can record both on the same day once, then follow the scan series from that date.

## Next steps

Pull ten recent GLP-1 patient files and check the first entry in each. Note the date against the first dose, the method, and the source of every value. The gaps show which of the five decisions to write down first.

FitXpress can give clinic and home patients the same guided capture for the scan part of the baseline. [Book a FitXpress demo](https://3dlook.ai/fitxpress/for-glp-1-programs/#form) to see how it would work in the clinic's intake flow.

Further reading:

- [7 body composition and progress-tracking tools for remote GLP-1 clinics](https://3dlook.ai/content-hub/top-7-remote-body-composition-tools-glp-1-clinics/)
- [Body composition testing: DXA (DEXA), BIA, 3D scanning, tape and calipers compared](https://3dlook.ai/content-hub/how-to-measure-body-composition/)
- [How AI body scanning supports more consistent telehealth documentation](https://3dlook.ai/content-hub/telehealth-documentation-ai-body-scanning/)
