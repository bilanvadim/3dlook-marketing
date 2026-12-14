---
qc_date: 2026-12-14
agent: hypothesis-generator
artifact: workspace/outbound/campaigns/2026-12-14-eu-glp1-programs/hypothesis.md
track: outbound
artifact_type: hypothesis
total_score: 17/20
status: good
coordinator_review: done
---

# QC Report: hypothesis-generator, 2026-12-14 (EU GLP-1 programs, FitXpress, olena)

**Artifact:** `workspace/outbound/campaigns/2026-12-14-eu-glp1-programs/hypothesis.md`
**Total: 17/20** (good). Approve after small fixes. Claims discipline and fidelity to the page are strong. Every number allowed in copy traces to proof-points.md, accuracy-formulations §1.2 or the live page. Page claims were spot-checked against `workspace/pages/for-glp-1-programs/published-live-2026-12-10.md` l.27, l.144, l.261, l.273, l.288, l.292, l.296 and l.300, and all match. The weak spots are list-building judgment: the titles block, sub-segment B and the 34,000 line in Yazen's markets.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 5 | 5 |
| C | Brand & tone | 2 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence: 4/5
- All present: the template sections, learnings (version 2026-10-30, which is current), the registry pass, WebSearch (16 calls, sourced), Learnings applied, the titles block and the Account facts placeholder.
- Departures from the ICP the agent was given are only partly flagged. l.426 names the §1/§2 revenue floor and the §1 retention and growth titles. These are not flagged:
  - §2 is UK-priority BMI verification, "lead through compliance/defensibility" (icp-detail l.94, l.118). B (l.55-57) points it at Continental retail pharmacies and drops that lead.
  - §5 is "Pre-Qualification" (icp-detail l.229). C reuses it for remote follow-up.
  - §4 is $5M+ wellness rewards and verification (icp-detail l.193). E reuses it for corporate-health obesity programs.
  - The §2 buyer "Head of Compliance & Risk" (icp-detail l.85) is missing from both the titles block and "Not the buyer", with no reason given.

### B. Factual accuracy: 5/5
- The copy numbers all match proof-points.md: two photos, 80+ body measurements, under 45 seconds, the < 1 cm sentence (verbatim §1.2), 100+ clients, 112,100 scans, and the anonymized 34,000 line (proof-points l.38, l.50-51, l.57, l.84, l.108, l.113).
- "since 2016, including weight management programs" comes from the page (l.27). The agent kept the proof-points verb "has worked with" and did not take the page's "have used".
- Market figures (l.182-189) are sourced and kept out of copy. The two second-hand ones are labelled unchecked (l.187 epocrates, l.189 AGLA). Desk leads are marked unverified (l.47, l.445). Customer exclusions match CLAUDE.md §2.
- Wording slip, not scored: l.194 lists the 34,000 line under "(`proof-points.md`, page)", but it is not on the page. l.387 attributes it correctly.

### C. Brand & tone: 2/3
- No hard-ban words and no em or en dashes. "objective" at l.26 quotes the July pitch.
- Card-bound sections (copied verbatim into message-sequencer cards) use patterns the file bans in copy:
  - British spelling at l.315 "criticise" and l.343 "recognises", while l.309 requires US spelling.
  - Corrective negations at l.313 "both are ceilings, not targets" and l.352 "a partner or clinical-trial conversation, not this campaign".
- l.212 (persona, card-bound) says "a record that stands up when a patient's progress is questioned". That is evidence framing, and it conflicts with l.320 (the scan never documents a decision on continuation) and with l.189 "context only".

### D. Format & structure: 3/3
- No issues. Frontmatter is complete (product, profile, market, use_case, cap_per_group, banned_terms, learnings), the path is correct, the titles block parses, and the Account facts placeholder is there as the prompt requires.

### E. Output quality: 3/4
- **Titles block over-pulls at large groups** (l.230-283). At Terveystalo, Mehiläinen, Medicover, LUX MED, Aleris, Capio, Schön Klinik and Hirslanden, "Lead Physician", "Head of Care", "Clinical Director", "Medical Director", "General Manager" and "Country Manager" are ward, clinic or branch titles. l.224 excludes "doctors in branches or wards with no program role", but a title filter cannot do that.
- **The Terveystalo re-open repeats July's risk.** It already has 120+ people in the registry (l.157) and took 39% of July's sends (l.200). The re-open has no cap below 50 (l.285).
- **Title localization is uneven.** There are DE, FR, ES, IT and NO medical-director variants, but none for SE (10 candidates), NL (10), PL (6) or FI (5). "Superintendent Pharmacist" and "Responsible Pharmacist" are UK and Irish regulatory titles, so they match only Ireland. There is no Continental pharmacy-lead equivalent.
- **Sub-segment B rests on the UK model.** Most desk leads at l.56 are retail or mail-order chains (Apotek Hjärtat, Apotea, Kronans, Apotek 1, Vitusapotek, Yliopiston Apteekki, Dr. Max, Gemini, DOZ) that fill prescriptions written elsewhere. The `pharmacy` lane pain (weight entered at first order and at refill, l.296, l.315) is the UK prescriber-pharmacy model. Most of these chains will fail floor (a), which makes "about 12 IN" of 18 (l.57) optimistic.
- **The 34,000 line (l.325) reaches Yazen's direct competitors in Yazen's six markets** (Doktor.se, Min Doktor, Kry, Supernormal, Friska, Dr.Dropin and others). Banning a country tag (l.333) does not stop them inferring whose volume it is. Open question 4 asks about targeting Yazen's markets but does not cover this line there.

## Top 3 issues (priority for improver)

1. The titles block (l.230-283) pulls ward, clinic and branch leads at large health groups, and the Terveystalo re-open (120+ already contacted, 39% of July's sends) has no cap below 50. July's over-concentration can repeat.
2. Sub-segment B uses the UK prescriber-pharmacy pain for Continental retail chains that do not review entered weight, and its 12 IN target is optimistic. The departure from §2 positioning is not flagged in l.426.
3. The anonymized 34,000-scan line can tell Yazen's competitors Yazen's volume in its six markets. Open question 4 does not cover this.

## Coordinator review

(заполняется Claude в чате после автозапуска QC)


## Coordinator review

```
agreement: ✅ agree
top_issue: Titles block pulls ward/branch roles at large health groups, and the Terveystalo re-open (120+ people in registry, 39% of July sends) has no cap below the default 50.
```
