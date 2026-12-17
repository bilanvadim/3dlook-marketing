---
qc_date: 2026-12-17
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-17-{uk,eu,latam}-glp1-post-likers/messages/ (6 people, _batch-all.md x3)
track: outbound
artifact_type: messages
total_score: 12/20
status: marginal
coordinator_review: pending
---

# QC Report - message-sequencer - non-US GLP-1 post-likers (SLOTS, P4 first test) - 2026-12-17

**Artifacts:** UK `robin-fackrell-b09919294` (Katerina) · EU `ilian-grigorov-…`, `mennovandereijk`, `andrej-nikic-clinic-collab`, `adrian-kochsiek` (Olena) · LatAm `gracelealcruz` (Kateryna)
**Total: 12/20, marginal.** On the round-1/2 convention, where the D cap for a missing `product:` frontmatter was not applied, this is **13/20**. The baselines scored 9 and 11.
**Gate:** 0 hard, 0 soft, taken as fact. Every finding below is something the gate does not see.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 3 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 2 | 3 |
| D | Format & structure | 1 | 3 |
| E | Output quality | 3 | 4 |

## P4 verdict

1. **M1 reads naturally in 6/6.** M1 contains no fixed line apart from the greeting and signature. Opener, product and question flow as one message, each with exactly one «?». The script removed the round-1 greeting errors.
2. **M2 shows the seams.**
   - The verbatim boundary line sits as a standalone disclaimer between value and link in 6/6. It is a non sequitur for ONVY (a wearable coaching app) and Blue Longevity (no treatment program).
   - `{calendar}` lands right after «point me to whoever…:» in 2/6 (Robin, Grace), where the URL reads as the person to point to.
   - The calendar link is never alone on its line, which common.md requires. This happens in 6/6.
3. **Fixed vs recurring.**
   - Fixed: the classes that came from free-form M2s. These are authorship, «data stays with», labels, double easy outs and two «?». Presumed bridges fell from 22 to 1.
   - Still recurring: the classes that live inside the writer's slots. The post hook gives the post a view in 4/5. The pain is pinned to the company in 2/6. The pilot is cut short (1/1). Andrej's M2 uses the speed example as copy and repeats M1. Phrase repeats remain within Olena's four.

### Round-1/2 defect classes: status

| Class (round 1/2) | Now |
|---|---|
| Two «?» in M1 | Fixed, 0/6 |
| Non-first-name greeting | Fixed (script `greet as`) |
| False sender identity / authorship of the page | Fixed, 0/6 |
| «data stays with the care team» | Fixed, 0/6 |
| Implies the prospect uses FitXpress | Fixed: «could add», «could carry» |
| Body data routed to employers or health plans | Fixed, 0/6 |
| Double easy out | Fixed, 0/6 |
| 112,100 sent to non-CEOs | Fixed: only Ilian (Founder & Chairman) gets it |
| Presumed-reaction bridges | Down from 22 to 1 (Ilian) |
| Label before the page link («The page for GLP-1 programs:») | Label gone. A softer frame «The page for GLP-1 programs shows…» appears 3/6 |
| Soft-ask clone («Would a short call…») | Becomes «If a short call … is useful, … here:», 3/4 within Olena |
| **Post hook gives the post a view** | **Recurs, 4/5 hooks** |
| **Pain pinned to the company** | **Recurs, 2/6 (Robin, Grace)** |
| **Pilot cut short** | **Recurs, 1/1 pilot (Grace)** |
| **Prompt speed example used as copy / M2 repeats M1** | **Recurs (Andrej; Ilian partly)** |
| **Phrase-level repeats** | **Recurs:** weight-only pain 5/6; «3DLOOK has worked with 100+ clients since 2016, including weight management programs.» 3/6 |
| MSG-4 line copied from the card | Recurs: Ilian verbatim, Robin «your protocol» |
| Summary stale or wrong | Becomes missing: UK and LatAm have no `_summary-all.md` |

## What was wrong (specific)

### A. Adherence - 3/5
- **Post hook gives the post a view.** The campaign rule says «never attribute a view the topic line does not carry». It is filed under A here, while the baselines filed it under C. Four of five hooks break it:
  - ilian: «…points at a gap any clinic with a baseline assessment knows»
  - mennovandereijk: «In the GLP-1 program stack Max Mamoyco describes, … follow-up often rests on scale weight»
  - andrej: «…fits a branded patient portal closely: after digital intake, progress between visits is mostly scale weight»
  - adrian: «…the arc Max Mamoyco lays out for a GLP-1 program stack, and the data between those two points is mostly scale weight»
  - Only Grace («made me think about the weeks between clinic contacts») keeps the hook clean.
- **Pilot not whole** (gracelealcruz M2). «…Scan completion and data completeness for care-team review would be the measures, reviewed together.» It is missing «the next deployment scope set from them». The rule is whole or not at all.
- **Speed sentence** (andrej M2). «The scan returns fat and lean mass estimates, under 45 seconds from the photos to structured results.»
  - Common rule: speed goes in its own sentence. This one is glued to a claim.
  - The sentence is the prompt's rule-12 example used as copy.
  - It repeats M1's «fat and lean mass estimates».
- **M2 value point repeats M1** (ilian). «Each scan gives the care team one dated record to review» restates M1's «one timestamped record per scan».
- **Card wording used as copy:**
  - ilian «Clinic assessments stay wherever the protocol requires them.» is verbatim from the card's «The idea».
  - robin «…wherever your protocol requires them.» is also a misfit. Epoch has no known in-clinic body-composition step, and MSG-4 applies only where there is one.
  - The pain bullet «shows how much was lost, not how much of the loss was fat and how much lean mass» is near-verbatim in robin, grace, menno and andrej. The rule says «finds the words».
- **Lane misread** (robin). He co-founded Epoch Metabolic (account facts), and his bio says «co-leading a biomarker-driven program». He was still written as `retention` → referral.
- No compliance line was used. This is correct under common.md («Outside the US: no … GDPR wording in cold copy unless … allowed by name»). The card's Compliance section and prompt rule 7 still say one line is mandatory, and the EU summary does not flag this.

### B. Factual accuracy - 3/5
- **gracelealcruz M1 contradicts the account fact.** «When follow-up at Clivi is remote, a scale shows how much weight was lost but not how much of it was fat and how much was lean mass.»
  - The Clivi account fact says its app already tracks «body composition, food intake, weight and glucose».
  - The pain is also pinned to Clivi.
  - Grace's first reply would be «our app already tracks that».
- **robin M1 pins the pain to Epoch.** «for a structured 12-week program like the one at Epoch Metabolic, scale weight between sessions shows how much was lost»
  - It pins the pain to Epoch and presumes weight-loss tracking.
  - Placed after «New GLP-1 treatment options…», it implies a GLP-1 or weight program. The account facts say: Never say it runs a GLP-1 program.
- **robin M2 ask.** «or you can point me to whoever runs the program at Epoch Metabolic» is addressed to the co-founder and co-lead of that program.
- **Clean on numbers and names.** Every number is from the card: 80+, two photos, under 45 s, 100+ (pack form), 112,100 (own sentence, CEO/founder). No client, competitor or drug is named. «sites planned», not open, for Blue Longevity. Clear.bio is not called GLP-1 or weight-loss. Clinic Collab and ONVY get no partnership or integration claims.
- Sourcing: n/a (outbound).

### C. Brand & tone - 2/3
- **Presumed reaction** (ilian M1): «a gap any clinic with a baseline assessment knows».
- **Reading-process word** (mennovandereijk M2 link): «The page below walks through…». The URL is inline, not below. This is the same family as the banned «see below».
- **«also» with no antecedent at the start of M2:** menno «The patient also sees dated progress», robin «…also give each person a dated picture». M2 is read after five days of silence.
- **Clunky syntax:**
  - menno «could add, through FitXpress, 80+ body measurements…»
  - andrej «shows how much was lost and little about fat and lean mass»
  - adrian's inverted «Onboarding to long-term engagement is the arc…»
- **Clean:** no em dash, banned word, «so» benefit, «plus», British spelling, drug name or tracked-like wording.

### D. Format & structure - 1/3
- **Hard cap applied:** the per-person files have no frontmatter and no `product:`. This comes from the pipeline: the slot format has no field for it. Round 1/2 did not apply the cap. Without it, D = 2.
- **Missing summaries:** UK and LatAm have no `messages/_summary-all.md` (prompt step 5). As a result, nothing about Robin's lane or Grace's Clivi conflict reached Vadim.
- **Calendar link placement:** the link is glued to the ask sentence in 6/6. common.md says «alone on the last line before the signature, nothing glued to it». The cause is the slot format (`ask` carries `{calendar}`), not the writer.
- Char counts are within limits. The highest M2 is Grace at 666/700. The EU summary counts are correct.

### E. Output quality - 3/4
- **M1 questions are strong and specific:**
  - ilian «keep follow-up data comparable across the three locations»
  - andrej «something Clinic Collab offers its clinics, or does that stay with each clinic»
  - adrian «something ONVY's brand partners ask for next to wearable and lab data»
  - menno «when the dietitians review progress between appointments»
- **One pain for five people:** 5 of 6 pick the same weight-only topic. The other topics on the list go unused: clinic baseline, typed weight, unposed photos, undated progress. Only Ilian differs.
- **Olena's four read as one frame in M2:**
  - «The page for GLP-1 programs shows…» ×3 (ilian, andrej, adrian)
  - «If a short call … is useful, (pick a time | my calendar is) here:» ×3
  - The pack says the link sentence «differs each time».
- **Robin's M1 opener is generic.** «New GLP-1 treatment options are pushing metabolic health into more conversations» could go to anyone (MSG-7), and his bio goes unused.
- **Near-clones across campaigns:**
  - Robin's and Grace's product slots are about 80% the same.
  - Ilian and Grace share a 15-word hook clause.
  - Different senders make this low-visibility.
- **M2 opens cold** (ilian): «There were 112,100 scans in 2025 across all 3DLOOK customers.» It is a statistic with no bridge.

## Top 3 issues (priority for improver)

1. **Grace and Robin M1 must be fixed before sending.**
   - Grace's pain contradicts Clivi's account fact (its app tracks body composition).
   - Robin's pain is pinned to Epoch and implies a weight program.
   - Robin's M2 asks a co-founder to point to «whoever runs the program».
2. **Post hook gives the post a view, 4/5 (ilian, menno, andrej, adrian).** The prompt needs a hard line, and the gate needs a pattern. The pattern: the author's name followed within one sentence by `points at|describes|lays out|fits … :` and then a claim.
3. **Script seams in M2:**
   - Put `{calendar}` alone on its own line. This also removes the «whoever owns it: URL» misread.
   - Place the boundary line after the link or before the ask. Do not place it between value and link.
   - Decide whether channel partners and non-treatment clinics (ONVY, Blue Longevity) get the boundary line in this form.

## Pipeline, not the writer
- **Slot format vs common.md:** `{calendar}` is inline, but the rule wants it alone on its line. Change one of the two.
- **Missing fields:** the slot output has no frontmatter or `product:` in the per-person files.
- **Card contradictions that remain:**
  - Compliance: common.md says none outside the US, while the Compliance section and prompt rule 7 say one line is mandatory.
  - Speed: prompt rule 12's example sentence conflicts with common.md's «own sentence».
- **Gate patterns worth adding:**
  - «below» within 10 words before `{page}`
  - a value slot that opens with «also» or «The patient also»
  - an ask slot ending «whoever … :» before `{calendar}`
  - a link-slot opening repeated across the batch («The page for GLP-1 programs shows»)
  - the pack's pain bullet near-verbatim («how much was lost … fat and … lean mass»)
- **No notification sent:** notify.py was not run because this QC run had no shell tool.

## Coordinator review

(filled in by Claude in chat after the auto-QC run)

## Coordinator review

agreement: ✅ agree
top_issue: M2 assembly put the fixed boundary line between value and link, and an easy out before the calendar link; writer-side hook and pain classes recur.

Applied 2026-12-17: assembly order now value → link → boundary (+US line) → ask → calendar alone on its line; `{calendar}` in `ask` is refused; per-person files carry `product:` / `campaign:` frontmatter (closely-pull skips it); card note: compliance in cold copy is decided by `common.md`; sequencer prompt rule 7 (packs decide the compliance line) and rule 12 (speed as its own sentence, the old example was copied in 8 messages). Fix round on all 6 people by one fresh sequencer. P4 first read: 12/20 (13 without the frontmatter cap) vs 9 and 11 on the free-form US campaign; one sequencer call per campaign at 62-71K tokens, mostly the ~50 KB card.

