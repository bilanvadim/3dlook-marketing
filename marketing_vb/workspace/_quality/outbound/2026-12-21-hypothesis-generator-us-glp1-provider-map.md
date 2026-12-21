---
qc_date: 2026-12-21
agent: hypothesis-generator
artifact: workspace/outbound/campaigns/2026-12-21-us-glp1-provider-map/hypothesis.md
track: outbound
artifact_type: hypothesis
total_score: 16/20
status: good
coordinator_review: done
---

# QC Report: hypothesis-generator, 2026-12-21

**Artifact:** `workspace/outbound/campaigns/2026-12-21-us-glp1-provider-map/hypothesis.md`
**Total: 16/20**, good

Scored against `icp-detail.md` §1 and `proof-points.md`, plus `learnings.md` (2026-10-30), `data-2026-11-30.md`, `rules/glp1-programs.md`, the 12-21 US post-likers and UK GLP-1 programs hypotheses, and the map README. Limits, signature, bans, detector and completeness were taken as passed by code.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 3 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence: 4/5
- The file covers only the deltas: pack overrides are named (L198, L207), the file does not restate the pack, it has Learnings applied, and every open question carries a default. Vadim's 12-21 directions (L36-41) match the README.
- L76 and L224 drop Virta Health and 9amHealth outright because "the map adds no new reason". Vadim's rule is that people Nick messaged stay in (README, L40). Hlib's 8 and 1 contacts there would already be handled by the file's own rule, which moves Hlib's December companies to wave 2 (L87). The exclusion is not in Open questions.
- L56-63 and L247: the $2M+ floor is replaced by a four-part floor with no scale condition at all (confirmed name, US, program, channel). The approved twins keep a scale test: the UK 12-21 floor requires "10+ employees on LinkedIn, two or more sites, or a published revenue or patient figure", and the EU 12-14 floor has its own. `icp-detail.md` universal exclusions says the revenue threshold "остаётся". The change is noted in Learnings applied but is not put to Vadim as a question.

### B. Factual accuracy: 3/5
- Product numbers are clean. The only ones used are 80+ measurements, "One weight-management platform ran 34,000 scans in 2025" (Yazen row in proof-points, pack wording) and 100+ clients. No accuracy or repeatability figures, no clients named.
- Learnings numbers check out: nick 192/777, 24/192, 5/104; snapshot 277/1207, 29/277, 6/189; men's 0/17; longevity 2/28; employer 3/67. Row counts add up: 91 + 94 + 95 + 9 + 5 = 294, and 41 unclear logos.
- L278 (Open question 1) says "Hlib's 12-21 list already used the map as a hook for 122 people". This is wrong. 122 is the number of map-post likers across the whole 301-person export, all geos (12-21 post-likers hypothesis L23). The US list sent was 30 people, and the map could open Message 1 for at most 8 of them (same file L107). The inflated figure is one of the arguments behind a recommendation to Vadim.
- L264: the row label "1.35-2.7 per IN company" does not produce the ranges in the row. 55-70 × 1.35-2.7 gives 74-189, but the table says 75-150. For the whole map, 140-190 gives 189-513, but the table says 175-390. The downstream accepted, replied and positive rows follow the stated people numbers, so the "honest ceiling" (L30) rests on a ratio the table does not apply.
- L112: "Hims & Hers moved to a manufacturer partnership and away from compounded versions" links an undated AOL piece. The only such partnership that can be placed, in April 2025, was ended by the manufacturer in June 2025 over continued compounded sales. The claim needs a dated source. It is background only, so the deduction is small.
- Sourcing: 4 external links (Foley, FDA Law Blog, obesity.org PDF, PubMed) plus 1 press link. All are neutral or primary except the AOL aggregator.

### C. Brand & tone: 3/3
- Plain and specific. No em dashes or AI signatures were found in the prose. Rules for steps 3-5 state goals, with no sample phrases for the sequencer to copy.
- L114 "the comprehensive exam" describes the advisory and sits in the background-only section. Recorded here, no deduction, because the bans already passed code.

### D. Format & structure: 3/3
- The frontmatter is complete: product, profile, market, created, status, use_case, cap_per_group, banned_terms, rules, flow, learnings. The path is correct, every template section is present and the `titles` block is clean.
- Minor: the persona has no explicit "Why this title (not another)" line. The reasoning is spread across the size bands (L120-123).

### E. Output quality: 3/4
- High practical value: the 15-row care-model table, the wave design with gates, the feature-screen keys, the misread-name list (L91) and the channel-by-fact rule (L206).
- Wave 1 composition (L73, L87). Row 3, Cash-Pay & Compounded, goes into wave 1 even though the file calls it "mostly small… storefronts… some sell only the drug". Row 4, Women's Metabolic, which L74 describes as "longitudinal care where body change is the subject", waits for wave 2. The expected 55-70 IN of 91 (L29, L102) looks optimistic with row 3 in the wave.
- L111 cites 58 FDA warning letters to telehealth GLP-1 marketers, yet Anti-cases (L216-232) have no screen for companies named in those letters. Step 2 does not record it, so wave 1 row 3 goes out unchecked.
- L198-199: the different angle for Nick's people is thin. "What the care team reviews at a scheduled check-in (one dated record per scan)" sits close to Nick's "body record beside scale weight in the app".
- L154-155: `Lead Physician` and `Obesity Medicine Physician` in the titles block will pull staff clinicians at mid-size and large companies, which L138 marks as not the buyer. The validator will fail them in bulk.

## Top 3 issues (priority for improver)

1. **Silent scope cuts against Vadim's direction.** Virta Health and 9amHealth are excluded (L76, L224) and the scale condition is dropped from the floor (L56-63). Neither is in Open questions, although the first goes against "Nick's people stay in" and the second against the approved UK/EU evidence floors.
2. **Wrong figure in a decision question.** L278 says "122 people" got the map hook. The real figure is at most 8 openers in a 30-person send, and 122 was all-geo map-post likers.
3. **Expectations don't add up and wave 1 is mis-ordered.** The L264 ratio does not produce its people ranges. Row 3 storefronts sit in wave 1 ahead of row 4. No anti-case screens for companies named in the FDA warning letters the file cites (L111).

## Coordinator review

- agreement: agree (16/20).
- top_issue: two scope cuts against Vadim's 2026-12-21 direction («people Nick messaged stay in») were made as defaults instead of questions: Virta Health + 9amHealth out, and the whole Employer & Health Plan block to a pool. Both go to Vadim as explicit questions at the hypothesis checkpoint.
- fixed by coordinator: Open question 1, the "122 people" figure (122 = all map-post likers across geos; 30 US sent).
- left for after Vadim's answers: funnel ranges (1.35-2.7 per company gives 74-189 people in wave 1, not 75-150), no size test in the company floor, wave order of cash-pay vs women's metabolic care, FDA-warning-letter screen.
