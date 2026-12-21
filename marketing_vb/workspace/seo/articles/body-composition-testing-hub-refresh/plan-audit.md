---
workspace: body-composition-testing-hub-refresh
product: fitxpress
created: 2026-12-18
---

# Plan audit: body-composition-testing-hub-refresh

## Decisions

- **D1 Gate.** Row action `Refresh / expand into hub` is a STOP in the pipeline. Asselya asked for
  the article on 2026-12-18; the project workflow says that request overrides the STOP (precedents
  fitness 11-18, weight loss 12-17). Republish at `how-to-measure-body-composition`, slug unchanged.
- **D2 H1.** The row title has "DEXA" alone. Gate 5 forbids DEXA without DXA on the line, so the H1
  reads "Body Composition Testing: DXA (DEXA), BIA, 3D Scanning, Tape and Calipers Compared". Gate 8
  (M1) then fails on DXA and BIA in the H1 before any prose: the documented title case
  (`gate_m1_note`, article_package line 315), the same as the GLP-1 record article. The meta title
  keeps "DEXA" (the search term).
- **D3 Primary keyword.** `body composition test` 2,700 / KD 13. `how to measure body fat` (33,000)
  rejected: parent topic body fat percentage, owned by the body fat page and the planned calculator.
- **D4 CTAs.** Hub 9 sheet rule (API block in first 30%, "Book a demo") vs blog-style-guide §5 (TOFU
  gets no demo push). Followed Hub 9, as the body-fat refresh did (coordinator decision d4, 11-28).
- **D5 Up link.** This page is the Hub 9 hub; Hub 9 has no live parent page. Up link goes to the Main
  Health hub `ai-body-data-health-hub` (Hub 0).
- **D6 No body composition accuracy.** roadmap.md: body-composition validation report not out (first
  report Dec 2026), "no fat % until the report"; DEXA reference data moved to 2027. The page states
  that 3DLOOK publishes no body fat accuracy figure and links the framework for measurement accuracy.
- **D7 Bod Pod.** Named once as the device people search for (`bod pod vs dexa` 300 / KD 0). It is
  not a body-scanning competitor. Flag for Asselya if she prefers the generic name only.
- **D8 Third-party app study.** Tinsley 2024 is cited only for the method-family point ("mixed results"
  for two-photo apps). No error figure: it is another app, and quoting it would read as ours.

## Deletions ledger (live page)

| Live content | Action | Reason |
|---|---|---|
| "DEXA" as our spelling, "gold standard" framing | rewritten | terminology; BCT-001 |
| Hydrostatic weighing, BIA, Bod Pod paragraphs | rewritten from sources | live text unsourced |
| "Hard to scale for businesses" argument | cut | B2B framing in an educational hub |
| RPM market and member-retention statistics | cut | third-party market stats, off-topic, not in pack |
| 3DLOOK API/SDK sales section | replaced by Hub 9 block + S9 | rule-format block, canon claims |

## Open items

1. Byline: live page shows Oleksii Kaplanskyi; default author is Asselya Sekerova. Decided 2026-12-21: Asselya Sekerova (plan.md, meta.md).
2. AEO live pull unavailable (`marketing.aeo.read`); re-run `hubspot-aeo.py topic` on the VPS.
3. NICE wording (BCT-005, BCT-008) taken from nice.org.uk search snippets; WebFetch failed. Re-check on the VPS.
4. Links not checked live from the cloud session (3dlook.ai blocked in the shell): run `article_package.py checklist` on the VPS.
5. Calculators (Body Fat %, WHtR, LBM) not live: add one link each to S8 / S2 when they ship.
6. After publish: the older body-comp pages (row "Methods / older body-comp pages") link up to this hub.
7. Old-page inbound anchors: update anchors that say "How to Measure Body Composition" if desired (optional; URL unchanged).

## Version 2 (2026-12-21): external review 8.5/10

Applied in full except: no external hyperlinks (blog-style-guide Citations rule; sources named inline instead), the does-not-do section kept as an H3 under the new positive H2 (hub structure), "validation" wording avoided, FitXpress block image kept (white-label, G7). Target raised to 2,450 words for the added column, FAQ and section. Details: review-response-v2.md.

## Version 3 (2026-12-21): Vadim's review, QC 14/20 on Version 2

- D9 Author: Asselya Sekerova replaces the live byline Oleksii Kaplanskyi (project default author, recorded as a decision at Vadim's request).
- D10 Source links: all named outside sources linked on their names (terminology-guardrails §2-3). Version 2 had followed the older blog-style-guide line forbidding external links; that line conflicts with the terminology doc and should be updated.
- D11 GLP-1 expansion sits in the GLP-1 H2 once the intro sentence about closing sections was cut (M1).
- Applied all Must and Should edits plus optional 19-24. Optional 25 (Further reading duplicates) not applied: the project rule asks for the hub, a methods or education page and an adjacent hub; see review-response-vadim.md.
