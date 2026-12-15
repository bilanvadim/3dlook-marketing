---
qc_date: 2026-12-15
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-14-latam-glp1-programs/messages/ (cristiangabella.md, bruno-pipponzi-15a692143.md, alexandrelimasi.md, _check.json, _summary-*.md x6)
track: outbound
artifact_type: messages
product: fitxpress
total_score: 12/20
status: marginal
scored: 3 sampled pairs in full; campaign-wide patterns from _check.json (159 people); 2 extra pairs opened only to test the templating question (dramagdalenafarias, dr-ismael-court-b87b2625)
coordinator_review: done
---

# QC Report - message-sequencer - latam-glp1-programs - 2026-12-15

**Artifact:** 3 sampled pairs, `_check.json`, six `_summary-*.md`
**Total: 12/20, marginal.** Don't regenerate. Do a targeted fix round. The hard rules hold. Two Message 1 rules slip (the pain, and card questions used as copy), one M2 points to page content that doesn't exist, and the generic touchpoint nouns make the weakest pairs read like a form.

Scoring basis: `card-messages.md` and `_profiles-mixed-3/4.md` only. The gate result is taken as fact: 0 hard, plus limits, signature, bans, detector and completeness. D is not capped for the missing `product:` in the split files, because `split-messages` writes them. This follows practice since 2026-09-29 and the 2026-12-07 report.

**Clean in the sample (verified):**
- The boundary line is verbatim, once per pair, in M2, in all three pairs.
- There is no data-protection law, no device status, no medication word, no country, no price and no client name.
- The only numbers are "two photos" and "80+ body measurements".
- No M1 has a call ask or a link. Every M2 has the plain page URL and the calendar link last, before `Kateryna`.
- Santa Maria: there is no sale or parent wording. Cristian's former employer, RedSalud, is a campaign account and is correctly left out.
- RD Saude: the Never list holds (no home scale, medication or discounts). Bruno and Alexandre have different hooks and different M2 openers.
- Alexandre's identifier and photo-handling facts match the card and the live page (`workspace/pages/for-glp-1-programs/published-live-2026-12-10.md`, lines 175, 210 and 213).

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 3 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 2 | 3 |
| D | Format & structure | 2 | 3 |
| E | Output quality | 2 | 4 |

## What was wrong (specific)

### A. Adherence - 3/5
- **Two of three M1s have no pain.** The card says "Message 1, in this order (Vadim 2026-11-18)", and standing decision 9 says the same.
  - cristiangabella M1: «In a weight program, the protocol decides when a patient comes in and when a remote check-in is enough.» This states a fact. It names no gap in the method.
  - alexandrelimasi M1 goes from the Vitat line straight to «FitXpress would add one step there.»
  - None of the three says what the company gets in its own terms. In all three it is only implied.
- **Card question targets are used as the question (prompt rule 11).**
  - cristiangabella: «When does your protocol bring a patient in for an in-clinic assessment?» The clinical target reads «when the protocol brings a patient in for an in-clinic assessment».
  - alexandrelimasi: «How is a new data processor reviewed before it enters the Vitat app?» The technical target reads «how a new data processor is reviewed». The gate did not flag this one.
  - Across the campaign, 49 people across 9 target families do the same (`_check.json`).
- **cristiangabella's hook is his title, against prompt rule 1.** The card allows a generic opener at Santa Maria. But the program fact (Programa de Sobrepeso y Obesidad) and his family-medicine headline were both available and neither was used.
- **bruno's M2 does not follow on from M1's question.** The card requires "a value line that continues Message 1's question". M1 asks what the nutritionist has at an online consultation. M2 opens on integration options.
- alexandrelimasi M2 puts the identifier and the photo handling in one sentence. The card says "as their own sentences". This is minor.

### B. Factual accuracy - 3/5
- **bruno M2: «Both options are described at https://3dlook.ai/fitxpress/for-glp-1-programs/» is false.**
  - The live page gives one setup only: «Recommended setup: the SDK together with the API» (published-live-2026-12-10.md, line 175).
  - The SDK-alone option, where the group keeps the photos, is not on the page. The card sources the two options from `fx-online-pharmacy-bmi.md`.
  - A VP who clicks the link will not find the second option.
- **bruno M1: «Between consultations, photos and weights can differ in pose, framing and distance.»** The Account facts for Vitat Cuida list consultations, chat, a progress view and an optional home scale. They mention no progress photos. The pain is pinned to a step the company is not known to have.
- alexandrelimasi M2 calls a use-case landing «The technical overview». The page does have an integration section, so this is minor.
- Numbers are clean. On the per-track compliance override: the boundary line covers it, and the card bans the HIPAA and GDPR lines for this market.
- Sourcing: n/a (outbound).

### C. Brand & tone - 2/3
- **alexandrelimasi M1 opener: «Quick reaction after your profile: platform engineering and a broad software and data mandate at RD Saude.»**
  - "Quick reaction" is the template's hook for news.
  - "after your profile" is not idiomatic English.
  - The colon followed by a list of nouns reads like profile fields pasted in.
  - "broad … mandate" is bio jargon, and the card asks for plain words for second-language readers.
- **bruno M1: «photos and weights can differ in pose, framing and distance».**
  - Weights have no pose.
  - In «FitXpress fixes the pose and framing», an ESL reader can take "fixes" as "repairs".
- **bruno M2 is hard to parse.** It says «There are two ways to integrate. With the capture SDK alone, RD Saude keeps the photos, and the full FitXpress record also returns the structured scan data to the Vitat app.» A reader cannot split this into two options.
- Watch, not a breach: cristiangabella M2 says «gives the team a basis to decide whether a visit is needed». The team still decides, so the claims rules hold. The house phrase is "supports clinician review" (about-me.md).
- The gate found no banned words, dashes or follow-up formulas.

### D. Format & structure - 2/3
- **The lane is not recorded anywhere.**
  - The profiles carry legacy angles (product, retention). The card's lanes are program, clinical, pharmacy, partnership, technical-integration and referral.
  - The file headers say «Angle: product» for Bruno, who is written in the pharmacy lane, and «Angle: retention» for Cristian, who is written in the clinical lane.
  - The summaries map angles to lanes three different ways (mixed-2, Hapvida and mixed-3).
  - Because of this, the lane-bound rules can't be audited per file:
    - continued participation in the program lane
    - Smart Scales only in pharmacy and clinical
    - repeatability only in clinical and technical-integration
- `_summary-hapvida-notredame-intermedica.md` says «soft notes: several». The format asks for a number.
- In all three pairs, paragraphs are at most 2 sentences, the question stands on its own line and the signature is correct.

### E. Output quality - 2/4
- **What works:**
  - Bruno's hook (from CEO of Vitat to Health Business VP) comes from the profile and is true.
  - Both RD Saude M1s name the Vitat app and its consultations.
  - Alexandre's M2 suits a CTO: SDK with API, identifiers, photo handling and the legal@ pointer.
- **cristiangabella reads as a form.** It restates his title, then a generic weight-program line, then the hedge «the clinic's app or web flow», then the card's question.
- **Same-city twin at another company.** dramagdalenafarias (NuClinic, also in Santiago) has the same question word for word. The two M2 value lines say the same thing:
  - «gives the team a basis to decide whether a visit is needed»
  - «gives the physician a dated record to review and to decide whether a visit is needed»
  They are two obesity physicians in one city.
- **Within Santa Maria (6 people):** cristiangabella and dr-ismael-court share a near-verbatim product sentence. Vadim's 2026-11-20 rule allows this. It is noted only for the forward risk.
- **M2 shape.** In all three, M2 is four one-line paragraphs: value line, boundary line, page sentence, calendar sentence.
  - Across the campaign, 26 M2s put a label before the link («The page is here:»).
  - alexandrelimasi's «For a technical call: https://…» follows the same pattern, but the gate missed it.

## Templating verdict (coordinator question)

- **Per recipient:**
  - Bruno: no, it does not read templated.
  - Alexandre: the body doesn't, but the opener does.
  - Cristian: yes.
- **The 63/37/22 counts are not what a recipient sees.** Nobody receives two companies' messages, and «at each scheduled check-in» is the live page's own wording (published-live, lines 168 and 284).
  - These phrases read as templated only where they replace the company's own touchpoint.
  - The RD Saude pairs name the Vitat app and its consultations, and they read personal.
  - Cristian's pair says «those check-ins» and «the clinic's app or web flow», and it reads like a form.
- **The real cross-company exposure is narrow:** two prospects in the same city and specialty. Cristian and Magdalena are the example. The gate lists 4 cross-company pairs with the same question.
- **Most reusable fix: a per-account touchpoint line in the card, plus one gate check.**
  - The card gets one line per account, taken from Account facts. Examples:
    - Vitat Cuida's 3 online consultations
    - Viva Leve's weekly online group meetings
    - Morsch's monthly chat or video follow-up
    - OCC's video check-ins at weeks 6 and 12
    - Vivir Liviano's teleconsultations
    - Santa Maria's Programa de Sobrepeso y Obesidad
  - The gate checks that the M1 mechanism sentence carries that touchpoint, or the program or app name.
  - «scheduled check-in» and «the program's own app» stay as the fallback only where Account facts give no touchpoint (Hapvida, Keralty Mexico).
  - This removes all three phrase families at the source. It is about 26 card lines, code can check it, and it needs no per-person rule.
- **Second, cheap:**
  - Have the card render question targets as topics, not as ready-made indirect questions. 49 people copied the targets.
  - Whitelist the card's licensed verbatim lines in the "card wording as copy" check. Alexandre's photo-handling and identifier phrases and the MSG-4 «stay wherever the protocol requires» are licensed. Flagging them teaches everyone to ignore that check.

## Top 3 issues (priority for improver)

1. **M1 is missing the pain** (2 of 3 in the sample) **and uses the card's question target** (2 of 3, and 49 campaign-wide). Both are explicit rules. The gate does not check the first, and it reports the second only as a soft note.
2. **bruno M2 says the GLP-1 page describes two integration options. It describes one.** Check every pharmacy-lane M2 that points to the page for the options.
3. **Generic touchpoint nouns replace the named ones in Account facts.** This gives the templated read (Cristian) and the same-city twin at another company (Cristian and Magdalena).

## Fix list (person id → batch → what must change; no replacement wording)

1. **cristiangabella, `_batch-mixed-4`:**
   - M1: add a pain about the method.
   - M1: build the opener on the Santa Maria program fact or on his headline.
   - M1: the question must not be the card target, and must not match Magdalena's.
2. **cristiangabella or dramagdalenafarias (`_batch-mixed-5`), M2:** change one of the two value lines. They say the same thing to two physicians in Santiago.
3. **bruno-pipponzi-15a692143, `_batch-mixed-3`:**
   - M1 pain sentence: fix the grammar (weights have no pose).
   - M1 pain sentence: don't pin it to photos Vitat isn't known to take.
   - M1: replace "fixes".
   - M2: make the two options readable as two.
   - M2: drop the claim that the GLP-1 page describes both options.
   - M2: tie the value line to M1's question.
4. **alexandrelimasi, `_batch-mixed-3`:**
   - M1: rewrite the opener and add the pain.
   - M1: the question must not be the card target verbatim.
   - M2: put the identifier and the photo handling in separate sentences.
   - M2: drop the «For a technical call:» label.
5. **Campaign-wide sweep:**
   - pharmacy-lane M2s that say the page describes the options
   - the 49 questions taken from card targets
   - the 26 M2s with a label before the link
6. **Out of sample, coordinator check:** `_summary-mixed-5` reports the greeting «Hi Dra Escaffi,». The card rule is first names only.

**Pipeline, not the writer:**
- `outbound_pack.py profiles` should emit the card lane, or the batch format should carry `lane:`.
- Add the per-account touchpoint field and its gate check.
- Gate gaps:
  - The label-before-link check misses the «For a …:» form.
  - The technical-lane question target was not caught.
  - Licensed verbatim lines need whitelisting in the card-wording check.

## Coordinator review

(filled in by Claude in chat after the auto-QC)

agreement: agree
top_issue: Message 1 without the pain sentence and card question targets used as the question (49 people); one Message 2 claims the page describes an integration option it does not.
action: fix round on all six batches 2026-12-15 before Vadim's sample review (brief: workspace/outbound/campaigns/2026-12-14-latam-glp1-programs/messages/_fix-round-2026-12-15.md): pain sentence in every Message 1, questions re-asked in the writer's own words, the company's own touchpoint in the mechanism sentence, no claims about what the page lists, copy defects, real first names. Pipeline notes (lanes not recorded in profiles, two gate misses) are not fixed in this round.
