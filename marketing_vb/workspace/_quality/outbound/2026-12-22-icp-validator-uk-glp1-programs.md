---
qc_date: 2026-12-22
agent: icp-validator
artifact: workspace/outbound/campaigns/2026-12-21-uk-glp1-programs/icp-validation-summary.md
artifact_2: workspace/outbound/campaigns/2026-12-21-uk-glp1-programs/decisions.md
track: outbound
artifact_type: icp-validation
product: fitxpress
total_score: 15/20
status: good
coordinator_review: pending
---

# QC Report: icp-validator, 2026-12-22

**Artifact:** `icp-validation-summary.md` + `decisions.md` (2026-12-21-uk-glp1-programs)
**Total: 15/20**, good

Scored against `card-validate.md` and `people-compact.csv` only.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 4 | 5 |
| C | Brand & tone | 3 | 3 |
| D | Format & structure | 1 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence, 4/5
- PPL-2 (a non-buyer in a relevant function at an IN account is a referral PASS) is applied at Bupa and Vitality (James Willis, Kris Martindale) but not at the smaller accounts: Nana Odom and Gregory Ashton are WEAK.
- Cleveland Clinic London goes out with two C-level contacts only, although the pull has a clinical department head below C-level (PPL-1).

### B. Factual accuracy, 4/5
- Totals, priorities, lanes and per-company counts in the summary agree with each other.
- `decisions.md` line 32, Paul Schuster: "group CTO". The title is "CTO for Bupa Global and Bupa UK".
- Line 223, Nick H.: "oversees the programs" is stated as fact. The row shows only the title and earlier Reed in Partnership roles.
- Line 111, Graham Joslin: "digital product remit" is not visible in the row; no division is shown either.

### C. Brand & tone, 3/3
- No issues. Reasons are short and plain.

### D. Format & structure, 1/3
- The summary has no frontmatter: `product`, `profile`, `campaign`, `created`, `stage` and `status` are all missing. The hard rule caps D at 1. The coordinator saved the file, so the gap may come from the save step.
- The pools table has no column for what must change in the hypothesis to take a pool.

### E. Output quality, 3/4
- Strong: P1 is given by function, never for a C-level title alone; the rulings block is reusable; empty profiles never pass; the Tim Roberts / MAN v FAT conflict is raised.
- Weak: equal evidence gets different verdicts in four places (table below).

## Rows I disagree with

| Person | Company | Current | Should be | Why |
|---|---|---|---|---|
| Donna Murrell | Reed Wellbeing | WEAK | PASS P3 referral | Same evidence as Nick H. (PASS P2): senior title, earlier roles at the parent Reed in Partnership |
| Nana Odom | Cleveland Clinic London | WEAK | PASS P3 referral | Only clinical-side contact below C-level there; the reason itself says she could route the question |
| Joe Fairbrother | Bupa UK | WEAK | PASS P3 technical-integration | IT Director for Clinics; the reason calls him closest to clinic systems |
| Graham Joslin | Bupa UK | PASS P3 | WEAK | No division shown; same title as Tanju Arslan (WEAK). Frees the slot for Fairbrother |
| Fran Hoyle | Vitality | FAIL | WEAK | CIO, formerly Head of Healthcare Systems: closer to health than Charles Bresler (WEAK), and a technical slot is free |
| Gregory Ashton | Xyla | WEAK | PASS P3 referral | Operations Director for Community Services: a relevant function under PPL-2 |
| Nicole Fadden | Xyla | FAIL | WEAK | Head of Clinical Operations; Jessica Roper (virtual wards) is equally outside weight management and got WEAK |
| Qaiser Mazhar | Numan | PASS P2 | PASS P3 | Every other technical-integration PASS is P3; engineering replied 1/90 (PPL-3) |

Paul Schuster and Mus Huseyin (CIO, Bupa UKI) are FAIL while Tanju Arslan is WEAK for "slots taken". The outcome is the same (none is sent), but the label should match.

## Top 3 issues (priority for improver)

1. Equal evidence, different verdicts: Murrell / Nick H., Hoyle / Bresler, Joslin / Arslan, Fadden / Roper.
2. The referral lane is under-used at small accounts, so Cleveland Clinic London has no PASS below C-level.
3. The summary has no frontmatter.

## Coordinator review

(to be filled by the coordinator)

agreement: ✅ agree
top_issue: equal evidence got different verdicts (Murrell vs Nick H., Joslin vs Arslan); Murrell, Odom and the Fairbrother/Joslin swap are offered to Vadim at the checkpoint
