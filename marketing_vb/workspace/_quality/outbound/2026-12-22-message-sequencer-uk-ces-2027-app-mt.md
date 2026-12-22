---
qc_date: 2026-12-22
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-22-uk-ces-2027-app-mt/messages/ (maria-angelica-salguero-bermonth.md, pafournier.md, app-text.md)
track: outbound
artifact_type: messages
total_score: 14/20
status: marginal
coordinator_review: pending
---

# QC Report — message-sequencer — 2026-12-22

**Artifact:** `workspace/outbound/campaigns/2026-12-22-uk-ces-2027-app-mt/messages/`
**Total: 14/20** — marginal

Scored against `card-messages.md` + `_profiles-all.md`. The gate file is `_check-all.json` (hard: [], soft: []). There is no `_check.json` in this folder. Dropping the duration is allowed. The two LinkedIn pairs are good on their own. The score is pulled down by app-text.md and the missing summary.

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
- No `messages/_summary-all.md`. The prompt's step 5 requires it, with «Flagged for Vadim» and a sample. The FX sibling has one.
- maria-angelica-salguero-bermonth.md M2 (lines 35-39) leaves out the 5+ years line, which the innovation lane's M2 value names. The file's own «Proof point» (line 10) claims that line was used, so the context block and the text disagree.
- The booth sentence does not stand alone. maria…md line 39 «For any other date, I'm glad to set up a call» and pafournier.md line 41 «Happy to have a call on a different date» both point back to the booth. From January 8, when the booth sentence comes out, these lines dangle. The MT card follows the FX sibling's rule: «nothing else refers to it and the message reads whole without it».
- app-text.md line 9 «{company} and 3DLOOK will both be at CES 2027» and line 24 «{company} and 3DLOOK are both part of CES 2027» turn the card's «we will both be at CES 2027» (the people) into a claim about the company, which comes close to the banned «that they exhibit».

### B. Factual accuracy — 4/5
- Numbers clean: 2 photos (front and side), 80+, 3D model, 112,100 as its own sentence (pafournier.md line 37). No client, competitor, health or sensor word. The size table and tailors decide, so there is no «3DLOOK picks the size».
- maria…md line 20 «Gucci's made-to-measure and suit appointments» is stated as certain, but the facts mark it as read through search (page 403) and undated.
- app-text.md line 24 «are both part of CES 2027» would go to every pending MT person whatever their company's real presence. The call-only version has no end date, and after January 9 it still mentions CES, which conflicts with the sibling timing rule.
- Low risk: pafournier.md line 20 hooks on «junior sizes», then line 24 has the wearer scan on their own phone. The FX card bans offering the scan under 16. The MT card is silent, so this is flagged, not scored.

### C. Brand & tone — 3/3
- Peer-to-peer, plain, CEO clause present, no bans. Nits only: pafournier.md line 39 «our stand» (UK usage; the card says booth); maria…md line 35 «SDKs are there if it later belongs inside your own experience» is awkward.

### D. Format & structure — 1/3
- app-text.md has no frontmatter, so no `product:`. Hard rule: D ≤ 1. The FX sibling's app-text has `campaign / product / channel / handoff`.
- The per-person files are correct (`product: mobile_tailor`). The summary file is missing (see A).

### E. Output quality — 3/4
- pafournier.md is the strongest pair in either campaign. The hook uses a real catalog fact (2XS to 4XL), the pain is general, the fix carries the size-table boundary, and the question fits a CEO. M2 offers a concrete route (a logo scan link before packing).
- maria…md M1 is well judged for luxury MTM: «review before the visit» and «decision on fit stays with them» avoid «replace fittings». The question is yes/no, which is weaker than an open question.
- About 10 minutes of fixes: two call lines, Maria's M2 proof line, the app-text CES clause and its frontmatter.

## Top 3 issues (priority for improver)

1. app-text.md: add frontmatter with `product: mobile_tailor`. Line 9 and line 24 should say the two people will be at CES, not that the company is «at» or «part of» CES. Cap the call-only version at January 9 or drop the CES mention from it.
2. M2 call lines refer back to the booth sentence (Maria line 39, Pierre-Alexandre line 41), which breaks the January 8 booth-removal rule.
3. Missing `_summary-all.md`, and Maria's M2 lacks the 5+ years line that the lane and her own context block call for.

## Coordinator review

(заполняется Claude в чате после автозапуска QC)

## coordinator_review
agreement: ✅ agree (D=1 is the missing frontmatter on app-text.md, not the pair texts; all 5 fixes sent back to the sequencer)
top_issue: M2 call lines pointed back at the booth sentence («for any other date»), which reads wrong for an M2 that goes out after January 9
