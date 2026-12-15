---
qc_date: 2026-12-15
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-14-eu-glp1-programs/messages/ (emilia-wu-872911b7.md, albertoaliagaverdugo.md, adrian-schneider-21643123.md, _check.json, _summary-*.md x6)
track: outbound
artifact_type: messages
product: fitxpress
total_score: 11/20
status: failed
scored: 3 sampled pairs in full; 30 Capio pairs read in _batch-capio-1/2 (28 unit heads); the 6 fix-round M2s; campaign-wide patterns from _check.json and a grep over the 7 batch files
coordinator_review: done
---

# QC Report - message-sequencer - eu-glp1-programs - 2026-12-15

**Artifact:** 3 sampled pairs, `_check.json`, six `_summary-*.md`
**Total: 11/20, failed (one point under marginal).**

**Recommendation:**
- Regenerate the 50 Capio pairs with a different skeleton.
- Run a targeted fix round on the other 165 people.

The three sampled pairs need only light edits. The fail comes from campaign-wide patterns and from two hard-stop breaches outside the sample.

**Scoring basis:**
- I scored against `card-messages.md` and `_profiles-mixed-1/3.md` only.
- I took the gate result as fact (0 hard).
- D is not capped for the missing `product:` in the split files, because `split-messages` writes them. This follows practice since 2026-09-29 and today's latam report.

**Clean (verified):**
- **Compliance line:** verbatim, once per pair, in M2. Each pair uses its lane's line: the medical-device line for Emilia and Alberto, the GDPR line for Adrian.
- **Numbers:** the sampled pairs use only "two-photo" and "80+ body measurements". The repeatability sentence appears once, word for word (Alberto, clinical lane, where it is allowed).
- **Bans:** no drug, price, client or device name in the sample.
- **34,000 line:** absent at Embla, Balance and TeleClinic (Yazen markets). Campaign-wide it appears only at Irish Life Health, LUX MED, Webdoctor.ie and SmartScripts, all marked "34,000 allowed".
- **Former employer:** Alberto's Quirónsalud role is not named. Quirónsalud is a campaign account, so this is correct.
- **Pilot design:** Emilia's M2 has all four parts, with continued participation as a pilot measure and never as a promise.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 3 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 1 | 3 |
| D | Format & structure | 2 | 3 |
| E | Output quality | 2 | 4 |

## What was wrong (specific)

### A. Adherence - 3/5
- **M1 has no pain in 2 of 3 sampled pairs.** The card rule is "Message 1, in this order (Vadim 2026-11-18)".
  - Emilia goes from the recap fact straight to «FitXpress adds...».
  - Adrian goes hook, then mechanism, then question.
  - In technical-integration it is systematic. I read six tech M1s (Adrian, Josep, Tomasz, Jose Luis, Marcel, Miika) and none has a pain. Josep's «a place where a guided scan could add data» is not one.
- **Adrian's M1 has no Account-facts line.** «You have built both the doctor side and the app side at TeleClinic» is about him, not the company. The TeleClinic facts (the follow-up after the first video consultation, the repeat visit) go unused.
- **"What the company gets" is only implied** in all three sampled M1s.
- **The Capio topic quota is broken.** The "what does the nurse/team have besides weight" question appears in 9 of the 28 unit-head pairs I read: Sima, Olof, Ulrica, Åsa, Mahir, Emily, Anne-Louise, Anna-Karin, Sofi. The cap is about a fifth.
- **`_summary-capio-2.md` was never written** (prompt step 5).
- **M2 page links break the card rule.** The card wants the page URL "with a sentence around it".
  - The gate flags 60 M2s that use a label instead («Page:», «Overview:», «Technical notes:»). It also misses some, such as Tomasz's «For a technical call:».
  - The fix round reworded the M2s of Josep, Tomasz and Miika and left their labels in place.
- **Emilia's M2 pilot block** is about 290 characters against the card's "about 250". It also does not continue her M1 question about the recap.

### B. Factual accuracy - 3/5
**In the sample (small stretches):**
- **Emilia M1:**
  - «Members get a monthly progress recap with weight, meals and mood». Account facts say members track meals, weight and mood and get a monthly recap. They do not say what the recap contains.
  - «the scan adds body measurements between those readings» is wrong. Home-scale readings are frequent, so the scan adds measurements beside them, not between them.
- **Adrian M1:** «You have built ... the app side at TeleClinic». His profile shows Head of Doctor Experience, then CIO. His app work was at STYLIGHT.
- **Alberto's question** assumes Balance patients enter their own weight. Account facts do not say so.

**Outside the sample (must be fixed before sending):**
- **marianne-calling-a163ba50, M2:** «A dated scan record from the other provider's app would be theirs to share.» This says the provider where a Swedish patient started weight-loss medication produces FitXpress records. The card says nothing may imply that a competitor uses FitXpress, and Yazen is never hinted at. In Sweden this sentence is that hint.
- **anna-karin-dahl-890299160, M2:** «tell me who owns the weight program at Capio?» This breaks the Capio Never: "a Capio weight program".
- **magnus-klingspor-45407654, M1:** «Development at Capio Partner is your area, which is where new care steps get tested before they spread.» This description of the unit is invented. `_summary-capio-1` says "the message names only the title", which is not true.
- **Units described beyond the profile and Account facts:**
  - hogback-tina: «Capio health centers often meet people who began weight-loss medication somewhere else ... usually the weight they mention»
  - helena-rohman: «where patients now enter their own weight»
  - mahir-ismaiel: «the number the clinic has is the one the patient reports»
- **lisa-mardon, M1:** «A physiotherapist knows that body change shows in measurements before the scale moves.» This is a physiology claim with no source.
- **Retention framing in M1.** HYP-6 keeps continued participation out of M1 and keeps the retention angle out of every message.
  - gprietogarcia: «you know that people stay with something they can see»
  - lahode-brigitta: «You know a membership lives on what members see over months»
- **tomekgarbowski, M1: «18+ years».** The card says "Numbers only from this list". This is a career figure, not a product claim, so I did not apply the cap.

Sourcing: n/a (outbound).

### C. Brand & tone - 1/3
- **Presumed reaction in 42 openers across all 7 batches** («you know X», «you have seen X», «you will ask...»). This is prompt rule 8 and the hard-bans `presumed_reaction` category. The detector misses this form. Examples:
  - joseluisruizrevuelta: «you will ask about integration before features»
  - tomekgarbowski: «you know what a new vendor step costs an IT team to review»
  - ingrid-lindeborg: «you know what a nurse can fit into one follow-up»
- **Card wording used as copy.** Alberto's M1 pain («A scale shows how much was lost. It does not show how much of that was fat and how much was lean mass.») is the card's pain topic almost word for word (the gate flags it in 5 pairs). The card says pain topics are not copy.
- **Label fragments.** The 60+ «Page:» and «Overview:» labels before links read like form fields.
- **Weak openers:**
  - Miika: «Reacting to your path from software developer to technical product owner at Mehilainen.» is a sentence fragment.
  - Mahir's hook is that his headline "runs in three languages". It says nothing about him.
  - Alberto's «Your background ... fits a program that runs fully online» is a compliment with no content.
- In the sample, the tone is otherwise plain and uses short sentences that work for second-language readers.

### D. Format & structure - 2/3
- `_summary-capio-2.md` is missing.
- **The lane is not recorded anywhere.**
  - The file headers say «Angle: product» for Emilia (program lane) and «Angle: retention» for Alberto (clinical lane).
  - The summaries label lanes in three different ways ("Angles", "Lanes", and a mix of both in mixed-3).
  - This is the same pipeline gap as in the latam report.
- `_summary-mehilainen` gives the soft notes as text, with no number.
- The per-person structure, character counts and signature are correct.

### E. Output quality - 2/4
- **The sample is the best part of the campaign.**
  - Emilia: a real hook (PatientSky to Embla), Embla's own recap, and a question she owns.
  - Alberto: a solid clinical pair, but M2 repeats M1's "dated record per check-in".
  - Adrian: his question «How would a structured record like that reach TeleClinic's patient record today?» asks about a flow that does not exist yet.
- **Capio reads as a mail merge** (see the next section).
- **jörgen-malmenskog M2** opens «Where the answer is yes». His M1 question («in which clinics...») cannot be answered yes or no.
- **11 people get the card's question target as their question** (from the gate).

## Capio unit heads (coordinator question)

**Is the unit-head framing honest? Mostly yes.**
- No message says the person's unit runs a weight program.
- Every M2 has an easy out to a group owner.
- The region, division and specialist topics are used correctly: Lina, Kristina, Thomas, Ditte, Karin, Jörgen, Lynn.
- There is no 34,000 line and nothing on prescribing, public contracts or the regions' rules.
- Kry is not named to people who used to work there. Capio Go is named only where the profile says so.

**Breaches:**
- Anna-Karin: names a Capio weight program.
- Magnus: invents a description of his unit.
- Marianne: hints at Yazen.
- Tina, Helena, Mahir: describe their units beyond the facts.

**Watch:** two pairs nudge a unit head toward running a pilot, close to the "never suggest the person can ... roll out anything" rule.
- Maria: «If Farsta were the first center to try...» followed by M2 «A first test can be small».
- Ditte: her M2 pilot design.

**Does the skeleton repeat? Yes.** I read 30 pairs. Only the hook and the question change.
- **M1 runs in the same order:**
  1. A career recap, often followed by "you know...".
  2. The entered-weight pain.
  3. The same two-sentence FitXpress block: «FitXpress adds a guided two-photo scan in the provider's own app. It returns 80+ body measurements and fat and lean mass estimates beside weight, as one dated record...». The gate counts the "adds a guided two-photo" sentence in 24 of Capio's 50 pairs and the "returns 80+ body measurements and" sentence in 14.
  4. The question about the unit.
- **M2 also runs in one order:**
  1. A one-line value line.
  2. A stock number sentence (112,100 or 100+).
  3. «FitXpress is not a medical device.» with a page sentence.
  4. «[call ask], or point me to whoever owns [weight care | digital care | ...] at Capio? <link>».
- **The same opener form, question form and closer appear in the same order** for ulrica-berggren, emily-bjuvhag and olof-tegsjö: a career recap with "you know" or "you have watched", a "besides weight" question, and "point me to whoever owns/runs weight care at Capio". The card forbids exactly this.
- **capio-2 was written after reading capio-1 and kept the block.** Ylva, Martin, Anna-Karin, Sofi, Mahir, Jörgen, Ditte and Camilla all open the product sentence with «FitXpress adds a guided two-photo scan in (the|a) provider's own app».

## Compliance rewording check (6 people)

All six are in the technical-integration lane, so the DPA/SCC and identifier sentences are allowed.
- All six keep the GDPR sentence verbatim.
- None adds transfers, hosting or encryption, and none uses «customers are typically controllers».
- The identifier wording matches the live page («Scan records use randomly generated identifiers», `workspace/pages/for-glp-1-programs/published-live-2026-12-10.md` line 213).

| Person | Reworded sentence | Verdict |
|---|---|---|
| josep-m-gost-3355ab5 | «Contracts come with a DPA that incorporates Standard Contractual Clauses.» The photo sentence matches the card. | OK. "Contracts come with" makes the DPA sound automatic (compliance.md says "Where applicable"). |
| tomekgarbowski | «The DPA that 3DLOOK provides incorporates Standard Contractual Clauses.» The identifier sits inside a three-item list. | OK in substance. The card wants these as separate sentences. |
| joseluisruizrevuelta | «The DPA includes Standard Contractual Clauses.» | OK |
| eschmann | «A DPA with Standard Contractual Clauses comes with the contract.» | OK. Same drift as Josep. |
| miika-salo-2933095b | The DPA and the identifier are joined in one sentence. | OK in substance. The card wants separate sentences. |
| adrian-schneider-21643123 | «Every scan carries a random identifier.» | OK |

**Side effect:** the round left the label before the link in Josep's, Tomasz's and Miika's M2s.

## Top 3 issues (priority for improver)

1. **Two hard-stop breaches outside the sample:**
   - marianne-calling's M2 implies another provider runs FitXpress (a Yazen hint).
   - anna-karin-dahl's M2 names a Capio weight program.
   - Also fix magnus-klingspor's invented unit and the M1 retention lines (gprietogarcia, lahode-brigitta).
2. **The Capio skeleton repeats.** Every pair has the same FitXpress block and the same M2 order, and topic 1 is over quota. Regenerate the 50 Capio pairs.
3. **Two judgment rules are broken campaign-wide:**
   - 42 openers use presumed reaction.
   - M1 has no pain in 2 of 3 sampled pairs and in every tech-lane M1 I read.

## Fix list (person id, batch, what must change; no replacement wording)

1. **marianne-calling-a163ba50 (capio-1), M2:** drop the sentence about the other provider's record.
2. **anna-karin-dahl-890299160 (capio-2), M2:** easy out without "weight program".
3. **magnus-klingspor-45407654 (capio-1), M1:** remove the description of Capio Partner. Correct the matching line in `_summary-capio-1`.
4. **hogback-tina-31469368, helena-rohman-91208410, mahir-ismaiel-4b641213a:** remove the assertions about how their unit follows patients.
5. **lisa-mardon-03593449, M1:** drop the physiology claim.
6. **gprietogarcia, lahode-brigitta-b04315a4, M1:** remove the retention framing.
7. **jörgen-malmenskog-8a7857137, M2:** make the value line fit his M1 question.
8. **All 50 Capio pairs: regenerate.**
   - One mechanism sentence per person, in that person's own words.
   - Topic 1 for at most about 9 people.
   - Vary the order of M2.
   - Then write `_summary-capio-2.md`.
9. **Campaign-wide sweep:**
   - the 42 presumed-reaction openers
   - the 60+ labels before links
   - a pain sentence in every tech-lane M1
   - adrian: add an Account-facts line to M1, fix "today"
   - emilia: fix the recap contents and "between those readings"

**Pipeline, not the writer:**
- The gate should flag «you know / you have seen / you will ask» openers as `presumed_reaction`.
- The card contradicts itself. It says "Figures in a bullet are context ... copy uses none of them", yet SaludOnNet's Use line names "four video consultations over five months", and gprietogarcia copied it.
- Lanes are still not carried in the profiles.

## Coordinator review

(filled in by Claude in chat after the auto-QC)

## Coordinator review

```
agreement: ✅ agree
top_issue: Two hard-stop breaches at Capio (a hint that another provider runs FitXpress, a named Capio weight program) and one argument skeleton across 50 Capio pairs; import is blocked, Capio is regenerated and the other batches get a targeted fix round.
```
