# SEO QC: biometric-screening-what-it-measures-remote (2026-11-28)

Judge: seo-qc (compact, 20-point rubric). B and D taken from code (lint PASS, detector 0.35/1000, checklist 19/19).

| Category | Score | Max |
|---|---|---|
| A. Adherence (plan, intent) | 5 | 5 |
| B. Factual accuracy (code verdict) | 5 | 5 |
| C. Brand, tone, voice | 3 | 3 |
| D. Format, structure (code verdict) | 3 | 3 |
| E. Output quality, position, value | 3 | 4 |
| **Total** | **19** | 20 |

Verdict: ship with notes (18-20 band, Excellent, minor edits worth 5-10 minutes).

## A (5/5)
All 10 outline sections are present in order. The Section 4 H2 rename ("What a phone can capture: measurements, calculated metrics, and estimates") is a documented terminology fix. TOFU intent is met: the definition comes first, then the component table, then the hybrid model, with FitXpress positioned late (Section 7). The primary keyword is in the H1 and two H2s.

## B (5/5, code)
Every FitXpress claim maps to approved claim ids. Out-of-scope and no-interpretation boundaries are stated plainly. No hard fails. One unsourced item to confirm (see fix 3).

## C (3/3)
Plain, measured voice; sentences are short (mean 13.5). No banned words or rhetorical em-dashes. Hedging is deliberate and compliance-driven.

## D (3/3, code)
Lint is 10/10. Minor: frontmatter word_count 2279 vs lint count 2292. Not scored down.

## E (3/4)
Strengths:
- The article takes positions, which is rare for this vertical. Example: "In a hybrid screening, that join often takes more planning than the scan itself, because the two sets of results arrive from different systems."
- The KFF framing is honest: "KFF does not report the method. Since 2023, though, its survey question has included take-home kits." It stops the 61% remote figure from reading as phone scans.
- The component table (phone from home? yes or no) is directly extractable and useful.

Weaknesses:
1. The out-of-scope and no-interpretation boundary appears at least five times: the scope note, short answer bullets 3 and 5, table "Outside FitXpress" cells, Section 5 closing line, and Section 7. The self_check admits this ("Left by design"). It reads as defensive and padded for a TOFU reader.
2. The opening is generic: "An employer wellness program asks its employees to complete a biometric screening." The pain line only arrives in sentence 3.
3. The last paragraph of Section 8 breaks voice: "With FitXpress, a demo call and a demo page come first. The contract follows, then an integration and testing period before the plan starts." It is a sales-process step in a how-to section and has no approved claim id.

## Top fixes for agent-improver / editor
1. Cut the boundary repetition. Keep it in the scope note, the table and Section 7. Delete "Blood pressure, cholesterol, glucose, and other blood tests are out of scope for FitXpress. A program that includes them keeps a lab, kit, or onsite step." from the end of Section 5 (the table and the scope note already say it). Also trim short answer bullet 5 to one clause.
2. Rewrite the first sentence to lead with the pain. For example: "A biometric screening day assumes everyone can show up, and remote and multi-site workforces cannot." Then define the term from KFF.
3. Remove or source "With FitXpress, a demo call and a demo page come first. The contract follows, then an integration and testing period before the plan starts." If it stays, move it to Next steps and attach an approved claim. Also sync frontmatter word_count to the lint count.
