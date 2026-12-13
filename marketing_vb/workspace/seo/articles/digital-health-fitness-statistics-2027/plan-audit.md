---
slug: digital-health-fitness-statistics-2027
plan: plan.md
created: 2026-12-13
---

# Plan audit, digital-health-fitness-statistics-2027

Why the plan is shaped this way. The writer does not need this file; `seo-publisher` and a
human reviewer do.

## Phase 0 reasoning (off-matrix)
No row in `content-plan.md` for this topic, the ebook, "next big leap", or a statistics
roundup (pack confirmed via grep). The normal STOP-if-no-row gate is suspended by direct
commission from Vadim, 2026-12-13, because this is an ebook-promotion / distribution asset
rather than a Hub/Cluster SEO page. `published_inventory.already_live` is false, so this is a
legitimate net-new asset.

## HubSpot AEO open_recommendations (CLAUDE.md §15 / planner rule 5)
Two relevant recommendations in the pull, neither satisfied by this article, and neither is a
content-plan row, so both stay separate assets and out of scope here:
- "Create a comparison listicle on mobile body scanning (Best Mobile Body Scanning Platforms
  for Telehealth)" — separate asset, not this one. Not actioned here.
- "Create a product page on telehealth BMI verification" — separate asset, not this one. Not
  actioned here.
A HubSpot recommendation does not create a content-plan row; a topic without a row is still
off-matrix. These are recorded, not adopted.

## AEO coverage note
The 8 tracked prompts in portal 6014382 are vendor-choice intent ("which body-scanning tool /
API / SDK"), not stats-lookup. This roundup does not directly answer any tracked prompt. It is
a topical-authority and citation play. `no_prompt_covers_topic` is false in the pull, but the
honest read is that no tracked prompt is in scope for a direct answer, so the FAQ is built from
the roundup's own likely stats queries rather than from a tracked prompt. Plan unchanged by AEO.

## Keyword honesty ledger
The exact phrase "digital health and fitness statistics 2027" has no measured demand
(`seed_has_data: false`). The nearest measured parents are either too broad ("digital health"
4300/KD58, "health statistics" 300/KD68) or tiny ("fitness industry statistics" 70/KD40,
"digital health adoption statistics" 10, "boutique fitness industry statistics" 50/KD6).
Primary keyword chosen: "digital health and fitness statistics" (0 measured volume, accurate
descriptor). The value of the piece is AEO citation and the ebook's own search surface, not
head-term organic traffic. Flagged plainly in plan.md so checkpoint 1 does not read as
"keywords verified for traffic". Precedent for the failure mode this avoids:
`remote-body-measurement-online-fitness-coaching` shipped under a zero-demand primary on
2026-08-25.

## CTA decision
Primary CTA = ebook landing (both early and closing blocks). Secondary CTA (single soft
FitXpress link) = glp-1-market, confirmed live (2026-08-28 refresh), strongest thematic fit for
the GLP-1 / weight-management figures. Rejected /fitxpress/for-telehealth-and-weight-loss/ as
secondary: not verified live this run (pack open question 3). ai-in-fitness-industry
(confirmed live) is the fallback if glp-1-market is unavailable at writing time.

## Source verification gate
All 14 figures (FACT-01 to FACT-14) must be re-opened via WebFetch by the section-writer before
the number is used; drop and flag any the source no longer states. This is a hard gate from the
brief, recorded in plan.md under the outline and repeated per section in Sources.

## Open items (mirror of plan.md)
1. Stale stable pack (`_stable-fitxpress.yaml` rendered 2026-11-04; re-render pack-template.py
   when the approval wall clears; re-verify approved claims before the product note uses them).
2. Legacy title collision `the-next-big-leap-in-health-beyond-2025` (Dec 2024) needs a Vadim
   decision on disambiguation and whether the old article links forward or carries a superseded
   note. No silent 301 or edit.
