---
qc_date: 2026-12-07
agent: icp-validator
artifact: workspace/outbound/campaigns/2026-12-07-uk-ces-2027-invite-mt/icp-validation-summary.md + decisions.md
track: outbound
artifact_type: icp-validation
total_score: 17/20
status: good
coordinator_review:
  agreement: agree
  top_issue: "Wrong Myant count in the summary (16 rows, 6 eng/R&D, not 13 of 18) and unsupported clauses in Bromely reasons (Sufi, Raza, Qasim's 'team-sizing trial') that would reach the sequencer via people-validated.csv. Sent back to the validator."
---

# QC Report, icp-validator, 2026-12-07, uk-ces-2027-invite-mt

**Artifact:** `workspace/outbound/campaigns/2026-12-07-uk-ces-2027-invite-mt/icp-validation-summary.md` + `decisions.md`
**Total: 17/20** (good)

Scored only against card-validate.md and people-compact.csv. QC recounted decisions.md:
- 33 rows: 17 PASS, 3 WEAK, 13 FAIL.
- PASS by priority: P1 4, P2 9, P3 4.
- The group counts, angle counts, sources (27 Sales Navigator, 2 app, 4 Apollo) and 12 senior skipped all match the summary.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 5 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 3 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence, 5/5
- No issues. Every named verdict in the card held (14 IN and 15 OUT rows by name). Where the card and the checkpoint disagree, the checkpoint won (Bromely one → four via "up to 3 more"). Fogle and Maison Ruiz are absent from the input, and the summary says so. Willy Barnett as WEAK is correct (conditional on a full title neither input shows). People rules 5 and 6 named as uncheckable. PPL-1 departures carry reasons (Anya Cheng P1 for the CES app registration, Quintin P3 for his marketing background). Empty-profile rows judged on title and company as instructed.

### B. Factual accuracy, 3/5
- **Wrong Myant count (summary line 71):** "13 of its 18 rows were engineering or R&D". people-compact.csv has 16 Myant rows (Heldal included); 6 are engineering or R&D (Gabran, Wang, Polyan, Knapik, Leonard Z., Mahnam), or 8 with McCrae and Heldal.
- **Reasons that state things no input shows** (they go into people-validated.csv, where the sequencer reads them as facts): decisions.md:31 Noman Sufi "collects their size lists", "ran his own apparel business before" (row only says "Proprietor at Abiti International"); decisions.md:33 Amish Raza "takes team orders and their sizes".
- **An offer the card does not have (decisions.md:19, Qasim Malik):** "booth visit or a team-sizing trial". The card offers a booth slot or a call (decision 3), no trial.
- Sourcing that holds up: Chesser ex-SIGVARIS, Ferrone's partner-integration role, Raza's promotion from BD officer, Detari ex-STOLL (earlier_roles); headcounts from the card.

### C. Brand & tone, 3/3
- No issues.

### D. Format & structure, 3/3
- No issues. Frontmatter complete; six template sections; decisions.md 33 rows, clean separators.

### E. Output quality, 3/4
- **One angle, two pitches.** In the card `partnerships` is the Comfo Labs head-of-BD lane (partner conversation about phone capture for its platform). Sufi and Raza get the same tag for Bromely team-wear sizing; only a summary note (line 42) says the pitch differs, their reasons do not. The card names Bromely's lane "team wear sizing".
- **Hochan Lee comes up three times** (WEAK, pools, confirm Q2 and Q4), though the card already settled him OUT (Open question 4 default, checkpoint decision 1).
- Works well: systemic, actionable top concerns (Coremovement empty, BYTESIZE CEO missing, Delta on one title, Qasim's company columns, rules 5-6 uncheckable).

## Top 3 issues (priority for improver)

1. Summary line 71: wrong Myant count. Real figure: 16 rows, 6 engineering or R&D.
2. Sufi and Raza carry `partnerships` but get the Bromely team-wear pitch; only a summary note says so, not their reasons.
3. Unsupported clauses in the Sufi and Raza reasons, and the "team-sizing trial" offer in Qasim's reason, reach the message-sequencer through people-validated.csv.

## Coordinator review

Agree. Coordinator already verified: no person/company overlap with the FX sibling; Qasim Malik's row carries Bromely Sports. Fixes 1-3 sent back to the same validator.
