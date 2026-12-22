---
qc_date: 2026-12-22
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-21-us-glp1-provider-map/messages/_all-pairs.md
track: outbound
artifact_type: messages
product: fitxpress
total_score: 14/20
status: marginal
scored: 69 pairs, against card-messages.md + _profiles-mixed-1/2.md; gate (0 hard / 100 soft) taken as fact
coordinator_review: pending
---

# QC Report - message-sequencer - US GLP-1 provider map (69 pairs) - 2026-12-22

**Total: 14/20 - marginal.** Do not regenerate. The defects are single slots on named people: 20 must-fix rows (21 people), then a should-fix list.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 3 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 2 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong

### A. Adherence - 3/5
- Pain is pinned on the named company, which `common.md` forbids: Sabrina, Caulen, Joe Danielson, Chase, Lauren.
- History-of-Nick override: 3 of 7 (Rob, Stephanie, Luca) still lead with weight-only follow-up.
- Rob's pilot leaves out the next deployment scope. The rule is whole or not at all.
- Garrett cites integration time, which the GLP-1 pack keeps out of cold copy.

### B. Factual accuracy - 3/5
- Numbers are all in allowed forms. No client, competitor, drug, FDA letter or lawsuit is named. Taylor Kantor's copy does not call him CEO.
- Tamera's Teladoc role is misstated.
- Chase is told «your own app». Belle has a portal in `companies-verified.csv` and no app in the account facts.
- Check-ins the card does not confirm: Joey (Amble), Corbin (Ivim).
- Zishe's scan is tied to adjusting treatment, which the decision-support rule bars.

### C. Brand & tone - 2/3
- Questions that presuppose a gap: Lauren, Sina, Carrie, Tamera.
- Joey and Jessica put a weakness of weight data right after their company's own published research.

### D. Format & structure - 3/3
- No scoring issue. `patrick-taylor-md` proof field says «repeatability §1.2 not used», but Message 2 uses it.

### E. Output quality - 3/4
- Strong: Suzanne, Alice, Aaron Hong, Jon Hambidge, Katie, Andrew, Weiss (apart from one word), Kathleen's question.
- Same-company frames differ. No identical Message 2. OrderlyMeds asks a variant of «after the first prescription» six times, which the campaign rule causes.

## Must-fix (most serious first)

| # | person_id | sentence | what is wrong | what it should do |
|---|---|---|---|---|
| 1 | zisheabraham | M1 «Your providers can review them when they adjust a plan.» | Ties the scan to treatment adjustment (no decision support) | Stop at providers reviewing dated records |
| 2 | chase-jardine-14962431 | M1 «in your own app or web flow»; «what those conversations usually have to go on is a reported weight» | Belle has a portal, no app; the pain is about Belle's own support calls | Use the web flow only; state the pain about remote care in general |
| 3 | joey-stiver-7a11b2406 | M1 «that data usually starts with the number a patient types in, which says nothing about fat or lean mass»; M1 and M2 «each (scheduled) check-in» | Reads as criticism of Amble's survey (a Never); check-ins not confirmed | Separate the survey from the pain; tie the scan to portal follow-up or points Amble chooses |
| 4 | tamerabarnes | M1 «Telehealth program management at Virginia Commonwealth University and then Teladoc Health» | She was Regional Medical Director at Teladoc, program manager only at VCU | Give each role its own employer |
| 5 | bethany-kelleher-b30035204 | M1 «probably hears when the scale frustrates people»; M2 «when a patient writes in discouraged» | Implies a weight program at Yucca (unclear) and guesses what she hears | Speak of remote care in general; keep her question |
| 6 | patrick-taylor-md | M2 «we tested it internally on a real-world customer dataset with five repeated scans per participant» | Reworded §1.2; only the approved sentence is allowed, verbatim | Drop the clause, keep the approved sentence; correct the proof field |
| 7 | sabrina-burgi | M1 «At FuturHealth... a weight entry alone gives that team a narrow view» | Asserts a weakness of FuturHealth's care team | Move the pain to remote programs in general |
| 8 | caulen | M1 «A scale entry in that tracker shows one number and misses where the body is changing» | Criticizes Brello's own app | Credit the tracker, state the limit about scale weight generally |
| 9 | joe-danielson-8a895a51 | M1 «body progress at Ivim or anywhere else is hard to model when it lives in typed numbers and loose photos» | Names Ivim in the pain; unsupported about its data | Remove Ivim from that sentence |
| 10 | rob-rebak-4740223 | M1 «Outcome reporting built mainly on weight leaves body composition out»; M2 «Completion and review time per record are assessed together» | Weight-only lead barred for Nick's contacts; Calibrate already tracks beyond weight; pilot omits the next scope | Lead with the dated record the care team reviews; ask about circumferences; finish the pilot design |
| 11 | stephanie-b-slade | M1 «the only thing both sides can look at is a scale reading» | Same override; also not true of Calibrate per the account facts | Lead with dated progress a member and care staff view together |
| 12 | lucaranaldi | M1 «richer when it holds more than a weight entry»; «a priority for Found's product this year or next?» | Same override; the question qualifies a budget, and «this year» ends in nine days | Lead with the record or the member view; ask what employers or health plans want to see of progress, without routing body data to them |
| 13 | lauren-dutton-08b378111 | M1 «Which part of member progress does your dashboard struggle to show?» | Presupposes a fault in her product; «where I would look as a product lead» also poses as a peer | Ask neutrally what the dashboard shows or what she wants added |
| 14 | garrettlang | M2 «A basic integration typically takes 2-4 weeks.»; M1 «In both, a scale reading is a thin progress signal» | Integration time is out of cold copy; «both» makes engineering leadership a place with scale readings | Lead M2 with the identifier and data flow; tie the scale line to the gym only |
| 15 | yasemin-altuglu-6b31t | M1 «compliance makes me think about what a Remedy clinician can document at a remote check-in» | Hints at a documentation gap at a company with an FDA letter | Drop compliance and documentation; use clinical operations and review |
| 16 | jessica-duncan-md | M1 «Between visits, though, a weight value is often the only body figure that gets recorded» | «though» turns the Obesity Pillars mention into a comment on method | Break the link; make the pain general |
| 17 | corbinricker | M1 «At a scheduled check-in in the Ivim app»; «Who at Ivim owns what patients submit at a check-in?» | States scheduled check-ins as existing; the card confirms same-day visits and refills only | Say what the scan would add at points Ivim chooses; ask who shapes follow-up |
| 18 | zabinbashar | M1 «How much does your product rely on the weight a member types in?» | With the cross-check line it reads as doubt about members' honesty; assumes typed weight at Mochi | Keep the cross-check as care-team comparison; ask what the app shows or collects |
| 19 | surkhabi, shaunsteingold | M1 «for your clinicians»; «can your clinicians see» | Both are `rx=partner-network`: never imply the brand employs clinicians | «the clinicians on the program» |
| 20 | anthonykantor | M1 «Ivim made a symptom score something repeated before each refill»; «Ivim's refill check-in» | HormoneIQ belongs to women's hormone care; the copy stretches it to the whole program | Name hormone care, then ask if a similar rhythm suits weight care |

## Should-fix

- **joshdickson40:** «the app has since gained» is an invented sequence; the photo upload line implies a Mochi feature nobody confirmed.
- **harismemon:** «With a combined platform» describes integration status of the acquisition (a Never).
- **gibb-clark:** «serve YourEra for Business» leans toward employer use of body data; «sleep testing» is not in the card.
- **cfletcher:** «A weight field beside that log» is an unconfirmed app feature.
- **sina-arham-15a48b232, jia-yi-zhang:** the questions presuppose a gap.
- **nanug:** «what Belle can and cannot measure remotely» does the same.
- **matt-brice-4a0b8a5:** M2 «in place of loose photos or notes» implies Belle works from them.
- **torear, daniel-gildenhuys, morganloveland, shayna-tlusty, javi-derausquin:** pain sits right beside their own team's work and reads as being about it.
- **melissa-miles-810642268, zakhaws, danielbrudyak:** the question is not how patients are followed after the first prescription, which the rule asks for.
- **zakhaws:** small size is mentioned three times in one pair.
- **justinrshane:** «the slow parts to make in house» has no source.
- **alice-sykes-6b24782a:** M2 opens «It can be measured.» with nothing for «It» to refer to.
- **kathleen-callisto-714186127:** «Dated 80+ body measurements can show» is broken grammar.
- **kaitlyn-boling-80923a290:** «Fifty410» and «Fifty 410» in one message.

## Top 3 issues

1. Pain stated about the prospect's own app, team or research, not about remote care in general.
2. Program facts stretched: Belle's app, check-ins at Amble and Ivim, a weight program at Yucca, HormoneIQ scope, Tamera's Teladoc role.
3. Campaign overrides missed: weight-only lead for three Nick contacts, one incomplete pilot, integration time, reworded repeatability.

## Pipeline, not the writer

- The rules depend on `channel=` and `rx=`, but neither value appears in the card or the profiles. Rows 2 and 19 come partly from that.
- The card gives the 2-4 week integration figure and bars integration time a few sections earlier. Row 14 follows from that conflict.
- 89 of the 100 soft notes are sentence pairs, nearly all matched on the fixed boundary line glued to the link sentence. The other 11 are the boundary line itself. Excluding it would make the notes usable.
- notify.py was not run: this QC run had no shell tool.

## Coordinator review

(filled in by Claude in chat after the auto-QC run)

agreement: ✅ agree
top_issue: pain stated as a weakness of the reader's own app or team; all 20 must-fix rows and the should-fix list applied in one round (64 sentence changes), gate 0 hard, no second QC (first was 14). Left: «scheduled check-ins» as product-use wording in ~12 product slots.
