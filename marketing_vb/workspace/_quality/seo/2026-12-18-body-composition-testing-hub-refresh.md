# QC: body-composition-testing-hub-refresh (2026-12-18)

Reviewer: coordinator self-review against docs/quality-rubric.md (qc-prompt generated; no seo-qc subagent in this cloud session). Treat as provisional; re-run `/qc` on the VPS if needed.

| Category | Score | Notes |
|---|---|---|
| A. Adherence | 5/5 | Row title, GLP-1 and bariatric sections, accuracy routed to framework, Hub 9 block in first 30%, two CTAs. |
| B. Factual accuracy | 4/5 | Every external fact has a claim ID with primary source and date. NICE wording (BCT-005, BCT-008) from search snippets only; links not checked live from the cloud. |
| C. Brand and tone | 3/3 | Detector CLEAN (0.0/1000); DXA spelling, estimates wording, no competitors, no prices. |
| D. Format | 3/3 | Answer-first H2s, comparison table, FAQ, scope note, does-not-do section. |
| E. Output quality | 3/4 | 2,540 prose words (target 2,300, in band). Method sections follow one template rhythm (what it reads, what changes it, where it fits); acceptable for a reference hub. |
| **Total** | **18/20** | verdict: ship after VPS link check |

Lint: PASS except the documented M1 title case (DXA, BIA in H1; `gate_m1_note`). Package: mechanics 18/19 (links_live blocked by the cloud proxy), judgment 8/8.
