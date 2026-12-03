# Use Case: FitXpress — Online Pharmacy BMI Verification

## The pain we remove
Online pharmacies dispensing weight-loss medication rely on self-reported weight and BMI. Misuse risk, regulatory pressure, and audit findings.

## Why now
Regulators (especially UK GPhC, US FDA monitoring) are scrutinizing online weight-loss prescribing. Legitimate pharmacies need verifiable eligibility.

## What FitXpress is here
2-photo scan inside the order flow — verifies BMI before dispensing. Smart Scales detects mismatch between self-report and AI estimate.

## The two arguments (Vadim, 2026-12-03)
1. **Standardized photos, faster review.** The SDK's Real-Time Pose Validation and anti-fraud live human validation make every submission a standardized photo set: same pose, framing and distance, taken live by a person in the capture flow. The prescriber reviewing the photos compares like with like, which cuts the time spent on each review. No time-saving number exists: say it qualitatively.
2. **A weight estimate to check the declared weight.** Smart Scales predicts weight from the photos and the entered height; page wording "approximately 3.5% mean absolute error under evaluated conditions" (`proof-points.md`). The pharmacy sets its mismatch threshold.

**GPhC guardrail (Vadim, 2026-12-03):** the regulator's requirement is vague («регулятор дає розмиті вимоги»), so never say or imply that a FitXpress scan counts as, meets or replaces GPhC verification. Say what it adds (standardized live photos, a weight estimate) and that the pharmacy decides how to use it.

**Two integration options (Vadim, 2026-12-03):** the capture SDK only (the pharmacy needs only the standardized photos and stores them itself; pricing agreed on the demo call) or the full FitXpress solution (`pricing.md`, «Two integration options»). Either one; SDK-only is not a mandatory first step.

## Hero message
Verify BMI inside the order flow to cut fraud, speed approvals, and stay audit-ready.

## ICP
Online pharmacies, digital prescriber platforms, telehealth-pharmacy hybrids.
**Buyers:** Head of Compliance, Chief Pharmacist, VP Operations, Head of Clinical Governance.

## Examples to target
UK Meds (existing customer — reference!), Pharmacy2U, Boots Online, Pharmacy First (UK), Hims, Sesame Care, Push Health (US).

## KPIs we improve
- Compliance audit pass rate
- Eligibility screen accuracy
- Cost per qualified prescription
- Regulator complaint rate
- Drop-off in checkout (improve via simple flow)

## Commercial value
Risk reduction (regulatory + reputational) + lower ops cost (less manual review).

## AI resilience
Hard to replace — we provide the workflow integration that ties scan → eligibility decision → audit log. Apple/Google won't ship that.

## Critical messaging
Lead with compliance and audit-readiness, not accuracy. These buyers care about defensibility under scrutiny.

## Reference customer
**UK Meds** uses FitXpress for BMI verification. Use this as a "trusted by" data point in outbound to similar pharmacies — but never disclose specific results without permission.
