---
qc_date: 2026-12-17
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-17-us-glp1-post-likers/messages/ (12 sampled pairs + _check.json; _batch-mixed-1.md and _batch-mixed-2.md read in full for the Virta 8 and campaign-wide greps)
track: outbound
artifact_type: messages
product: fitxpress
round: 2
total_score: 11/20
status: failed
scored: against card-messages.md + _profiles-mixed-1.md + _profiles-mixed-2.md only; gate (hard 0, soft 34) taken as fact
coordinator_review: pending
---

# QC Report - message-sequencer - us-glp1-post-likers - round 2 - 2026-12-17

**Total: 11/20, failed** (round 1: 9/20, failed).

**What changed:** the three round-1 boundary breaches are fixed. Also fixed: the mixed-1 M2 skeleton, the copied soft ask, the labels before the link, the greetings and the M1s with two question marks. The regeneration added two new systematic defects:
- Hlib claims he wrote the 3DLOOK page in 12 M2s.
- 6 M1s say «data stays with the care team». That is not a compliance.md form, and the BAA line in the same pair contradicts it.

Presumed-knowledge openers («you know…», «you have seen…») are now the most common M1 frame: 22 hits in mixed-1.

**Recommendation:** no third regeneration. Hooks, value lines and closings are now sound. Every open item is a sentence-level fix on named people. Run one fix round over the classes in Top issues, re-run `check-messages`, then re-QC only the people touched.

**Clean (verified):**
- Compliance: the US / health line is verbatim, once per pair, 44/44 (43 in M2, drdarrenwhite in M1). It is never stacked with a second compliance line.
- The boundary line is verbatim in every M2.
- No calendar link, no tracked-like wording, no client name, no drug name, no price.
- _check.json: all 34 soft notes are the pack boundary line, which the rule makes verbatim (allowed 2026-11-20). All are benign. The gate catches none of the phrase-level repeats below.

## Round-1 findings: status in this sample

| # | Round-1 finding | Status |
|---|---|---|
| A1 | M1 with 2 question marks (sean, rick, franko, gnovacheck) | **Fixed.** One «?» in every sampled M1. The gate now enforces it. |
| A2 | Pilot cut short, assumes a program (sean, dave, janet, rick) | **Partly fixed.** The pilot is gone from sean, rick and janet, and dave's is now whole. **abbey** (new instance) has no intake, no agreed observation period and no next scope. joel-a-jackson (outside sample) has the same gaps. |
| A3 | «Would a short call make sense?» ×27 | **Fixed.** All 12 closings differ. The only repeats are «A short call with you works» (chelsea, perry) and «compare notes» (rick, joonas). |
| A4 | Labels before the link | **Fixed.** No labels. See new finding N1 for what replaced them. |
| A5 | M2 with no value point that M1 did not use; speed example sentence copied ×6 | **Fixed.** Every sampled M2 has a new point, and the speed sentence is out of hazel and abbey. Partial repeats: chelsea («dated progress they see»), suzette («structured, dated data to review»), joonas («the record per scan arrives through the API»). |
| A6 | Greetings with titles or initials | **Fixed.** |
| A7 | Virta hooks taken from the title | **Fixed.** All 8 Virta hooks now come from a profile detail. |
| B1 | chelseagerman implies Virta runs FitXpress | **Fixed** («the program's own app»). |
| B2 | kimberly sends body data to advisors | **Fixed**, but the replacement line is new finding N2. |
| B3 | suzette routes data to Molina population health | **Fixed.** The M1 question now asks whether Molina has a program. Residual in M2: «For programs run by partners» presumes partner-run programs (N8). |
| B4 | chadaltman «Founder to founder» | **Fixed.** The same class came back as N1. |
| B5 | 34,000 strengthened (jacob, orlando) | **Fixed.** The orlando sentence stands bare, and jacob now uses 100+. |
| B6 | Pain pinned to the company (abbey, perry, shaminie, darren) | **Fixed.** |
| B7 | Program-unclear companies treated as running a program | **Fixed in sample.** joonas, sean and rick now ask about a program. |
| B8 | MSG-4 line misapplied (hazel, william) | **Fixed.** It is removed from both and kept only for askdrnandi and john-barnes. |
| B9 | abbey: speed presented as nurse time | **Fixed.** |
| C1 | Presumed-reaction bridges (9) | **Not fixed.** The form changed: 22 hits in mixed-1 (11 in M1, 11 in M2) and 8 in this sample (list under C). |
| C2 | Dangling «It» | **Fixed.** |
| C3 | Double easy out | **Not fixed:** kimberly, orlando, and cynthia (outside sample). |
| C4 | Post hook gives the post a view | **Partly fixed.** The Sami hooks now keep «the cost of». A new attributing verb, «brings up», appears in suzette, orlando, kathryn and johanna. |
| D1-D2 | _summary-mixed-1 angle counts; soft notes given as prose | **Fixed** (18/2/2/13; 34). |
| D3 | Lane not recorded per file | **Not fixed** (pipeline): jennifer shows «Angle: retention», and matthew and joonas show «technical-integration». |
| E1 | Virta 8 read as one template | **Largely fixed.** Residual shared frame, see the next section. |
| E2 | perrybroeseker written to a clinical owner | **Fixed.** The M1 question is about walking an employer through the program. |
| E3 | kangbryan (ceramics) | **Fixed** (held). |
| E4 | 112,100 sent to non-CEOs | **Fixed** (kimberly, perry and joonas now use 100+). Residual: in rick's M2 it is not its own sentence (N9). |
| E5 | Watch: 34,000 sent to weight-management competitors | **Partly fixed.** It is gone from chelsea and jennifer and stays in orlando (eMed). |

## Virta 8: do they still read as one template?

Mostly not. The round-1 skeleton «[function] at Virta means X» is gone. All 8 hooks are profile-specific (Castlight, Calibrate APRN, Premise Health, Sword, Wisdo GLP-1 coaching, the «off-ramp» headline, PBM partnerships, RWE). Seven of 8 M2 value lines differ. A residual frame remains, and two pairs would read as merged if forwarded side by side:
- **M1 opener:** 5/8 use «[prior role], you know / you have seen / you have heard / gave you a view of [what X]»: kimberly, hazel, chelsea, cynthia, jennifer.
- **«no split between fat and lean mass»:** 6/8 Virta M1s, and 15/35 M1s across mixed-1.
- **«data stays with the (program's) care team»:** 3/8 (kimberly, chelsea, brendan).
- **hazel and jennifer ask the same question:** «what would you want in front of you at a remote check-in besides weight?» / «What does a coach at Virta have in front of them at a check-in besides weight?». abbey (ex-Virta, now Salvo) asks it a third time.
- **kimberly and brendan share the M2 value point:** «no scanning hardware… the member's own phone the device» / «needs only the member's phone, with no scanning hardware».
- **kimberly and mark end the same way:** «…or take a short call yourself?» / «…or take a brief call yourself.»
- **4/8 M2s claim authorship** (N1): kimberly, jennifer, cynthia, mark.
- The middle paragraph of every M2 (compliance line plus boundary line) is identical ×8. The rules require this, so it is not penalized.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 3 | 5 |
| B | Factual accuracy | 2 | 5 |
| C | Brand & tone | 1 | 3 |
| D | Format & structure | 2 | 3 |
| E | Output quality | 3 | 4 |

## New findings (person · exact phrase · fix)

### A. Adherence - 3/5
- **N5 matthewleespaulding M2:**
  - Phrase: «On effort: a basic integration typically takes 2-4 weeks.»
  - Problem: the glp1 pack lists «integration time» under "Out of cold copy for this page". The card also offers the line to the technical-integration lane, so the card contradicts itself.
  - Fix: replace it with an SDK/API or no-hardware point.
- **N6 joonasisoininen M1:**
  - Problem: there is no pain part. «a body scan is useful to a team when it arrives as data it can build on» is a general claim that could go to any company (MSG-7).
  - Fix: add one of the pack's pain topics, about the method.
- **N7 abbey-stalder M2:**
  - Phrase: «A selected cohort scans at each scheduled check-in, a comparable cohort keeps the usual flow, and we review care-team review time per record and data completeness together afterward.»
  - Problem: intake, the observation period agreed before the start, and the next deployment scope are missing.
  - Fix: give the whole pilot or drop it. joel-a-jackson has the same problem.

### B. Factual accuracy - 2/5
- **N1 False authorship, 12 of 35 mixed-1 M2s.** Hlib (lead gen) claims he wrote the 3DLOOK landing page. This is the same class as round-1 «Founder to founder».
  - In sample:
    - kimberly «I wrote the page https://… for the people who own program design.»
    - jennifer «…is the one I wrote for program teams.»
    - perry «I wrote the GLP-1 program flow up at…»
    - matthew «I put the care-team side at…»
  - Outside sample: amber «I put the details», tedvickey «I wrote up», lauren «My write-up», gnovacheck «A page I wrote», chadaltman «My description», john-barnes «I described», cynthia «it is my page», marklindroth «I put the page».
  - Fix: the page is 3DLOOK's, or neutral. No first-person authorship.
- **N2 «data stays with the care team», 6 M1s.**
  - In sample:
    - chelsea «Members see dated progress, and the data stays with the program's care team.»
    - kimberly «…and the data stays with that team.»
    - perry «Body data stays with the care team.»
    - suzette «…one timestamped record per scan that stays with the program's care team.»
  - Outside sample: pascal, brendan.
  - Why it is wrong:
    - It is not one of the common rule's data-handling forms.
    - 3DLOOK stores measurements unless the contract says otherwise (CLAUDE.md §12).
    - The BAA line in the same pair says 3DLOOK handles the data as a business associate.
  - This was the round-1 fix for kimberly, overcorrected.
  - Fix: delete it, or use a pack form (one timestamped record per scan through the API, linked by the program to the patient record).
- **N3 hazel-levine M1 breaks Virta's «Never: imply Virta needs verified body data».**
  - Phrase: «usually a weight the member enters» followed by «A Smart Scales weight estimate allows the clinician to compare it with the entered weight against thresholds the program sets.»
  - Fix: no Smart Scales cross-check at Virta. Use another part from «What the scan is».
- **N4 orlando-garcia M1 reads as current use.**
  - Phrase: «For eMed's employer programs and channel partners, FitXpress adds a guided two-photo scan inside the program's own app…»
  - Problem: a present-tense claim scoped to eMed. The common rule says nothing may imply a prospect uses FitXpress.
  - Fix: make it conditional, or make the sentence generic.
- **N8 suzette M2.**
  - Phrase: «For programs run by partners, the scan gives…»
  - Problem: it presumes Molina has partner-run weight programs (Never: say Molina runs a weight program).
  - Fix: drop the presumption.

### C. Brand & tone - 1/3
- **Presumed-knowledge bridges (round-1 C1, not fixed).**
  - In sample, M1:
    - kimberly «you know how a partner's offer lands»
    - hazel «you have seen what a remote check-in hands a clinician»
    - chelsea «you have heard how programs explain progress»
    - jennifer «you know what a coach works with»
    - abbey «means you know what a nurse opens»
    - matthew «you know how much a model gains from a structured field»
  - In sample, M2:
    - seanmehra «For a CEO weighing a build»
    - rickhudson1 «As a co-founder you may want the scale of it»
  - Outside sample, 14 more: amber, ted, lauren, emmett, franko, gnovacheck, jake ×2, gina, bailey, askdrnandi, janet, shaminie, cynthia.
  - Fix: state the observation without telling the reader what they know or want.
- **Double easy out (round-1 C3, not fixed).**
  - kimberly sends three pointers in one pair:
    - M1 «Who at Virta decides…?»
    - M2 «…for the people who own program design.»
    - M2 «Would you pass me to that person…?»
  - orlando: «You can forward this page to the right person:» followed by «…or is there someone at eMed who owns the program app?».
  - Fix: one pointer per pair, in the closing.
- **The post hook gives the post a view.**
  - suzette «…brings up a measurement question for weight programs»
  - orlando «…brings up how much time sits between touchpoints»
  - Neither topic line carries this view.

### D. Format & structure - 2/3
- **N10 `_summary-mixed-2.md` is stale and wrong on compliance.**
  - It says «People: 10» (there are 9).
  - It says «No HIPAA/BAA compliance line used, per campaign rule of no HIPAA wording in cold copy», but all 9 mixed-2 pairs carry it.
  - It lists «Jake (Longevitix)» and `jacob-centra.md`, which are in mixed-1.
  - A reviewer reading it gets the compliance status backwards.
  - Fix: regenerate the summary.
- The lane is still not recorded per file (pipeline).

### E. Output quality - 3/4
- **N11 Clone opener across companies:** suzette's M1 opening sentence matches kathryn-brady's word for word except «employer» and «says»: «Sami Inkinen's post on a new paper comparing the cost of nutrition therapy and GLP-1 therapy brings up a measurement question for (employer) weight programs: scale weight alone shows how much was lost, and (says) little about fat and lean mass.» Fix: rewrite one of them.
- **N12 Clone question:** hazel / jennifer / abbey, quoted above. Fix: give one of the two Virta people a different question.
- **Phrase-level repeats:**
  - «no split between fat and lean mass» is in 15/35 mixed-1 M1s.
  - «It returns 80+ body measurements and fat and lean mass estimates beside weight» is in 6/9 mixed-2 M1s.
  - «3DLOOK has worked with 100+ clients since 2016, including weight management programs.» is the second sentence of 6/9 mixed-2 M2s. A forwarded mixed-2 pair reads as the same frame.
- **N9 rickhudson1 M2:** «…112,100 scans in 2025 across all 3DLOOK customers, with web and mobile SDKs and no scanning hardware.» The card requires 112,100 as its own sentence. Fix: split the sentence and drop the role bridge.

## Top issues (priority for the fix round)

1. **N2:** delete «data stays with the (program's) care team» from chelsea, kimberly, perry, suzette, pascal and brendan. It is an off-form data-handling claim that contradicts the BAA line in the same pair.
2. **N1:** remove Hlib's first-person authorship of the page from the 12 M2s listed.
3. **Presumed-knowledge bridges:** fix the 22 in mixed-1, plus 4 targeted fixes:
   - hazel: Smart Scales at Virta (N3)
   - orlando: present tense (N4)
   - matthew: integration time (N5)
   - suzette or kathryn: clone opener (N11)

## Pipeline, not the writer

- Gate patterns worth adding:
  - first-person authorship next to the page link (`I wrote|my page|I put|my write-up|my description|I described`)
  - «stays with» next to data, record or body data
  - `you know|you have seen|you have heard|you may want` in M1
  - an M1 sentence of 80+ characters repeated across companies within one batch (kathryn/suzette)
- `card` emits the 2-4 weeks integration line for technical-integration even when the use-case pack bars integration time. The card should drop it when the pack lists it under "Out of cold copy".
- `_summary-*` files are not rebuilt after a fix round (mixed-2). `split-messages` could regenerate the counts and the compliance status from the batch.
- notify.py was not run: this QC run had no shell tool.

## Coordinator review

(filled in by Claude in chat after the auto-run)

## Coordinator review

agreement: ✅ agree
top_issue: the regeneration traded the old template for new stock forms (first-person page authorship ×12, «data stays with the care team» ×6, presumed-knowledge openers ×22).

Applied 2026-12-17: fix round on named people in both batches. The three classes plus paragraph-opening labels («On scale:») are now hard gates for campaigns from 2026-12-17 (`PHRASE_GATES`, suite 255/0); the coordinator removed six «On X:» labels by hand (112,100 and speed as their own sentences). Final gate: 44 people, 88 messages, 0 hard, 34 soft (the required boundary and compliance lines). No round 3 opus QC: fixes are sentence-level and verified by the gate. Cross-company repeats («made me think» ×11, «no split between fat and lean mass» ×12) left: different companies (only «no split» repeats inside Virta, in 2 of 8, which QC r2 allowed), Vadim's «repeats OK if they fit».

