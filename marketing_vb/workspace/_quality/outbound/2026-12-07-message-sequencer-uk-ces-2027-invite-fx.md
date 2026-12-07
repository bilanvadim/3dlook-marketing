---
qc_date: 2026-12-07
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-07-uk-ces-2027-invite-fx/messages/_batch-mixed-1.md + _batch-mixed-2.md + app-text.md
track: outbound
artifact_type: messages
product: fitxpress
total_score: 12/20
status: marginal
scored: 49 of 49 pairs (98 messages) + app-text.md, 20 companies
coordinator_review:
  agreement: agree
  top_issue: "Parallel batches converged on cross-company templates (6 exact sentences, DeerRun/UREVO name-swaps, one technical-lane template) that the per-company gate cannot see; plus 4 company-fact slips. Fix round split by batch to the same writers; coordinator runs a cross-company twin scan after."
---

# QC Report - message-sequencer - uk-ces-2027-invite-fx - 2026-12-07

**Artifact:** `_batch-mixed-1.md` (34 people), `_batch-mixed-2.md` (15 people), `app-text.md`, summaries, `_check.json`
**Total: 12/20, marginal.** Don't regenerate. The core rules hold everywhere. The problem is the two parallel writers converging on one template across companies, plus about 6 company-fact slips. A targeted fix round on about 25 pairs and the app text will do.

Scoring basis: I scored against `card-messages.md` (Rules + `#### Account facts`) and the two profile files. I took the gate (0 hard, limits, signature, bans, detector, completeness) as fact. D is not capped for the missing `product:` in the split files, which follows practice since 2026-09-29 (`split-messages` writes those files).

**Clean across all 49 (verified):**
- CES 2027 is in every M1. The booth, dates and scan are in every M2.
- No prospect booth number appears except Signsbeat 60643 (lew-honkean).
- Numbers come only from the card's list. "2-4 weeks" appears only in the two technical-integration pairs (Clément, Devin), per the card's integration line.
- No client, partner or competitor is named. No wrist, finger or price wording.
- The compliance line appears only at JODY (Aurore) and Qalzy (Kostas). "FitXpress is not a medical device." appears only at care-platform companies, OneStep, DRESIO and MORPHEUS, once per pair.
- **Health boundary: clean.** At OneStep there is no clinical-grade, risk, patient-group or "same session" wording. OPH and SickGPT carry "clinicians decide". MORPHEUS has no planning, results or surgery wording. DRESIO uses channel framing with no client names.
- **Resmed (Paris Carey): clean in the messages.** The copy uses the company line only and names no product. There is no "your app" and no sleep or therapy wording. The easy out is per Use.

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
- **The card rule "Identical sentences at two different companies are a failure" is broken several times. The gate checks only same-company repeats.** Exact matches:
  - The 동운 (ALICE Pro) and 태선 (maihub) M1 product sentence is word for word the same: «FitXpress is an SDK with an API: guided capture with pose validation on two phone photos returns 80+ body measurements…».
  - The jongwook (ALICE Pro) and faisal (IGNIA) M2 call sentence is identical: «If you are busy at your own booth or not in Las Vegas, a 15-minute call works too.». This is the same Faisal M2 where the coordinator reworded the booth sentence.
  - «It returns 80+ body measurements, under 45 seconds from the photos to structured results.» opens the M2 at 5 companies.
  - «We counted 112,100 scans in 2025 across all 3DLOOK customers.» opens the M2 at 3 companies.
- **An Account facts Never is broken.** canny-zhou M1 says «The body side of progress is a number from a scale, or nothing.». The UREVO Never list includes "any scale".
- **A Resolved instruction is ignored.** jasper-ching M1 says «Body measurements at that point are what the person tells the care team.». The OPH bullet says this side "is not described, so Message 1 writes about the method or asks".
- **Three call sentences refer to the booth line.** The card says nothing else in the message may refer to it, so these break on sends from Jan 8:
  - yuvalbg: «can replace the visit»
  - rona-admi: «replaces the visit»
  - kiki-xia: «A 15-minute call instead of the booth also works»
  - About 30 more call sentences end in «too / also / as well / the alternative». They still read, but only just, once the booth line is removed.
- **Card rule sentences were pasted into copy (prompt rule 11):**
  - The white-label rule appears almost verbatim in sukchan M2 («…The capture layer, where pose validation runs, stays fixed.») and rona M2.
  - Card question targets were used as the question in tomer, lei, evan, clément and iddobz.
  - The easy-out wording was pasted: «whoever decides on new app features» ×3 and «whoever runs partnerships» ×4.
- **The M2 value line repeats M1:**
  - evangan: one record per check-in through the API.
  - auroredeligny: timestamped.
  - clément: pose guidance.
  - batuhan: 80+.
- **Word-collision traps:**
  - devinbjames M2 «an API call per scan» (Velocity: never "scan" without "body").
  - kiki M1 «progress of two scans» (AEKE).
  - kiki M1 names «Qudong Future» although the card says "Brand to name: AEKE".

### B. Factual accuracy - 3/5
- Numbers: all from the card's list. No invented clients.
- **kiki-xia M1:** «At 3DLOOK we built FitXpress, a body scan inside AEKE Fit…» reads as if FitXpress already runs in AEKE Fit. The card rule is "never imply that any company on this list uses FitXpress".
- **app-text.md:** «{company} is showing at CES 2027» and «busy at your own booth» are false for Resmed. Resmed is not an exhibitor; Paris Carey is an app attendee. If she doesn't accept on LinkedIn, she gets this text on Dec 22 or Jan 4.
- **canny-zhou:** the scale line breaks the Never (see A).
- **jasper-ching:** the OPH process claim (see A).
- **Unsourced inferences:**
  - rachel-lissak: «That makes partnerships the route to clinics.»
  - faisal: «your dietitians and trainers». They are beta participants, not IGNIA staff.
  - eric-yang: «both built for care away from a hospital».
- **Overreach:**
  - tex-yang names «the Apex Titan 1 lineup». The Use field allows only "treadmills built around PitPat".
  - jin-su-kim and maxdarsonval say «a 15-minute live body scan», but the scan takes under 45 s; the 15 minutes is the slot.
- **Sourcing:** n/a (outbound). The compliance mention is handled by the card: GDPR at JODY and Qalzy only, data-handling forms in the technical lanes, and the medical-device sentence at the care and camera health accounts.

### C. Brand & tone - 2/3
- **Visible typo:** kostas-koukoravas M1 reads «…logs it in one tap, Food is weighed to the gram.». This is a CEO-to-CEO opener.
- **Dismissive tails about the prospect's method (the card says "never criticize the company's product"):**
  - «if at all» (jongwook, faisal)
  - «if anything» (dev-seunghyun)
  - «if they are collected at all» (curtiswongjy)
  - «or nothing» (canny)
  - hyuck-yang: «FitXpress fills that gap» to the CEO about his own app.
- **Close to a body promise:** canny M2 «a Steps Goal Workout can end with a visible change».
- **Hard for ESL readers:**
  - «in 15 minutes» can read as "15 minutes from now". It appears in about 10 booth lines (OPH ×3, RealWorks ×3, aurore, luke, lew, kiki).
  - «Booth 55630 is mine» ×8 at OneStep.
  - rona M1 «FitXpress is two phone photos».
- No banned words, dashes or follow-up formulas (gate).

### D. Format & structure - 2/3
- **_batch-mixed-2:** 13 of 15 M1s put 3-4 sentences and the question in one paragraph. The prompt asks for paragraphs of at most 2 sentences. They are faisal, chingwei, auroredeligny, clément, dev-seunghyun, 동건, luke, kiki, paris, myeongju, martincvk, maxdarsonval and devinbjames. Batch 1 keeps the question on its own line, so the two batches look different.
- **app-text.md:**
  - The link is glued after a colon («…also works: https://3dlook.ai/meet-us/»). The rule is the link alone on the last line.
  - Nothing says which name form fills `{company}`. A sender working from the CSV could put «Hangzhou Ruze…», which breaks the DeerRun Never, or «Zhile Holdings», «Qudong Future» or «RealWorks Teknoloji A.S.».
- **Summaries:** mixed-1 gives soft notes as "6 groups", not a number. Neither summary flags the cross-company overlaps or the Kostas typo.

### E. Output quality - 2/4
- **What works:**
  - Person-level hooks are real and specific: Max («the biggest limit… is feedback»), Tex (new chapter), Lei (Body Intelligence), Yuval Naveh (mobility signal), Keith (data platform), Michael (nutritionist).
  - Questions match the role: Zoey and Kiki (channels), Shahar (vendor review as CISO), Martin («Do you have a say…»).
  - The Paris referral is exactly on the line.
- **Cross-company template (MSG-7 risk "sounding automated"; per-track bar 60% uniqueness):**
  - **DeerRun vs UREVO (direct competitors):**
    - zoey and canny share the product sentence: «FitXpress adds a two-photo body scan inside [PitPat / the UREVO app]: 80+ body measurements and a 3D model, (delivered) by SDK and API(,) in your brand.»
    - tex and canny share the question: «What does [PitPat / the UREVO app] show a user about body change today?»
    - amber and kevin share the question: «When (sales) partners ask what [X] shows/offers beyond…, what do they ask about?»
    - amber and yvonne have M1 sentences 2-3 near-identical («We built FitXpress, a body scan from two phone photos… added inside an app… It would give [X] users body progress next to…»). These two are under 60% unique.
  - **Technical-integration (7 companies):**
    - «Body measurements would be a new input (for that flow).» (clément, devin)
    - «FitXpress is a web and mobile SDK with an API.» (동건, devin)
    - «Two photos with pose and framing guidance return 80+ … as one timestamped record per scan.» (clément, 동건)
    - «A basic integration typically takes 2-4 weeks.» (clément, devin)
    - «How would a [scan/body] record enter [X]'s data model?» (clément, devin, iddobz)
  - **Strength-gym, ALICE Pro vs LightWeight (two Korean smart-machine CEOs):**
    - They share a pain sentence (tape, scale or assessment, «if at all / if anything»).
    - They share a question: «How do gyms on HAPTREX / your centers check body progress between training blocks today?»
    - dev-seunghyun and maxdarsonval share the M2 opener: «Coach and [member/athlete] can open the same body record… web and mobile SDKs (come) with an API».
  - **Health-platform:**
    - alex-park and aishwarya share the question: «Which data sources [can/do] (your) partners plug into [X] today?»
    - aurore and lew share the pain: «…usually [comes/reach] … as a [scale weight/typed number] or a clinic reading.»
    - ethan, emre and lew share the M2 opener: «BMI and BMR [arrive/come] … calculated metrics».
  - **Stock M2 openers:** about 16 of 49 M2s open with a bare proof sentence and nothing tied to the company. The 100+ line opens 6 of them, all at different companies.
  - **Other near-identical M2 openers across companies:**
    - «The module comes as / is web and mobile SDKs with an API» (chingwei, jin-su, martincvk)
    - «The 3D model compares two scans… side by side» (zoey, canny, frank)
    - «Scan records carry random identifiers, and…» (태선, 동건)
    - Closers: michael and tomer, kevin and frank.
- **Writing bug:** «It returns 80+…» opens a standalone M2 sent 4 days later with no antecedent for "It" (tex, hyuck, venus, yuvalbg, batuhan).
- **Weak questions:**
  - lei: «How do users record body change next to the food log today?» comes right after M1 has told him how.
  - yuxinchen06: «How often does your app ask users for body data at a check-in?» Her M1's first sentence gives the cadence.
  - amber: the question is circular («…ask what PitPat shows beyond a run, what do they ask about?»).
- **Research or CRM framing leaking into copy:**
  - hyuck M1 «The page shows…».
  - «RealWorks (HaloScape)» opens all 3 RealWorks M1s.
  - kiki «Qudong Future shows AEKE».
- **Same-company checks:**
  - **OneStep (8):** acceptable under Vadim's 2026-11-20 rule. Hooks, questions and M2 openers are all different. Shared: «module OneStep offers its clinic partners» ×5, «separate two-photo step in the same app» ×5, one booth sentence ×8. Watch frank M2 «which a clinic can review with the person», which sits close to the Never on offering the scan to OneStep's patient groups.
  - **maihub (4):** all four M1s state the same gap (no body step between checkups). That is allowed, but on a forward it reads as a mail merge, and hyuck's version leaks «The page shows».
- **Name check for the coordinator:** «Hi Lew» (lew-honkean). "Lew Hon Kean" is most likely surname first (Malaysian Chinese), so the given name is probably Hon Kean. Verify before import.

## Top 3 issues (priority for improver)

1. **Cross-company templating from two parallel writers, and the gate does not see it.**
   - 6 exact cross-company sentences: 동운/태선, jongwook/faisal, and the M2 openers ×5 and ×3.
   - DeerRun/UREVO pairs that read as one message with the name swapped.
   - The technical-integration lane is one template across 7 companies.
   - Prompt or gate gap: `check-messages` compares sentences only within a company. Add a cross-company exact and near-duplicate check covering M1 opener, product sentence, question frame, M2 first sentence and closer.
2. **Company-fact slips:**
   - kiki's «a body scan inside AEKE Fit» (reads as an existing integration).
   - canny's scale line (Never).
   - jasper's OPH process claim (Resolved says ask).
   - app-text says Resmed «is showing at CES 2027».
3. **M2 craft:**
   - «It returns…» with no antecedent ×5.
   - About 16 bare-stat value lines.
   - 3 call sentences that point at the booth line (yuvalbg, rona, kiki). They break on Jan 8+ sends.
   - Kostas M1 typo.

## Fix list (person id → file → sentence → what must change)

QC gives no replacement wording. Rerun `split-messages` after the fixes.

1. **kostas-koukoravas, _batch-mixed-1, M1:** «…logs it in one tap, Food is weighed to the gram.» Fix the comma splice and the capital F.
2. **canny-zhou-79aab5102, _batch-mixed-1:**
   - M1 «The body side of progress is a number from a scale, or nothing.» breaks the UREVO Never ("any scale"). Write it about the method in general without a scale, or ask.
   - M2 «a Steps Goal Workout can end with a visible change» edges toward a body promise. Reword.
3. **kiki-xia-b546581aa, _batch-mixed-2:**
   - M1 «At 3DLOOK we built FitXpress, a body scan inside AEKE Fit that adds something at home on the phone.» It implies an existing integration and «adds something» is vague. Restate it as what the scan would add inside AEKE Fit.
   - M1 «Qudong Future shows AEKE» → AEKE.
   - M1 «progress of two scans» → body scans.
   - M2 «A 15-minute call instead of the booth also works» must not refer to the booth line.
4. **jasper-ching-678965362, _batch-mixed-1, M1:** «Body measurements at that point are what the person tells the care team.» Turn it into a general-method line or a question, per the OPH Resolved note.
5. **태선-이-8751772a2 or 동운-권-05b1593a3, _batch-mixed-1, M1:** the product sentence «FitXpress is an SDK with an API: guided capture with pose validation on two phone photos returns 80+ body measurements and body composition estimates as one structured record per scan.» is identical at maihub and ALICE Pro. Reword one.
6. **faisal-a-ahmed, _batch-mixed-2, M2:** «If you are busy at your own booth or not in Las Vegas, a 15-minute call works too.» is identical to jongwook M2 (_batch-mixed-1). Reword one.
7. **tex-yang-9a03a011, hyuck-yang-468b97116, venus-c-2a4968b6, yuvalbg, batuhang%c3%bcndo%c4%9fdu, _batch-mixed-1, M2:**
   - «It returns 80+ body measurements, under 45 seconds from the photos to structured results.» has no antecedent for "It" and is the same opener at 5 companies.
   - Give the sentence a real subject, keep the verbatim speed phrase, and tie each to that company. For batuhan, avoid repeating M1's 80+.
8. **amber-qiu-aa168a2a4, jasper-ching-678965362, yuval-naveh, _batch-mixed-1, M2:** «We counted 112,100 scans in 2025 across all 3DLOOK customers.» is the whole value line at 3 companies. Keep the sentence verbatim, but add a company-tied value line or move one or two of them to another allowed value.
9. **yvonne-chen-bb4a0b1b3, _batch-mixed-1, M1:** «We built FitXpress, a body scan from two phone photos with 80+ body measurements and a 3D model, added inside an app by SDK and API.» and «It would give UREVO users body progress next to their workouts.» mirror amber-qiu (DeerRun). Rewrite Yvonne's product and benefit sentences.
10. **canny-zhou-79aab5102, _batch-mixed-1, M1:**
    - The product sentence «FitXpress adds a two-photo body scan inside the UREVO app: 80+ body measurements and a 3D model, by SDK and API, in your brand.» mirrors zoey-teng.
    - The question «What does the UREVO app show a user about body change today?» mirrors tex-yang.
    - Rewrite both; the Custom Programs and Trends hooks support a different question.
11. **kevin-wu-2468131bb, _batch-mixed-1, M1:** the question «When partners ask what the UREVO app offers beyond workout tracking, what do they ask about?» mirrors amber-qiu. Change Kevin's. Amber's own question is circular and should be tightened too.
12. **devinbjames, _batch-mixed-2:**
    - M1 «Body measurements would be a new input.» and «FitXpress is a web and mobile SDK with an API.» duplicate Clément and 동건. Rewrite the M1 around Ve Coach's inputs.
    - M2 «an API call per scan» → body scan.
13. **clément-draghi-952943105, _batch-mixed-2, M1:**
    - «Two photos with pose and framing guidance return 80+ body measurements and body composition estimates, as one timestamped record per scan.» duplicates 동건-이-054073228. Change one of the two.
    - The question «How would a scan record enter JODY's data model?» duplicates iddobz («…enter OneStep's data model…»). Change one.
    - «You lead R&D and AI at JODY»: the card says address by area (data and product). Check that wording.
14. **dev-seunghyun, _batch-mixed-2:**
    - M1 «Body change between training blocks is often a tape or a booked assessment, if anything.» and «How do your centers check body progress between training blocks today?» mirror jongwook (ALICE Pro). Change the question; the "fuse workout data with health data" hook supports another one. Drop «if anything».
    - M2 «Coach and member can open the same body record…» mirrors maxdarsonval M2. Reword one.
15. **yuvalbg and rona-admi, _batch-mixed-1, M2:** «can replace the visit» and «replaces the visit» point at the booth line. Make the call sentence stand alone.
16. **hyuck-yang-468b97116, _batch-mixed-1, M1:** «The page shows no body-measurement step between two checkups.» and «FitXpress fills that gap…» leak the research source and tell the CEO his app has a gap. Reword both as a method line or a question.
17. **leizhaostone and yuxinchen06, _batch-mixed-1, M1:** each question is answered by its own M1:
    - Lei: «How do users record body change next to the food log today?»
    - Yuxin: «How often does your app ask users for body data at a check-in?»
    Ask something M1 has not stated.
18. **aishwarya-ganesh-03369468, eemreyucel, batuhang%c3%bcndo%c4%9fdu, _batch-mixed-1, M1:**
    - The opener «RealWorks (HaloScape)…» ×3 reads like a CRM field. Use the HaloScape brand in prose.
    - aishwarya's question «Which data sources do your partners plug into HaloScape today?» mirrors alex-park (maihub). Change one.
19. **app-text.md:**
    - **Resmed:** «{company} is showing at CES 2027» and «busy at your own booth» are false for Resmed. Add a non-exhibitor variant for Paris Carey or exclude her from the app channel.
    - **`{company}` slot:** state that it takes the brand form from Account facts (DeerRun, UREVO, AEKE, HaloScape, ALICE Pro…) and never the legal entity.
    - **Link:** put the link alone on the last line before «Katerina».
20. **sukchan-sean-hong-08549a10b and rona-admi, _batch-mixed-1, M2:**
    - Both paste the card's white-label rule («…The capture layer, where pose validation runs, stays fixed.» / «Pose validation in the capture layer stays as it is.»). Use the writer's own words.
    - tomer-shussman-3958ba9b's question «Which clients would a combined body and movement check serve first?» is the card target verbatim. Reword it.
21. **evangan, auroredeligny, clément-draghi-952943105, batuhang%c3%bcndo%c4%9fdu, M2:** the value line repeats M1 (record per check-in, timestamped, pose guidance, 80+). Use a value M1 did not use.
22. **Watch-level, single sentences:**
    - rachel-lissak-2a734a45 M1 «That makes partnerships the route to clinics.» is an unsourced inference.
    - faisal-a-ahmed M1 «your dietitians and trainers» are beta participants, not IGNIA staff.
    - eric-yang-a10056299 M1 «both built for care away from a hospital».
    - tex-yang-9a03a011 M1 «Apex Titan 1» goes beyond the Use field.
    - jin-su-kim-ab673992 and maxdarsonval M2 «a 15-minute live body scan»: the slot is 15 minutes, the scan is not.
    - frank-vickory M2 «which a clinic can review with the person» is close to the OneStep patient-group Never.
    - curtiswongjy M1 «if they are collected at all», and jongwook and faisal M1 «if at all» / «if it is recorded at all»: drop the dismissive tail.
23. **_batch-mixed-2, all M1s except jin-su-kim and lew-honkean:** split the 3-4 sentence paragraph so the question stands on its own line, as in batch 1.
24. **lew-honkean-99304721, _batch-mixed-2:** «Hi Lew» is probably the surname. Verify the given name (likely Hon Kean) before import.

**Score: 12/20 (marginal). A 3 · B 3 · C 2 · D 2 · E 2.**

## Coordinator review

(filled in by Claude in chat after the auto-QC)
