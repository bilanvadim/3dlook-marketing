---
qc_date: 2026-12-15
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-14-eu-glp1-programs/messages/ (emilia-wu-872911b7.md, albertoaliagaverdugo.md, adrian-schneider-21643123.md, _check.json, _summary-*.md x7)
track: outbound
artifact_type: messages
product: fitxpress
round: 2
total_score: 13/20
status: marginal
scored: 3 sampled pairs in full; all 50 Capio pairs; all 25 Mehilainen pairs; all 32 mixed-1 pairs (13 Kry); 12 mixed-2 and 14 mixed-4 pairs; greps over all 7 batch files
coordinator_review: done
---

# QC Report - message-sequencer - eu-glp1-programs - round 2 - 2026-12-15

**Total: 13/20, marginal** (round 1: 11/20, failed).

**Recommendation:** do not regenerate. Run one targeted fix round on the people in the fix list, then re-run `check-messages`. Keep the import blocked until fix-list items P1-1 to P1-4 are done.

**Basis:** I scored against `card-messages.md` and the profile files only, and took the gate result as fact (0 hard, 354 soft). D is not capped for `product:` in the split files, the same as round 1.

## Round-1 fix list: status

| R1 item | Status |
|---|---|
| marianne-calling M2: line about the other provider's record | Fixed (Capio regenerated) |
| anna-karin-dahl M2: «weight program at Capio» | Fixed. «weight program» appears nowhere in either Capio batch |
| magnus-klingspor: invented unit description | Fixed, and the summary is corrected |
| tina, helena, mahir: unit assertions | Fixed (Helena's line is now generic) |
| lisa-mardon: physiology claim | Fixed |
| gprietogarcia, lahode-brigitta: retention framing | Fixed |
| jörgen-malmenskog: M2 does not fit the M1 question | Fixed |
| Capio regeneration: topic quota, skeleton, `_summary-capio-2` | Done. Topics sit at 8/8/7 of about 45 unit heads. One skeleton trio is left (below) |
| 42 presumed-reaction openers | 1 left (åke-kihlberg) |
| 60+ labels before links | «Page:», «Overview:» and «Technical notes:» are gone. A new form replaced them: a colon, then the calendar link, often right after the easy out (C) |
| Pain sentence in every tech-lane M1 | Done everywhere I read except daniel-olsson-got (Capio) |
| Adrian, Emilia sample fixes | Done |

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 3 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 2 | 3 |
| D | Format & structure | 2 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence - 3/5
- **Pilot design is incomplete in most program-lane M2s.**
  - The card wants four parts: who, against what (comparable cohort and an agreed period), 2-3 named measures, and the decision (measures reviewed together, next scope set from them). Only 7 of the 31 program pilots I read have all four: ali-rezai, anna-rosenborg, rezarezaee, juhopiirainen, mikko-rajala, kertu-kuusik, glecalvez. About 20 drop the decision. siirir, heljä, emmi-silver and hannastolt also drop the period.
  - **HYP-6 is missing in 4 pilots.** The card says "in `program`, continued participation is always one of them (the HYP-6 test)".
    - hannastolt counts only data completeness and review time.
    - ann-marie-nestor and simona-wojcik name no measure («measures agreed before the start»).
    - milosz-sokol counts only scan completion and progress-view use. Confirm his lane.
  - **Emilia (sample):**
    - Her pilot block is 3 sentences and about 287 characters. The card allows 2 sentences and about 250.
    - It has no decision part. The fix round dropped the part that round 1 had counted.
- **Mehilainen M2 order breaks the card in 18 of 25 pairs.** The card order is value line, compliance line, page, call.
  - 8 open with «FitXpress is not a medical device.»: juhopiirainen, mikko-rajala, iiro-heikkila, krista-tapaninaho, tero-yli-kyyny, jussi-mustonen, mikkesalminen, heljä-pyyhtiä.
  - 10 put the page before the compliance line: sirkku-martti, taavikaartinen, susanna-boman, fredrik-forsström, petri-leiponen, antero-vanhala, hannastolt, susannaheino, siirir, emmi-silver.
  - The summary presents "four M2 orders" as a fix.
- **The skeleton quota is broken at Kry and partly at Capio.**
  - **Kry:**
    - All 9 unit heads close M2 with «If …, point me to them. A call can be booked at».
    - jenny-lundqvist and matilda-ardelius-holmberg share a career-line opener, a «How [is/does] … between visits» question and that closer.
    - peter-tenghamn and malin-bergmark share the question form «When a patient … comes/visits [unit] for other care, what does your team see/know».
  - **Capio:** anna-melin, josefin-rödström and cecilia-nilsson share a career opener, a nurse-besides-weight question and a remote-follow-up pointer, in that order.
- **No pain in M1 for some group roles:** daniel-olsson-got (tech lane), anna-rosenborg (program) and johanwranne. Each goes from hook to mechanism to question.
- **Lane rule:** bartosz-hoński puts «with a random identifier» in **M1**. It is a tech-lane M2 addition, and his M2 carries the device line, so he is not in that lane.
- **adrian-schneider (sample):** M2 lacks the tech-lane value line, "SDK with API as the recommended setup".
- **Speed sentence is not on its own** (card: "as its own sentence where speed is the point"): daniel-olsson-got, helena-rohman, taavikaartinen, gerald-loos, shane-tallant, wojciech-mierzwicki, thibault-henry.
- **Two summaries overclaim.**
  - mixed-4 says no «Calendar:» labels remain and that every value line answers its M1 question. See C and E.
  - mehilainen presents the M2 reordering as compliance with the card.

### B. Factual accuracy - 3/5
- **Clean:**
  - Every number is from the card.
  - No client is named.
  - 34,000 appears only at accounts marked "allowed".
  - The two R1 hard-stop breaches are gone.
- **The sample is clean.**
  - Emilia's recap matches Account facts, and «next to those weight readings» fixes MSG-4.
  - Adrian's hook now stands on TeleClinic's own line.
  - Alberto's question no longer assumes self-entered weight.
- **Cap reason: a Yazen hint remains in a Yazen market.** Card: "nothing implies that any company on this list, or any competitor of theirs, uses FitXpress."
  - sima-niklund M1: «It matters most when a patient's progress sits with another provider and the scale is the only number that travels.» This ties the value of FitXpress to data that comes from the other provider.
  - ylva-hagsköld M2: «At such a visit, two dated scan records would show the team the change between them». This is about a patient on medication elsewhere who visits for other care, so two scans could only come from the other provider's follow-up.
  - olof, ingrid and camilla-widerberg keep the record «beside whatever the other provider shares». That is acceptable.
- **Units or companies described beyond the profile and Account facts:**
  - emma-bauer: «Between counseling sessions», «counseling staff at Landskrona».
  - monica-edström: «between lifestyle sessions» at Södermalm. Account facts say only "many" centers. gunilla and sofi correctly use the conditional.
  - ylva: «other care or rehab» at Strömstad.
  - anna-karin-dahl: «a unit's own app».
  - annica-lindgren (Kry): «FitXpress gives every center the same record». This puts the centers inside the program.
- **The pain is stated as a fact about Eat Lighter.** The card keeps the pain on the method, never on the company's program, and Account facts do not say what the coach sees.
  - sirkku-martti: «the gap would show at each follow-up there»
  - siirir: «A nurse following a person between appointments sees the weight entered and little else»
  - juhotoiviainen: «A program that gives them only weight at a check-in has little to add»
- **Effect and scope claims:**
  - drozashemmi M1: «A monthly review goes faster when its inputs arrive as one structured record». Review time is a pilot measure, not a claim.
  - martin-jensen, lena-fahlsten, sofi-andré and magnus-klingspor say the reader's answer «sets» or «shapes» what the record holds. The record's content is fixed.
- Sourcing: n/a (outbound).

### C. Brand & tone - 2/3
- **Presumed reaction is down from 42 to 1:** åke-kihlberg, «…will read this with a clinical eye.»
  - Milder role attributions remain: johanwranne «a role that looks for evidence», taavikaartinen «where the definition of a measure matters», anna-rosenborg «give you a vendor view and a clinic view».
- **The calendar link comes right after the easy out in 19 M2s.** For example, «…or you can point me to whoever runs the center: https://meetings…» reads as if the link is the person to contact.
  - mixed-4: alvaroperlado, gretel-aess, cristian-c, dorin-preda, monica-del-mar, óscar-alonso-garcía, dr-med-oliver-scheffel.
  - mehilainen: sirkku-martti, taavikaartinen, susanna-boman, fredrik-forsström, iiro-heikkila, gerald-loos, krista-tapaninaho, petri-leiponen, tero-yli-kyyny, anssihartiala, antero-vanhala, jussi-mustonen.
  - Label-like fragments remain in mixed-4: pierreoliviercalande «A calendar link for a call:», tristan-lhermitte «If you prefer a call:».
- **Template-hook fragments (MSG-7):** tero «…, one idea.», anssihartiala «Regarding your path…», susannaheino «For a Product Team Manager…, one idea.», cecilia-nilsson «A nurse by background, now heading…», fredrik «Reading about your path…, one thought came up.»
- **Writer-note wording used as copy:** lynn-hansen «the usual pain is». The label «Pilot design:» in juhopiirainen, mikko-rajala and mikkesalminen.
- **Idioms for second-language readers:** gunilla «put remote care on your map», jörgen «tells only part of the story», matilda «a thin thread», emmi «a hard sell», malin-bergmark «weight journey», petri «your stint as acting CMO».
- anne-louise: «That is a fair lens for Capio Go» grades her bio.
- Bans, dashes and spelling are clean (gate).

### D. Format & structure - 2/3
- All 7 summaries exist. Per-person files, character counts and signatures are correct.
- **Lanes are still not recorded per person.** This is the third report in a row.
  - The headers say «Angle: product» for Emilia (program lane) and «Angle: retention» for Alberto (clinical lane).
  - capio-1 still writes "program/product" and "retention 0".
- mixed-1's summary gives no soft-note count.

### E. Output quality - 3/4
- **The sample is ready after light edits:** Emilia (pilot), Adrian (SDK line). Alberto can go as is.
- **The Capio regeneration worked.**
  - Questions come from each person's unit or title.
  - The topic quota holds.
  - There is no rollout nudge.
- **Capio residue:**
  - «the provider's (own) app» appears 40 times across the 50 Capio pairs, which keeps the product line generic.
  - The trio in A.
- **New tics replaced the old ones.**
  - **mixed-4:** 14 of 39 M2 value lines brush the M1 question aside instead of continuing it: «Whatever partners ask…», «However it works today…», «Whatever the team has now…». The same move appears in ulrica-berggren, gerald-loos and cormacdonnelly1.
  - **mixed-1:** about 17 of 32 M2s share one frame:
    1. a one-line value line with a scale sentence
    2. the compliance line
    3. a one-line page sentence
    4. «If … sits with someone else, point me to them. A call can be booked at»
  - **mixed-2:** pablo-ros (DocMorris) and gordon-fallon (Irish Life Health) end M2 with the same three sentences: «Documents go through legal@3dlook.me. Our page at … has the overview. For a call with your team, you can pick a time at …». The card makes identical M2 sentences at two companies a hard gate check, but the gate passed them. «Our page at … has the overview.» also repeats across DocMorris, Irish Life Health, LUX MED and Medicover.
- **Models worth keeping:** peter-tenghamn (the after-program question from Account facts), emily-bjuvhag (the one measurement she would pick), javiergarciapalacios («A remote review has no tape measure in the room»), glecalvez (Annette's stalled scale), albertoaliagaverdugo.

## Coordinator questions

**(a) Capio (all 50 read).**
- **Unit-head framing is honest.**
  - No unit is said to run a program.
  - Every unit head gets an easy out.
  - No pilot offer goes to a unit head.
  - Pilots appear only for group roles (Ali, Anna Rosenborg).
- **Round-1 hard stops:**
  - A named or implied Capio weight program: none.
  - A hint at another provider: two soft residues (sima M1, ylva M2, see B).
- **Invented unit descriptions:** emma-bauer, monica-edström, ylva, anna-karin-dahl.
- **Skeleton:** no longer one argument. The M1 order varies (pain first, mechanism first, hook first) and the mechanism is reworded per person. The residue is the anna-melin/josefin/cecilia trio and «the provider's app» in 40 places.

**(b) Mehilainen and the Kry unit heads.**
- **Mehilainen:** the 6 unit heads are clean (no pilot, an easy out each), and Gerald gets no Finnish facts. The problems are the M2 order, the three Eat Lighter pain claims and the link-after-pointer form.
- **Kry:** no center is said to run the program, and peter-tenghamn uses the Account-facts "after the app program" angle well. annica-lindgren is the exception (centers inside the program). Problems: the shared M2 frame and the skeleton pairs above.

**(c) Compliance sentences against the card and compliance.md.**

| Wording | Where | Verdict |
|---|---|---|
| «3DLOOK provides a DPA with Standard Contractual Clauses.» | josep-m-gost (mixed-4) | OK. Card verbatim, but the card drops the FAQ's "Where applicable" |
| Same sentence, joined with the photo sentence and «under Confido's policy» | sandre-elland (mixed-4) | Fix. The card wants separate sentences and "under the customer's policy" |
| «Where applicable, 3DLOOK can provide a DPA with Standard Contractual Clauses.» | miika-salo | OK. Closest to the FAQ |
| «3DLOOK can provide a DPA with Standard Contractual Clauses where applicable.» | eschmann | OK |
| «…can be provided / is available / offers … where applicable» | gordon-fallon, shane-tallant, michal-jaslan, tomekgarbowski, pablo-ros | OK |
| «A DPA … is available from 3DLOOK on request.» | joseluisruizrevuelta (mixed-1) | Fix. Neither source says "on request". It drops the hedge and promises availability |
| «Each scan uses a randomly generated identifier.» | thibault-henry | OK. Card verbatim |
| «A random identifier is assigned to each scan.» / «Every scan is given its own random identifier.» / «A random ID identifies each scan.» | miika-salo / pablo-ros / adrian-schneider | OK in substance. They name the scan, not the person |
| «Photos are deleted after processing or kept up to 30 days, with blurring…» | wojciech-mierzwicki | Fix. The sentence drops "under the customer's policy" |
| «…as one timestamped record through the API with a random identifier» in **M1** | bartosz-hoński | Fix. This is compliance content in M1, outside the tech lane |

- Every DPA or identifier sentence sits in a pair that carries the GDPR line.
- None uses «customers are typically controllers», hosting or transfers.

**(d) Greps over the 7 batch files.**
- Presumed reaction: 1 hit (åke-kihlberg). «If you know who owns the weight program at Kry» (martina-bäck) is conditional, so it is fine.
- Labels before links: 0 R1-style labels. The colon-then-link form appears in 39 mixed-4 M2s: 7 come right after an easy out and 2 are label fragments. Mehilainen has 12 pointer-then-link cases (C).

## Top 3 issues (priority for improver)

1. **Yazen-hint residue and invented descriptions:** sima-niklund and ylva-hagsköld; emma-bauer, monica-edström, annica-lindgren; the three Eat Lighter pain claims.
2. **The card's M2 structure is not followed:**
   - the pilot design's four parts, and the HYP-6 measure in program-lane pilots
   - the Mehilainen M2 order (18 of 25)
3. **New templates in place of the old ones:**
   - the calendar link right after the easy out (19)
   - «Whatever/However» value lines (17)
   - the mixed-1 M2 frame and the Kry skeleton pairs
   - an identical M2 closing paragraph at two companies

## Fix list (person id, batch, what must change; no replacement wording)

**P1: before import**
1. **sima-niklund-1743b367 (capio-1), M1:** drop the line tying FitXpress to progress held by another provider.
2. **ylva-hagsköld-5122b022a (capio-2):**
   - M2: the two scan records must come from Capio's own flow, or the line must go.
   - M1: drop «or rehab».
3. **hannastolt (mehilainen), ann-marie-nestor-631b4a12 (mixed-2), simona-wojcik (mixed-2), milosz-sokol (mixed-2, confirm program lane), M2:** name 2-3 measures, with continued participation among them, against the comparable cohort. hannastolt also needs the agreed period.
4. **Mehilainen M2 order (value, compliance, page, call):**
   - juhopiirainen, mikko-rajala, iiro-heikkila, krista-tapaninaho-25ab70243, tero-yli-kyyny-48a88432, jussi-mustonen-3441b5201, mikkesalminen, helj%c3%a4-pyyhti%c3%a4-1225b3141
   - sirkku-martti-98323419, taavikaartinen, susanna-boman-b277717a, fredrik-forsstr%c3%b6m-875535197, petri-leiponen-a62385130, antero-vanhala, hannastolt, susannaheino, siirir, emmi-silver
5. **Units and companies described beyond the facts:**
   - emma-bauer-938652170 (capio-2): counseling staff and sessions.
   - monica-edström-a5939791 (capio-1): lifestyle sessions.
   - anna-karin-dahl-890299160 (capio-2): «a unit's own app».
   - annica-lindgren-033157a6 (mixed-1): centers inside the program.
6. **sirkku-martti-98323419, siirir, juhotoiviainen (mehilainen), M1:** move the pain off Eat Lighter and Mehilainen's follow-up and back onto the method.
7. **bartosz-hoński-3902281 (mixed-2), M1:** remove the random identifier.
8. **joseluisruizrevuelta (mixed-1), M2:** DPA wording from the card or compliance.md, without «on request».
9. **wojciech-mierzwicki (mixed-2), M2:** restore «under the customer's policy».
10. **sandre-elland-77b468a0 (mixed-4), M2:** split the DPA and photo sentences, and use «the customer's policy».
11. **pablo-ros (mixed-2) or gordon-fallon-01baa437 (mixed-2), M2:** reword one of them. The closing paragraph is identical across two companies.

**P2: same fix round**

12. **Calendar link right after the easy out:** put the call offer, not the pointer, right before the link.
    - mixed-4: alvaroperlado, gretel-aess-85589278, cristian-c-b9417066, dorin-preda-42a09a13, monica-del-mar-figuerola-martín-5a78a624, óscar-alonso-garcía-78145526, dr-med-oliver-scheffel-846170123
    - mehilainen: sirkku-martti, taavikaartinen, susanna-boman, fredrik-forsström, iiro-heikkila, gerald-loos, krista-tapaninaho, petri-leiponen, tero-yli-kyyny, anssihartiala, antero-vanhala, jussi-mustonen
    - Label fragments: pierreoliviercalande, tristan-lhermitte (mixed-4).
13. **Pilot decision part missing (and period where noted):**
    - mixed-3: emilia-wu-872911b7 (also cut to 2 sentences, about 250 characters)
    - mixed-1: jesusrebollo, fervazquez, drozashemmi, carmen-meixide, marta-diez-san, jorgehernandez, manuel-vázquez-178a881b1
    - mehilainen: susannaheino, mikkesalminen, ville-lagerblom-722752a8; siirir, heljä-pyyhtiä, emmi-silver (also the period)
    - mixed-2: marcin-kulpa-a8b598b
    - mixed-4: carlosfalcato, gprietogarcia, lahode-brigitta-b04315a4
14. **«Whatever/However» value lines:** continue the M1 question instead.
    - mixed-4: glecalvez, alvaroperlado, elena-faedda-sanz-858674226, gretel-aess, mattiashogfeldt, jan-kundziołka, marco-brustia, antonio-mas-endocrino, arnaurequena, cristian-c, monica-del-mar, óscar-alonso-garcía, gprietogarcia, dr-med-oliver-scheffel
    - capio-1: ulrica-berggren-4726724a
    - mehilainen: gerald-loos
    - mixed-2: cormacdonnelly1
15. **Skeleton pairs:** change opener form, question form or closer for one of each pair or trio.
    - mixed-1: jenny-lundqvist-60b86014a / matilda-ardelius-holmberg-3a314130a; peter-tenghamn-853a03a0 / malin-bergmark-84b560181
    - capio-1: anna-melin-72439412b / josefin-rödström-861100101 / cecilia-nilsson-06458b108
    - Then vary the Kry M2 closer beyond «point me to them. A call can be booked at».
16. **M1 pain sentence:**
    - capio-1: daniel-olsson-got (also one question, not two card targets glued together), anna-rosenborg-969740134 (also the card-target question), johanwranne
17. **Presumed reaction and role attribution:**
    - capio-1: åke-kihlberg-88642297, johanwranne, anna-rosenborg
    - mehilainen: taavikaartinen
18. **«Your answer sets/shapes the record»:**
    - capio-2: martin-jensen-5259a2146, sofi-andré
    - capio-1: lena-fahlsten-5b2b79b5, magnus-klingspor-45407654
19. **drozashemmi (mixed-1):** M1 «goes faster» claim, and M2 «how much … one record replaces».
20. **Fragment and template openers:**
    - mehilainen: tero-yli-kyyny, anssihartiala, susannaheino, fredrik-forsström
    - capio-1: cecilia-nilsson
21. **Card wording as copy:**
    - capio-1: lynn-hansen-8aa09013 («the usual pain is»)
    - mehilainen: juhopiirainen, mikko-rajala, mikkesalminen («Pilot design:»)
22. **Idioms:**
    - capio-1: gunilla-von-bergen-lodnert-19426b46
    - capio-2: jörgen-malmenskog-8a7857137
    - mixed-1: matilda-ardelius-holmberg, malin-bergmark
    - mehilainen: emmi-silver, petri-leiponen
23. **anne-louise-m-55a05216a (capio-2):**
    - the evaluative opener
    - her easy out points to "digital care", and she heads Capio Go, Capio's digital care
24. **adrian-schneider-21643123 (mixed-3), M2:** add the SDK-with-API recommended setup.
25. **Speed as its own sentence, or cut where speed is not the point:**
    - capio-1: daniel-olsson-got, helena-rohman-91208410
    - mehilainen: taavikaartinen, gerald-loos
    - mixed-2: shane-tallant-3486ba6b, wojciech-mierzwicki
    - mixed-4: thibault-henry
26. **Summaries:**
    - Correct the mixed-4 claims (labels, value lines) and the mehilainen claim («four M2 orders»).
    - Add the soft-note count to mixed-1.

**Pipeline, not the writer**
- **Gate gaps:**
  - The cross-company identical-M2-sentence check passed pablo-ros and gordon-fallon. It probably exempts sentences that carry a URL; verify.
  - There is no check for M2 order, the pilot's four parts, the HYP-6 measure in the program lane, or a link right after an easy out.
- **Card:**
  - The tech-lane DPA sentence drops compliance.md's "Where applicable". Align it.
  - Capio topic 2 ("medication started with another provider") invites the other-provider-record inference in a Yazen market. Add a Never line that the record comes from Capio's own flow.
- **Lanes are still not carried per person** (third report).

## Coordinator review

```
agreement: ✅ agree
top_issue: Two Yazen-hint residues at Capio and the card's Message 2 structure (pilot parts, HYP-6 measure, Mehilainen order) are not followed; one targeted fix round on the fix list, import stays blocked until P1 items are done.
```
