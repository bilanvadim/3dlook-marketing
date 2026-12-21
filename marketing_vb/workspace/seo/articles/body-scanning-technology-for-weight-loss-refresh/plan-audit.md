---
plan: plan.md
created: 2026-12-17
---

# Plan audit: body-scanning-technology-for-weight-loss (refresh)

## Phase 0 decision

- Sheet row (content-plan.md, synced 2026-12-10): Hub 1, Progress tracking, "Body Scanning Technology for Weight Loss", December, MOFU, `Refresh / expand`, P1, Recommendation: refresh instead of a new article and close the P2 row "AI Fitness Progress Tracking: Why Weight Alone Is Not Enough" with this refresh. Seed: Vadim's audit. Data: 21 contacts, 3 deals.
- `/new-article` treats every `Refresh / …` as STOP. Asselya (plan owner) asked for the article on 2026-12-17. Precedent for an owner-requested refresh: ai-body-scanning-for-fitness-refresh (11-18), accuracy-roi-telehealth-refresh (09-23). Executed as a refresh in place, which is what the row prescribes.
- Request wording was "create a new article". Not done as net-new: the URL carries the attribution and inbound links (ai-body-scanning-for-fitness S4, glp-1-market H2.8, accuracy ROI further reading). Flag in the digest.

## Keyword and AEO

- `ahrefs-keywords.py` and `hubspot-aeo.py` not run: no AHREFS / HubSpot credentials in this session. `keywords_raw: unavailable`, `aeo_signals: unavailable`. Volumes in plan.md come from stored pools; they are labeled as such. **Open item 1:** run both on the VPS and check the primary.

## Title decision

- Keep the primary phrase and URL words. Replace "All You Need to Know" (overview promise; the cluster rules forbid another overview) with the "beyond the scale" angle that absorbs the closed P2 row.
- Landing-map rule 3: the title does not use "body scanning for fitness apps". Checked.

## Deletions ledger (live → refresh)

| Live content | Decision | Why |
|---|---|---|
| Intro study link PMC10970199 | cut | does not support the sentence it sits in |
| Verywell Health "2023 study, lost more body fat" | cut | secondary consumer source, no primary |
| Frontiers sarcopenia / visceral fat risk | cut | clinical risk framing (vertical boundary) |
| GLP-1 section ("mild side-effect profile", >20% weight loss, BBC) | cut | clinical; Hub 3 owns it; one link to glp-1-market in the scope note |
| "FitXpress analyzes muscle mass" | rewrite | lean mass is an estimate, not a muscle measure (FIT-OUTPUTS-NOTE) |
| "over 80 measurements … BMI, BMR, fat %" | rewrite | FXS-OUTPUTS wording, calculated vs estimates |
| "fraction of the cost of a custom app"; "often costs less than DexaFit" | cut | published_price ban; named vendor |
| DXA radiation and appointment risks | rewrite | DXA is a reference method; table row states where it runs |
| "BMI scanner" H3 | cut | BMI is calculated; BMI verification belongs to the BMI pages |
| Safariland, Burlington Medical success stories | cut | Mobile Tailor clients, off-topic; no fitness client cleared |
| Further reading block (connected fitness, fitness tech companies, clinic marketing tips) | cut | no role in the four link directions |
| CTAs to the homepage | replace | fitness landing per landing-map.md |
| en dashes in two H2s, Title Case H2s, "revolutionize" in meta | fix | hard bans |

## Open items (carried to the digest)

1. Ahrefs and AEO pools not run (credentials). Run on the VPS.
2. Byline: Assel Sekerova vs keep Dana Vioreanu. Her call.
3. Verbatim live capture not stored (3dlook.ai blocked from this shell). Run `scripts/capture-live.py` before the CMS update.
4. Landing demo anchor `#form` last verified 2026-11-18 (fitness pack). Re-check at publish; links_live cannot run here.
5. Content plan sheet: mark the P2 row "AI Fitness Progress Tracking: Why Weight Alone Is Not Enough" closed by this refresh, and the 1.x2 row status, once published.
6. Images: three concepts in plan.md; renders follow illustration-guardrails.md v1.1. Disclaimer wording for flat silhouettes is still open there (G12, C4).
