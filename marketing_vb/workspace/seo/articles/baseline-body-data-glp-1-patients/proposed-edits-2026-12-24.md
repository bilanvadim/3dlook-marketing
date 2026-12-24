# Proposed edits, 2026-12-24

baseline-body-data-glp-1-patients. Status: proposed, Asselya decides. final.md keeps the text of Version 2 in the Google Doc.
final-with-proposed-edits.md has all six applied. Structure, title, meta, links, and CTAs stay the same.

## 1. Short answer, bullet "Source"

BEFORE
Measured, self-reported, calculated, and estimated values carry different labels.

AFTER
Measured and self-reported values carry different labels. Calculated and estimated values are marked too.

WHY
The repo lint fails this sentence: it reads three adjectives in a row as an AI-style triad. Any wording without the triad works.

## 2. Write one capture protocol, steps 3 to 5

BEFORE
3. **Enter details.** Height and gender for the scan, with the height checked against the chart first.
4. **Capture.** Front and side photos, following the on-screen guidance.
5. **Record weight.** A same-day scale reading where one is available, with its source noted. Without a scale, staff follow the clinic's approved alternative and label the value as self-reported or estimated.

AFTER
3. **Record weight.** A same-day scale reading where one is available, with its source noted. Without a scale, staff follow the clinic's approved alternative and label the value as self-reported or estimated.
4. **Enter details.** Height and gender for the scan, with the height checked against the chart first. A scale weight is entered too where one is available, because body composition estimates use it. Later scans keep the same weight source.
5. **Capture.** Front and side photos, following the on-screen guidance.

WHY
The live privacy FAQ says weight is used to produce body composition outputs. With the weight recorded after the scan, a clinic that has a scale reading would still get estimates based on a predicted weight. The last sentence keeps the baseline and later scans comparable.

## 3. Decide when a baseline is accepted, fourth check

BEFORE
Where a scan is used, it was processed successfully and met the clinic's capture requirements for pose, framing, and clothing.

AFTER
Where a scan is used, its processing status shows success, and the patient or a staff member has confirmed that the clothing instructions were followed.

WHY
Our approved wording for the returned record is processing status and timestamps, without pose, framing, or clothing results. Photos are deleted immediately after processing, or within 30 days under a customer-specific policy. For a remote scan, staff would have nothing to check the original item against.

## 4. Where FitXpress fits in the baseline, first paragraph

BEFORE
Every patient who scans follows the same guided flow, and Real-Time Pose Validation pauses capture until pose and framing requirements are met.

AFTER
Every patient who scans follows the same guided flow, and Real-Time Pose Validation gives pose and framing guidance during capture.

WHY
tech-spec.md asks for the softer wording on new pages until product confirms "pauses capture until". The live GLP-1 record article uses the softer wording. The live weight-loss article still has the stronger one, so product should confirm which is right.

## 5. Where FitXpress fits within clinical assessment, last paragraph

BEFORE
its measurement performance has not been established for this population. In these cases, the clinic needs a documented alternative measurement path.

AFTER
its measurement performance has not been established for this population. This matters when a disability affects the standard standing pose or capture sequence. In those cases, and outside the evaluated ranges, the clinic needs a documented alternative measurement path.

WHY
This is the approved wording, used in the GLP-1 record, telehealth, and progress photos articles. Without the middle sentence, the text sends every person with a physical disability to another method.

## 6. Roll out the protocol across sites, last part

BEFORE
Body photos and measurements can be personal health data.

AFTER
Body photos and measurements can be personal data.

WHY
The privacy FAQ says that photos and measurements can be personal data. The progress photos article uses the same wording.
