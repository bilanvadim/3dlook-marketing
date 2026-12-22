---
qc_date: 2026-12-22
agent: icp-validator
artifact: workspace/outbound/campaigns/2026-12-21-us-glp1-provider-map/icp-validation-summary.md + decisions.md
track: outbound
artifact_type: icp-validation
total_score: 14/20
status: marginal
coordinator_review: pending
---

# QC Report — icp-validator — 2026-12-22 — us-glp1-provider-map

**Artifact:** `workspace/outbound/campaigns/2026-12-21-us-glp1-provider-map/icp-validation-summary.md` + `decisions.md`
**Scored against:** `card-validate.md` + `people-compact.csv`. `people-raw.csv` was opened only to read headlines cut off in the compact file.
**Total: 14/20** — marginal. Two of the lost points are the missing frontmatter. The list needs a few row changes, not a regeneration.

Recounted and correct: 41 / 15 / 13 = 69, the per-company table, priorities (11 / 20 / 10), angles (22 / 9 / 5 / 5), pools (28), history flags (7 / 1 / 2). No technical person is the only PASS at a company, none has two, and no `empty-profile` row is PASS. The Amble and Taylor Kantor catches are right.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 3 | 5 |
| B | Factual accuracy | 4 | 5 |
| C | Brand & tone | 3 | 3 |
| D | Format & structure | 1 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence — 3/5
- **Route-in rule (persona "Route-in", PPL-1) not applied where the export has a person.** Belle passes only its CEO and President, while Nanu Gill is WEAK as "a route-in below the CEO". FuturHealth passes only its CEO and an engineer. Thomas O. (VP, former Head of Customer Experience there) is WEAK. PPL-2 makes a non-buyer in a relevant function a referral PASS.
- **Nathaniel Armer (Henry Meds) is WEAK and the first suggested addition.** Title "Founder | Board", headline "Startup Mentor | Angel Investor". The card lists "investors, board members and advisors" under "Not the buyer".

### B. Factual accuracy — 4/5
- **Scott Brunning (Calibrate) FAIL "planning, non-clinical operations".** His row shows "Senior Manager, Clinical Coaching Services Operati…". The validator's own ruling counts an operations head who came up through clinical operations as clinical (applied to Gildenhuys).
- **Chandler Woodward (Fierce Health):** the reason says the headline "is about coaching executives". It says he helps them "optimize their body for peak performance".
- **Miranda LaGatta (Ivim):** "runs patient follow-up" is an inference. Her earlier roles are customer service, sales support and tax analysis.

### C. Brand & tone — 3/3
- No issues.

### D. Format & structure — 1/3
- `icp-validation-summary.md` has no frontmatter: `product`, `profile`, `campaign`, `created`, `stage` and `status` are all missing. The validator prompt and the rubric cap D at 1 for this, whoever saved the file.
- The pools table lacks the template's column on what to change in the hypothesis. It names people for some pools only.

### E. Output quality — 3/4
- **The same doubt gets two verdicts.** John Ellis (EOS) is PASS P2 although his headline does not name EOS and the summary says to check the match before import. Woodward has "same doubt" and is WEAK.
- **Physician co-founders split:** Surkhabi P1, Lavin and Taylor Kantor P2, with no day-to-day role shown for Surkhabi. Ruling 1 reserves P1 for people who run the work daily.
- **Calibrate's five places:** CEO Rebak (referral, already messaged by Nick) is in, while Zedrick (Director of Implementation, clinical onboarding background, new) is out for the limit. PPL-1 favours her.
- **Gaps section** omits FuturHealth, whose only PASS below the CEO is an engineer.

## Top 3 issues (приоритет для improver)

1. Route-in rule missed: Gill (Belle) and Thomas O. (FuturHealth) should be referral PASS.
2. Armer is a board member and angel investor, excluded by the card, yet recommended to Vadim. Brunning's FAIL contradicts his clinical coaching operations background.
3. Summary has no frontmatter.

## Row disagreements

| Person | Company | Now | Should be | Why |
|---|---|---|---|---|
| Nanu Gill | Belle | WEAK | PASS P3 referral | Only person below CEO/President |
| Thomas O. | FuturHealth | WEAK | PASS P3 referral | Former Head of CX there, only non-engineering route-in |
| Scott Brunning | Calibrate | FAIL | WEAK referral | Clinical coaching operations background |
| Nathaniel Armer | Henry Meds | WEAK | FAIL | Board member, angel investor |
| John Ellis | EOS | PASS P2 | WEAK until checked | Company match unconfirmed |
| Kristen Zedrick | Calibrate | WEAK | PASS P3 referral, in place of Rebak (to WEAK) | PPL-1; judgement call |
| Stefanie Wolfson | Found | WEAK | PASS P3 referral | PPL-2, VP and former VP Customer Success, Found has 3 of about 5; judgement call |
| Weiss Surkhabi | Fridays | PASS P1 | PASS P2 | Same as Lavin and Kantor; priority only |

## Coordinator review

agreement: ⚠️ disagree on one row: John Ellis is Founder / Owner at EOS Health in the raw export with the eoshealth.care company page, so the match holds and he stays PASS; the rest agreed
top_issue: the route-in rule below C-level was not applied at Belle and FuturHealth; Gill and Thomas O. are offered to Vadim as additions, Armer is not

