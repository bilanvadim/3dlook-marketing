---
qc_date: 2026-12-15
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-14-eu-glp1-programs/messages/ (_batch-add-2026-12-15-aleris.md, _batch-add-2026-12-15-mixed-1.md, both _summary-add-*.md, 7 older _batch-*.md spot-checked, _check.json)
track: outbound
artifact_type: messages
product: fitxpress
round: 3
total_score: 14/20
status: marginal
scored: all 32 new pairs in full (Aleris 25, Healthwave 2, Min Doktor 5); r2 P1 items 1-11 person by person; P2 sampled (about 30 pairs in capio-1, capio-2, mehilainen, mixed-1 to mixed-4); M2 order grepped across all 9 batch files; _check.json read in full
coordinator_review: done
---

# QC Report - message-sequencer - eu-glp1-programs - round 3 - 2026-12-15

**Total: 14/20, marginal.** Round 1 scored 11 and round 2 scored 13.

**Recommendation:** do not regenerate. Fix the 10 people under "Must fix before import", re-run `check-messages`, then import.
- The r2 P1 list is done except ylva-hagsköld.
- The new problems sit mostly in the Aleris batch.

**Basis:**
- I scored against `card-messages.md` and the two `_profiles-add-*` files.
- I took the gate result as fact: 247 people, 494 messages, 0 hard findings, about 635 soft notes (about 245 of them at Aleris).

## r2 P1 items: status

| # | Item | Status |
|---|---|---|
| 1 | sima-niklund M1: Yazen hint | **Resolved.** The line is gone, and M2 now anchors the scan in "Capio's own flow". New gaps: the M1 has no pain and opens with a template line (nice to have) |
| 2 | ylva-hagsköld: M2 record source; «or rehab» in M1 | **Partly resolved.** «or rehab» is gone. The M2 line «Dated body measurements beside the reported weight would give the team more to look at at such a visit» still gives no source for the dated measurements, for a patient treated elsewhere. **Still P1** |
| 3 | Pilot measures and HYP-6 (hannastolt, ann-marie-nestor, simona-wojcik, milosz-sokol) | **Resolved.** All four name measures that include continued participation, against a comparable cohort. hannastolt has all four parts. Some still lack the period or the decision (P2) |
| 4 | Mehiläinen M2 order (18 people) | **Resolved.** No M2 in the 9 batch files opens with the device line, and no page link comes before the compliance line (grep). I read 8 Mehiläinen pairs |
| 5 | emma-bauer, monica-edström, anna-karin-dahl, annica-lindgren | **Resolved.** All are conditional now. annica's M2 places the record as each center's starting point, not as a center program |
| 6 | sirkku-martti, siirir, juhotoiviainen: pain about Eat Lighter | **Resolved.** The pain is about the method in all three |
| 7 | bartosz-hoński M1: identifier | **Resolved.** New nit: «Medicover links it to its own patient file» is in the present tense |
| 8 | joseluisruizrevuelta: DPA «on request» | **Resolved.** The compliance.md wording is verbatim |
| 9 | wojciech-mierzwicki: «customer's policy» | **Resolved** |
| 10 | sandre-elland: split the sentences, «customer's policy» | **Resolved** |
| 11 | pablo-ros / gordon-fallon: identical closing | **Resolved.** gordon says «client's policy» (nit) |

**P2 sample:**
- **Done:**
  - emilia-wu's pilot is 2 sentences and has the decision.
  - adrian-schneider has the SDK-and-API line.
  - The Kry and Capio skeleton pairs are broken up.
  - The «Whatever/However» value lines are gone (glecalvez, alvaroperlado, gprietogarcia, gerald-loos).
  - The pain is back in daniel-olsson-got, anna-rosenborg and johanwranne.
  - åke-kihlberg's presumed reaction is gone.
  - Speed is its own sentence for daniel, taavi and gerald.
  - The summaries are corrected.
- **Open:** see the fix list for pilot decisions, template openers and the «book one here:» link form.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 3 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 2 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence - 3/5

**The Aleris unit-head rule is applied only halfway.**
- **Weight-program line:** the card asks each unit head's M1 for "one line on what a guided phone scan adds to remote follow-up in a weight program like the group's". 13 of the 19 unit heads have no such line, so fat and lean mass go to orthopedic, surgical and general specialist clinics with no reason given:
  - andreasiwarsson, pernillanorlin, ulrica-strand, per-olov-persson, petra-helleday, lucas-johansson
  - kristina-r, marie-flemming, sarah-lindberg, sofia-sjökvist, susanne-franzon, anna-maria-hasselgren-häll, hedvig-engström-jakobsson
- **Topic quota:** the quota cannot be met, because there are 3 topics for 19 unit heads. The writer flagged this, which was right.
- **Rollout framing:** the workaround stretched the business-area topic ("try a step in one clinic first") to unit heads. That runs into the card's "Never suggest the person can buy, approve or roll out anything for the group".
  - annette-enström and eva-britt-murman cross that line.
  - sarah-lindberg, hedvig and lucas-johansson lean toward it.

**Other adherence gaps:**
- **MSG-4 missing:** Account facts say "(MSG-4: the in-clinic measurement stays)" for Aleris group roles. Four of the six lack the line: sofiapalmquist, erik-wiklund, jessica-ekberg-collin, jorunnottesen. l-richard-petersson has it.
- **Lane rule applied inconsistently:** the card says "business development titles take `partnership` whatever their tag".
  - jessica-ekberg-collin and jorunnottesen (heads of business development) stay in referral, with the device line.
  - mixed-3 moved Christian Palm and Paula Rosa to partnership on the same rule.
  - johanwranne (Capio) is also in referral.
- **Healthwave pharmacist:** ciara-rowan gets the pharmacy lane's default M2 (the two integration options) although the account rule overrides it (see B).
- **carola-wallebring (Min Doktor regional head):** framed as choosing the units for a rollout. Account facts give regional heads referral framing.
- **Speed not in its own sentence**, an r2 P2-25 item repeated in new pairs: mohan-pakkurti M2, jennyomatic M1, carola-wallebring M2.
- **M1 with no pain:** sofia-sjökvist (who also gets two questions in one) and hedvig (new); josefin-rödström, monica-edström and sima-niklund (older).
- **Pilot leftovers:**
  - No decision part: simona-wojcik, milosz-sokol, pierreoliviercalande, tristan-lhermitte.
  - No period: ann-marie-nestor.
  - erik-wiklund's and jonassellergren's pilot blocks run to about 300 characters against the card's 250.

### B. Factual accuracy - 3/5

**Clean:**
- Every number is from the card.
- No client is named.
- The 34,000 line does not appear at any Yazen-market account.
- Aleris copy has nothing on the sale, the buyer or Mehiläinen.
- Min Doktor copy has nothing on the deal or Kry.
- Healthwave's partner programs are not named, and Shane's pair never says Healthwave runs, reviews or prescribes anything.

**Cap reason 1: the pain is stated as a fact about the company** (the same class as r2 P1-6):
- **anna-mangare M1:** «On remote follow-up at Aleris, a weight entered by the patient is one number».
- **eva-britt-murman M1:** «For Aleris weight care, … a body composition baseline from a visit is hard to repeat remotely without another visit.»
- **carina-nordqvist-falk M1:** «Between visits, weight is the only number the team sees move».
  - Min Doktor runs lab tests (Account facts).
  - The next M1 question then asks what the team has.
- **alvaroperlado (mixed-4, missed in r2):** «nurses and nutritionists also follow patients by phone, where a weight the patient enters is a single data point».

**Cap reason 2: Healthwave's Never line is brushed (ciara-rowan).**
- **M1:** «A pharmacist who checks each monthly order often has an entered weight and little else to look at» puts a weight review into the dispensing check. Account facts say only that the pharmacist checks the order and explains pen use and storage.
- **M2:** offers "the capture SDK alone, with the pharmacy keeping the photos" to a pharmacy that runs no review. This contradicts M1's "inside the prescribing program's own app".
- **Page claim:** «Both options are described at [GLP-1 page]». The options come from `fx-online-pharmacy-bmi.md`, so it is unverified that this page describes them.

**Implied use:** martina-liebermann M2, «Some units find a dated body record useful and others do not need it.»

**Smaller:**
- marie-flemming: «head of a reception» is a wrong rendering of Mottagningschef, which means head of an outpatient clinic.
- bartosz-hoński: «Medicover links it…» and «Patients see…» are in the present tense.
- drozashemmi: «one structured record would put them in one place». The record holds scan output, not the review's other inputs.

**Compliance sentences in jennyomatic M2 (requested check):**

| Wording | Against | Verdict |
|---|---|---|
| «In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR.» | Card / compliance.md §2 | OK. Verbatim |
| «Where applicable, a DPA that incorporates Standard Contractual Clauses is provided by 3DLOOK.» | compliance.md §1: "Where applicable, 3DLOOK provides a DPA that incorporates Standard Contractual Clauses (SCCs) for international transfers…". The card allows "3DLOOK provides a DPA with SCCs" as its own sentence | **OK.** It keeps the hedge that the card's own line drops, and it drops "for international transfers" as the card does. The only nit is the passive voice |
| «The identifier on each scan record is randomly generated.» | Card: "each scan uses a randomly generated identifier"; compliance: scan records tied to random IDs | **OK.** It names the record, not the person, and makes no anonymity claim |

All three are separate sentences in M2 of a tech-lane pair. There is no hosting, transfer or "on request" wording.

Sourcing: n/a (outbound).

### C. Brand & tone - 2/3
- Bans, dashes and spelling are clean (gate).
- **Aleris bio-paraphrase openers, 7 of 25:**
  - «You write about/that»: sofiapalmquist, pernillanorlin, hedvig
  - «You describe»: andreasiwarsson, l-richard-petersson
  - «Your bio mentions»: jorunnottesen
  - «Your profile describes»: annette-enström
- **«I would welcome a pointer» in 11 of 25 Aleris M2s.** sofiapalmquist (the CEO) and ulrica-strand (a unit head) end on the same clause, «…a pointer to the right person». The card wants each easy out worded fresh.
- **Page sentences padded after the URL:** «in plain terms» (per-olov), «in one page» (petra), «on one page» (marie-flemming), «in a few lines» (jorunn), «for you to skim» (susanne), «in short form» (anna-mangare), «in a few short sections» (hedvig), «before deciding anything» (andreasiwarsson, nurcan-kavak; to unit heads).
- **Template and meta openers remain:**
  - Aleris: ulrica «Quick note on follow-up at Aleris Sverige.»
  - mehilainen: juhopiirainen «Came across your work:», taavikaartinen «Overlap worth noting:», hannastolt «Spotted something in your background:», gerald «Short note for…», sirkku «Quick thought, …»
  - capio-1: sima «Quick thought for a verksamhetschef at Capio.», cecilia «A short question for the head of…», johanwranne «…is the seat this note goes to.», monica «…are the background to this note…»
- **Idioms for second-language readers:**
  - pahl-marie: «call for more than a weight». It also trips the gate's M1 call-ask check.
  - susanne: «Scale matters for a business area», in a message about weight.
  - shane: «puts a program's app on familiar ground»
  - ylva: «a path through the whole unit»
  - bartosz: «a thin record»
  - cecilia: «is thin»
- **mixed-4 link form:** «you can book one here:» in glecalvez, alvaroperlado, pierreoliviercalande and tristan-lhermitte, and «You can book here:» in gprietogarcia.

### D. Format & structure - 3/3
- Per-person files, character counts and signatures are correct (gate).
- The new summaries record a lane for each person, for the first time in this campaign. The mixed-1 soft count and the mixed-4 claims are corrected (r2 P2-26).
- **Noted, not scored down:**
  - The Aleris summary says "question wording and skeleton differ per person", which the kristina-r and anna-maria-hasselgren-häll pair contradicts. It also waves through 245 soft notes under the repeats rule.
  - capio-1 still writes "program/product… retention 0".

### E. Output quality - 3/4
- **The older batches improved.** The r2 tics are mostly gone: the Mehiläinen order, the link right after the easy out, the «Whatever/However» value lines, and the Kry and Capio skeletons.
- **The Aleris batch reads as a mail merge.**
  - **One mechanism block:** 24 of 25 M1s carry the same sentences, «FitXpress is/adds a guided two-photo scan in a/the provider's own app. It returns 80+ body measurements and fat and lean mass estimates beside weight, as one dated record…». The gate shows the product sentence shared ×18 and ×17. "A provider's own app" is the generic form in a message to Aleris.
  - **A twin pair:** kristina-r and anna-maria-hasselgren-häll share the pain pair and the mechanism, and their questions differ by one word: «What does your/the clinic have between visits to see change in a patient's body?». This fails the 60% uniqueness override and the profile instruction "a different central argument".
  - **Thin value lines** in unit-head M2s: «One added data point per check-in is the idea», «A dated record fits into a clinic's follow-up without new hardware», «A record that looks the same at every check-in keeps the team's work simple».
- **Models worth keeping:**
  - shaneosulllivanirl: partnership framing at a dispensing pharmacy, the Healthwave line exact, a pilot for one program's cohort
  - jonassellergren: the scan placed "between the first doctor chat and the return visits", and a four-part pilot
  - jennyomatic: a clean technical lane
  - per-olov-persson: the right topic for a business-area head
  - l-richard-petersson: the clinical lane with the MSG-4 line

## Coordinator questions

**(a) Aleris unit heads (all 19 read).**
- **Clean:**
  - Every one has an easy out.
  - None is offered a pilot.
  - No unit is said to run the weight program.
  - Nothing on the sale, the buyer or the owner.
  - No psychiatry, senior care, labs or prices.
  - The Malmö clinic's service is not used.
  - Units are described only from the profile line, except marie-flemming's mistranslation.
- **Problems:**
  - The weight-program line is missing in 13 M1s.
  - Rollout framing in 2 must-fix pairs and 3 milder ones.
  - The mechanism block and the twin pair.
  - The topic quota cannot be met as written (pipeline item below).

**(b) Healthwave.**
- shaneosulllivanirl is clean.
- ciara-rowan implies a weight and photo review at dispensing and offers pharmacy-held photos (must fix).
- Partner programs are unnamed in both pairs.

**(c) Min Doktor.**
- No deal or Kry anywhere.
- jennyomatic's two compliance sentences are OK (table in B).
- carina has a company-bound pain; carola has rollout framing.

**(d) `_check.json`.**
- Hard findings: none.
- **Soft notes worth acting on:**
  - Aleris shares its product sentence ×18 and ×17.
  - The card question target is used as the question in erik-wiklund, l-richard-petersson and 8 others.
  - The same M1 question goes to two companies: jesusrebollo (Balance) and marco-brustia (Holifya).
- **False positives:** the "call ask in M1" notes for pahl-marie («call for») and marie-flemming («follow-up call»).

## Top 3 issues (priority for improver)

1. **Pain stated as company fact, and the Healthwave review implication:** anna-mangare, eva-britt-murman, carina-nordqvist-falk, alvaroperlado, ciara-rowan.
2. **Aleris unit-head framing:**
   - rollout questions to unit heads (annette, eva-britt)
   - no weight-program line in 13 M1s
   - no MSG-4 line for 4 group roles
3. **Aleris mail merge:**
   - one mechanism block in 24 of 25 M1s
   - the kristina-r / anna-maria-hasselgren-häll twins
   - «I would welcome a pointer» ×11

## Fix list (no replacement wording)

### Must fix before import (10 people)
1. **annette-enström (add-aleris):** the M1 question and the M2 value line make her the person who tests the step for Aleris weight care. Ask about her own unit, with no test or rollout.
2. **eva-britt-murman-2b7219121 (add-aleris):**
   - M1: the pain is tied to Aleris weight care, and «tried in your unit before wider use» is rollout framing.
   - M2: «goes more smoothly» is an unsupported effect claim.
3. **anna-mangare-494a07222 (add-aleris), M1:** the first line says Aleris's remote follow-up rests on a weight the patient enters. Put the pain back on the method.
4. **martina-liebermann-153542171 (add-aleris), M2:** «Some units find…» implies observed use. Remove it.
5. **kristina-r-b62738112 or anna-maria-hasselgren-häll-a65532254 (add-aleris), M1:** rewrite one of the two (pain, mechanism and question) so they no longer read as one template.
6. **carina-nordqvist-falk-94650853 (add-mixed-1), M1:** the pain states what Min Doktor's team sees. Move it to the method.
7. **ciara-rowan-947942218 (add-mixed-1):**
   - M1: no weight or photo review at the order check.
   - M2: replace the option where the pharmacy keeps the photos, since Healthwave runs no review, and the claim «Both options are described at…».
8. **carola-wallebring-a04931236 (add-mixed-1):**
   - The question and M2 frame her as choosing units for a rollout. Use referral framing toward the owner of digital care, as Account facts say.
   - Speed in its own sentence.
9. **ylva-hagsköld-5122b022a (capio-2), M2 (r2 P1-2 residue):** anchor the dated measurements in Capio's own flow, as sima's M2 now does, or drop the line.
10. **alvaroperlado (mixed-4), M1:** the relative clause says CUN's phone follow-up rests on a weight the patient enters. Put the pain on the method.

### Nice to have (same pass if time allows)

**add-aleris**

11. **MSG-4 line once:** sofiapalmquist, erik-wiklund-3b8b3844, jessica-ekberg-collin-30163730, jorunnottesen.
12. **Weight-program line in M1** (card unit-head rule):
    - andreasiwarsson, pernillanorlin, ulrica-strand-413504119, per-olov-persson-4a4739121, petra-helleday
    - lucas-johansson-b1b487106, kristina-r, marie-flemming-8b0525114, sarah-lindberg-6139b219a
    - sofia-sjökvist-49250b13a, susanne-franzon-091579150, anna-maria-hasselgren-häll, hedvig-engström-jakobsson-8419b530b
13. **Mechanism block:** vary it across the 24, and name Aleris's own app at least for the group roles.
14. **Easy-out wording:** vary «I would welcome a pointer» (11 M2s).
15. **Rollout lean in unit-head copy:**
    - sarah-lindberg: «before your clinic tries it»
    - hedvig: «first weeks of a new remote follow-up step»
    - lucas-johansson, M2: «Two sites make a clean comparison»
16. **M1 pain:** missing in sofia-sjökvist (who also gets two questions in one) and hedvig.
17. **Lane decision:** jessica-ekberg-collin, jorunnottesen (and johanwranne in capio-1). Move them to partnership as the card says, or record why they stay in referral.
18. **mohan-pakkurti:** speed in its own sentence.
19. **marie-flemming:** «head of a reception» should say head of an outpatient clinic.
20. **Wording:**
    - pahl-marie: «call for more than a weight»
    - susanne: «Scale matters»
    - andreasiwarsson: «before deciding anything», and M2 drops M1's conditional («For rehab follow-up…»)
    - Page-sentence tails: per-olov, petra, marie-flemming, jorunn, susanne, anna-mangare, hedvig
    - ulrica: template opener
    - erik-wiklund, l-richard-petersson: the card question target used verbatim

**add-mixed-1**

21. **jennyomatic:**
    - Speed in its own sentence.
    - DPA sentence in the active voice (optional).
    - «Photos with no standard pose cannot be compared» is categorical.
22. **nurcan-kavak-02929057:**
    - Move the easy out before the compliance line (unit-head order).
    - Drop «before deciding anything».
    - The M1 pain sits right after the Min Doktor program line; keep it about the method.
23. **shaneosulllivanirl:**
    - «puts a program's app on familiar ground»
    - The pilot decision lacks "reviewed together".
24. **jonassellergren:**
    - The pilot block is about 300 characters (target about 250).
    - «in a few screens» is a claim about the page.

**Older batches**

25. **Pilot decision or period:**
    - simona-wojcik, milosz-sokol (mixed-2)
    - pierreoliviercalande, tristan-lhermitte (mixed-4)
    - ann-marie-nestor-631b4a12 (period only)
26. **M1 pain missing:** josefin-rödström-861100101, monica-edström-a5939791, sima-niklund-1743b367 (capio-1).
27. **Template and meta openers:**
    - capio-1: sima-niklund, cecilia-nilsson-06458b108, johanwranne, monica-edström
    - mehilainen: juhopiirainen, taavikaartinen, hannastolt, gerald-loos, sirkku-martti-98323419
28. **«book one here:» link form:** glecalvez, alvaroperlado, pierreoliviercalande, tristan-lhermitte, gprietogarcia.
29. **bartosz-hoński-3902281:** put «Medicover links it…» and «Patients see…» in the conditional.
30. **drozashemmi:** «one structured record would put them in one place».
31. **gordon-fallon-01baa437:** «client's policy» should be «customer's policy».
32. **Same M1 question at two companies:** jesusrebollo (Balance) and marco-brustia (Holifya). Reword one.

### Pipeline, not the writer
- **Aleris topic bank:** 3 usable topics for 19 unit heads, so the "about a fifth" quota cannot be met. Add topics or relax the quota for Aleris.
- **BD titles and the partnership lane:** the rule does not fit the business-development heads of care providers.
  - The writer applied it in mixed-3 and mehilainen, but not at Aleris or Capio.
  - Pick one rule.
- **Healthwave pharmacist:** the pharmacy lane's default M2 value assumes a pharmacy that runs reviews. Give Healthwave its own M2 value, or move the support pharmacist to referral.
- **Possible validation check:**
  - anna-mangare's earlier roles are all in eye clinics, which the card excludes at large groups.
  - hedvig's earlier role was a pathology lead, and the card excludes labs.
  - Neither profile names the current unit.
- **Gate gaps:**
  - No check for:
    - the opener-question-closer skeleton
    - the 60% uniqueness override
    - the topic quota
    - a pain tied to the company
  - The M1 call-ask check fires on «call for» and «follow-up call».

## Coordinator review

```
agreement: ✅ agree
top_issue: Ten people still state the pain as a company fact or frame a unit head as rolling the step out (Aleris, Healthwave pharmacist); the ten must-fix items go back to the writers before import.
```
