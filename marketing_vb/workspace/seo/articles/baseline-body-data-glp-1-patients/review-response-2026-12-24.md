# Review response: external review, 2026-12-24

Review score: 8.5/10, approve after targeted revisions. Changes are in Version 2 (2,240 words after the second review). Version 1 is unchanged.

## Applied

- **R1. Operational value.** New paragraph in the short answer. The gains are worded as "can reduce", because we have no measured figures for them. "Fewer manual steps" is left out for the same reason.
- **R2. FitXpress as the enabler.** The product now standardizes the capture step, in the short answer, the product section, and Next steps.
- **R3. Capture quality.** Fifth acceptance check added: pose, framing, and clothing.
- **R4. Patients without a scale.** The protocol step, the BMI rule, and the FAQ now separate measured, self-reported, and estimated weight.
- **R6. Limitations.** One H3, "Where FitXpress fits within clinical assessment". The strength and function note moved there from the methods section. Accuracy and population wording is unchanged.
- **R7, R8, R9.** BMI source label, staff time as a fourth number, and the iliac crest wording are in.
- **Outputs.** Body fat percentage, fat mass, and lean mass are now named.

## R5. Product checks

- **Scan inputs: settled.** The API documentation requires height and gender. Weight and age are optional, and weight is estimated when it is not entered.
- **Scan ID, status, and timestamps: confirmed** in the API documentation.
- **Body Progress on the Pro plan: confirmed** on the pricing page. The 3D body model is on both plans.
- **Under 45 seconds, photo retention: match** the approved wording and the live pages.
- **Height is not verified: kept.** The API documentation does not mention height verification. Our 23 December review notes say it is planned for 2027.
- **Two scans, one person: kept.** The privacy FAQ says that 3DLOOK does not confirm this.
- **Staff-assisted capture: not confirmed as a routine flow.** The live FAQ lists it only as a fallback, and Version 2 now says only that.

## Where we differ

- **"Remote and in-person intake" (R2).** Version 2 says "remote", because in-clinic scanning is not confirmed as a standard flow. If product confirms it, one phrase changes.
- **"Measurement quality" (R3).** Left out. Clinic staff have no way to check it on a single scan.
- **Clothing Detector (R3).** Not named. Our 24 November review rule keeps it out of new pages.
- **"What FitXpress does not do" (R6).** Kept as a bold label under the new heading, because our workflow requires that section.
- **Product visual (R10).** Not added. FitXpress is white-label, and our image rules exclude product screens.

## Status of open items

- **Staff-assisted capture:** settled from the live pages. FitXpress is described as remote self-capture, and assisted capture is only a fallback.
- **Input limits:** the API accepts heights of 145 to 220 cm and weights of 40 to 200 kg. The published evaluation range is 150 to 220 cm and 38 to 210 kg. Settled: the published evaluation range stays.
- **Cover color:** warm stone, chosen by Asselya after the feed mock-up.
- **Repo checks:** not run, because GitHub access is off.

## Second review, 2026-12-24

Review score: 9.3/10, approved for publication with minor corrections, applied in place.

- **BMR.** Calculated when age is provided (API documentation).
- **Estimated weight.** Only where the clinic's protocol permits it, recorded separately.
- **Acceptance check.** A scan has to be processed successfully.
