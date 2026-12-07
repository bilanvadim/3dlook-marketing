---
qc_date: 2026-12-07
agent: icp-validator
artifact: workspace/outbound/campaigns/2026-12-07-uk-ces-2027-invite-fx/icp-validation-summary.md + decisions.md
track: outbound
artifact_type: icp-validation
total_score: 16/20
status: good
coordinator_review:
  agreement: agree
  top_issue: "Two sales directors (Amber Qiu, Yvonne Chen) FAILed on 'account covered', not a card ground; Alp IŞIK FAILed as a leaver on a judgment call; OneStep ordering reverses card rule 5. Sent back to the validator; the AISION/HUMANICS/Snailcle question is answered by the coordinator from log.md (Apollo title, all-functions and name searches found nobody)."
---

# QC Report, icp-validator, 2026-12-07, uk-ces-2027-invite-fx

**Artifacts:** `icp-validation-summary.md`, `decisions.md`
**Total: 16/20** (good). Scored against card-validate.md and people-compact.csv. Facts marked [raw] come from the raw exports and log.md, which the validator did not have.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 3 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

**What holds up.** Stats recounted from decisions.md: 47 PASS, 4 WEAK, 6 FAIL; P1 8, P2 23, P3 16; all eight angle counts; all group counts (OneStep 8 of 47, 17%). OneStep's two technical-integration slots (CTO, head of research), VP Eng and head of mobile to WEAK over the cap with a swap offered; Vickory, Chin, Ching to referral; Paris Carey per Vadim's Resmed ruling; Hangul names kept; health boundary noted. Good catches: David Gudeman name collision, Deepak Kumar WEAK, Aria Xu "Sveaverken BD", Cloria Wang perfume headline. Devin J. confirmed at "Velocity Training AI" [raw]. No P1 for title alone. Pools in the first report with a promote command.

## What was wrong (specific)

### A. Adherence, 4/5
- **decisions.md line 5, summary line 100.** Alp IŞIK FAIL as "left RealWorks", while the summary calls it "a judgment call". Borderline → WEAK. `earlier_roles` holds every experience row after the first, including roles still held. [raw] "YouTuber at YouTube" is a channel run since 2013; Ava Labs, his bio's "most recent" role, sits below RealWorks. Should be WEAK; COO is a persona title.
- **decisions.md lines 46 and 57.** Amber Qiu and Yvonne Chen (Sales Director) FAIL for "account covered": not a card FAIL ground (standing decision 3, people rule 7 allow only wrong company, leavers, identity collisions, duplicates). "Not the buyer" names sales representatives, not sales directors. The validator's own pool row says sales replies most (PPL-3: 6/83). Should be WEAK or PASS on the referral lane (PPL-2).
- **Summary line 101.** "Six empty or sparse profiles passed on title and company, as the coordinator instructed": the instruction covered Apollo and CES-app rows only. Chingwei Chang, Eric Yang and 태선 이 are Sales Navigator rows; their PASS holds on a different confirmation (the card names each by role), but the reasons give the wrong one.

### B. Factual accuracy, 3/5
- **Summary line 15.** "20 of the 22 IN companies with people have at least one PASS" is wrong: IN is 23 (22 exhibitors + Resmed), 20 have people, all 20 have a PASS.
- **Summary line 18.** DRESIO listed as having a route-in below C-level; its two people are the CEO and Curtis Wong (COO and Head of R&D). ALICE Pro missing from both lists on that line.
- **decisions.md line 57.** Yvonne Chen "regional sales": title is "Sales Director"; "regional" inferred from her location.
- **Claims not in the input rows:** Kostas Koukoravas "knows body-data products"; ALICE Pro, JODY, LightWeight "small" (no headcount in input); Alexander Ying "looking for meetings"; Alex Park "the person who meets foreign partners at CES".

### C. Brand & tone, 3/3
- No issues.

### D. Format & structure, 3/3
- No issues.

### E. Output quality, 3/4
- **OneStep ordering (decisions.md lines 14, 18, 29).** Card rule 5: founders, CPO, COO and the partnerships director first; director of customer success = referral or WEAK. Result: CEO (Tomer Shussman) and COO (Yuval Ben-Galim) P3, Frank Vickory (customer success, referral) P2. Card campaign rules win over learnings.
- **Same title, different verdict.** Kevin Wu (Sales Director, UREVO) PASS P2; Amber Qiu (Sales Director, DeerRun) FAIL.
- **Batuhan Gundogdu (line 52)** on referral as "close to product without owning it": not a card referral ground, and not flagged as a departure.
- **Top concern / question 5 (AISION, HUMANICS, Snailcle).** [raw] log.md shows the Apollo title search, the all-functions search and a name search all found nobody: the coordinator can answer this.

## Top 3 issues (priority for improver)

1. Amber Qiu and Yvonne Chen FAIL on "account covered", not a card ground → WEAK or referral.
2. Alp IŞIK FAIL as a leaver on a judgment call → WEAK.
3. Two wrong Stats lines: "20 of the 22" (20 of 20 with people) and DRESIO listed with a route-in below C-level.

## Coordinator review

Agree. Fixes sent back to the same validator. Alp IŞIK's current role is also being web-checked in the Account facts round (slice fx-b).
