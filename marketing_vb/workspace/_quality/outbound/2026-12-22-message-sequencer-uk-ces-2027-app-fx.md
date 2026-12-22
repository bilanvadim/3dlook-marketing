---
qc_date: 2026-12-22
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-22-uk-ces-2027-app-fx/messages/ (sample: akwasiasaberephd.md, jennifer-burkmier-86683248.md, natalie-mckinney-352590161.md; app-text.md; skim of all 23 via _batch-all.md)
track: outbound
artifact_type: messages
total_score: 15/20
status: good
coordinator_review: pending
---

# QC Report — message-sequencer — 2026-12-22

**Artifact:** `workspace/outbound/campaigns/2026-12-22-uk-ces-2027-app-fx/messages/`
**Total: 15/20** — good

Scored against `card-messages.md` + `_profiles-all.md`. Limits, signature, bans, detector and completeness taken from `_check.json` (hard: [], soft: 7 «card wording as copy» groups, all booth/CES facts or the insurer Smart Scales clause). «15 minutes» not counted (hypothesis override 12-07). Per-person files checked against `_batch-all.md`: identical.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 2 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence — 4/5
- All 23 pairs, `_summary-all.md` and `app-text.md` (A, B, call-only) present. Lane rules mostly held: insurer M1 carries photos + flag, insurer boundary verbatim in M2 (Jennifer, Swathi, Rick, Kentaro), GDPR line only for StethoMe and HealthBeacon, repeatability only in health-platform/fitness, referral easy outs in M2.
- natalie-mckinney-352590161.md line 24: «What is your external innovation team looking for in 2027?» breaks the Eli Lilly account fact «Never: state which team either person sits in».
- michaelmpark.md line 33: M2 value «a dated 3D view of each scan» repeats M1 line 22 «A 3D model shows progress side by side». Rule: one value line Message 1 did not use.
- jorge-cueto-v-74856b7.md line 33: «Each scan takes under 45 seconds from the photos to structured results.» is the prompt's own example sentence, which the prompt marks as «форма, не текст для копирования».
- amberunderwood.md M2: no easy out, although the role is unconfirmed and the summary itself flags it.

### B. Factual accuracy — 3/5
- Numbers clean: two photos, 80+, 112,100 (own sentence), under 45 seconds, §1.2 repeatability verbatim. No client, competitor or drug name. No accuracy/error figure.
- Six hooks state facts that the facts file marks as search-only or undated as if they were certain:
  - marvin-steakley.md line 20: «Pacific Life moves applications between accelerated and traditional underwriting paths automatically.» Source: undated, read through search, exact page not opened. Weakest of the set.
  - swathi-jillella-a2878310.md line 20: «Nationwide sells term life online with no medical exam.» Source: undated, read through search.
  - rickschnierer.md line 20: «Nationwide Financial has an underwriting path that can skip the exam…» Source: undated, read through search.
  - productgeek.md line 20: «Bright Medical Wellness serves members by subscription…» Source: search snippet, site 403. The company profile itself is unverified.
  - amberunderwood.md line 20: «With Employer Connect, Eli Lilly and Company is building new channels…» Source: search summary, page 403.
  - brian-childress-7a77884a.md line 20: «MiCare Path tracks weight and BMI…» Source: undated site.
  - stephen-kay-96b85019.md line 20 is also undated and read through search, but «Pfizer says» softens it.
- rickschnierer.md line 22: «FitXpress adds a measured view». The Smart Scales value is an estimate, so this overclaims next to the lane's «a measured value comes only from the paramedical exam».
- michaelmpark.md line 20: «it is still in phased beta» stretches a 2026-02 source to December.
- natalie-mckinney-352590161.md lines 20 to 22: the hook is LillyDirect (consumer platform), and the pain jumps to multi-site studies. The two are unrelated.

### C. Brand & tone — 2/3
- No banned words, dashes or bans (gate). Judgment lapses:
- Presumed reaction / presumed remit: robert-pittman-43ba2716.md line 33 «Privacy is likely your side of this»; amberunderwood.md line 33 «Data handling is the first thing partners check»; sel…-2371a088.md line 33 «Repeat checks matter most for a testing business».
- Sweeping claim: robert-pittman-43ba2716.md line 22 «most people never use a tape correctly».
- Strained CES clauses, forced by de-duplication, read badly for ESL recipients (the card asks for plain verbs, no idioms): marzabdulrahman.md line 20 «I will see CES 2027 as you will»; amberunderwood.md line 20 «CES 2027 will have both of us»; jennifer-burkmier-86683248.md line 20 «CES 2027 will bring us to the same city»; brian-childress-7a77884a.md line 20 «CES 2027 is on both our calendars».
- Triple list: rickschnierer.md line 22 (photos, Smart Scales estimate, flag).
- app-text.md line 31 «If Las Vegas days are full», line 48 «If Las Vegas is full»: unidiomatic.

### D. Format & structure — 3/3
- Frontmatter `product: fitxpress` and campaign in every per-person file and in app-text.md. `_summary-all.md` is in the prompt's shape with flags and a sample of 5.
- Note: the summary still says «Gate: split-messages exit 1… call length ×23». That was correct when written, and the coordinator has since fixed the gate (`_check.json` hard: []). It should be refreshed before Vadim reads it.

### E. Output quality — 3/4
- Strong: every M1 opens on a company-specific line from the facts, gives a 2-4 part mechanism and asks a real question tied to the role. Sleep.ai (Ben vs Gil) and Lilly (Natalie vs Amber) get different hooks, questions and M2 openers. The DaVita, 23andMe, Hello Heart and StethoMe pairs stay clear of conditions.
- Persona mismatch: markotusevljak.md line 20 hooks a beauty/wellness/consumer ventures manager (ex-Unilever) on Philips' hospital-to-home patient monitoring ecosystem. The Philips Ventures fact fits his remit.
- Persona mismatch: jennifer-burkmier-86683248.md line 24 asks a partnership strategist «What build evidence do you have on the no-exam path today?», an underwriting question, and M2 has no easy out.
- M2 shape is ~60% booth and call boilerplate by design. Same-lane mechanism lines repeat («Smart Scales weight estimate beside the declared weight» ×5, soft note). This is acceptable for an event invite.
- Roughly 10 entries need edits, which is about 20 minutes.

## Campaign-level risk skim (all 23 FX files)

1. **GLP-1 / obesity / weight-loss / drug / condition words:** no hits in copy. Context risk only: amberunderwood.md line 20 (Employer Connect) and natalie-mckinney-352590161.md line 20 (LillyDirect) hook on Lilly platforms built around its obesity drug (fact source URL says so). Both are allowed by the facts' `Use:`, but they point straight at the GLP-1 business. Minors (card: never offer the scan under 16): sel…-2371a088.md line 20 «clubs and academies» followed by «the athlete takes two photos»; jorge-cueto-v-74856b7.md line 20 «families» followed by «the patient takes two photos» with no adult qualifier. pawelelbanowski.md line 22 handles this correctly with «an adult takes two photos».
2. **Client names:** none.
3. **Hooks on search-only/undated facts used as certain:** Marvin Steakley, Swathi Jillella, Rick Schnierer, Uday Anumalachetty, Amber Underwood, Brian Childress (Stephen Kay hedged). Lines as in B.
4. **Role risk:** Amber Underwood line 24 «How do outside technology partners usually reach your programs?» assumes the external innovation remit, and M2 has no easy out. Michael Park line 24 «…to the people you market to?» assumes he markets Pro2col while his headline says CMO elsewhere (M2 line 37 easy out exists). Jennifer Burkmier: no title used (correct), but the line 24 question assumes underwriting ownership and M2 has no easy out. Natalie McKinney line 24 names her team against the facts' Never.

## Top 3 issues (priority for improver)

1. Hooks built on facts marked search-only or undated are written as present-tense certainties (6 people, Marvin worst). The writer should hedge them («Pacific Life describes…», «as listed…») or choose a dated fact.
2. Role-uncertain people get questions that assume the role and M2s without an easy out (Amber, Jennifer). Natalie's question names her team against an explicit Never.
3. Judgment lapses the gate cannot see: an M2 value that repeats M1 (Michael), presumed-remit lines (Robert, Amber, Selcuk), the prompt's example speed sentence copied (Jorge), strained CES clauses (Marz, Amber, Jennifer, Brian C.).

## Coordinator review

(заполняется Claude в чате после автозапуска QC)

## coordinator_review
agreement: ✅ agree (applied all 9 fixes plus the adult qualifiers; Lilly hooks moved off LillyDirect / Employer Connect, stricter than QC, because the campaign bans GLP-1 topics)
top_issue: hooks on search-only or undated account facts stated as certain (6 people); the facts researcher should mark such bullets `Use: attribute only` so the sequencer hedges them itself
