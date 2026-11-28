---
qc_date: 2026-11-28
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-11-19-eu-connected-fitness/messages/_all-pairs.md
track: outbound
artifact_type: message
total_score: 9/20
status: failed
coordinator_review: done
---

# QC Report — message-sequencer — 2026-11-28 — eu-connected-fitness

Saved by the coordinator from the opus quality-controller's final report (subagents cannot write report files). 108 pairs, all read, checked against `card-messages.md`.

**Total: 9/20 — failed.** QC: regenerate the mixed-1 Message 1s (Basic-Fit pain lines, Basic-Fit and SATS openers); line fixes for the other three batches.

What holds up (QC): numbers only from the allowed list; compliance lines verbatim and per lane; "100+ clients" only to CEOs/sponsors (9); no client, competitor, vendor, EGYM, device or service name; vendor-published apps always in the vendor form; Fitify, EVO, L'Orange Bleue, Trainingym rulings followed; Sweden-based SATS people get programmes only; every member-app pilot includes retention; mixed-3 mostly strong.

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 2 | 5 |
| B | Factual accuracy | 2 | 5 |
| C | Brand & tone | 1 | 3 |
| D | Format & structure | 2 | 3 |
| E | Output quality | 2 | 4 |

## What was wrong (summary)

- **A.** ~36 M1s open on a personal hook with no company line from Account facts (Basic-Fit 7, SATS 7, Benefit 7, GO fit 4, VivaGym 7, L'Orange Bleue 3, Lifesum 1). Basic-Fit assessment branch ignored in all 12 pairs. 12 non-buyers without an easy out (Benefit technical-integration 6, Lindberg, Gualix, Prieto, Brestrich, Stensrud, Stark). People notes ignored (Eloïse, Henk Jan, Stensrud's title; Collet / Clément C. identity). Card wording pasted (Fitify M1; "judge a new step's effect on onboarding completion" ×3; "beyond booking and access"; "Web and mobile SDKs and the API are ready"). Pilot design without "rollout only if met" (Hofmeester, Subbotina, Henriksen, Sandal, Wille, Martos).
- **B.** Basic-Fit 11/12 M1s say progress rests on a scale weight or unmeasured photo: contradicts Account facts (body-composition device in every club, results saved in the app) and the Never "that Basic-Fit lacks body data". VivaGym copy invents in-club assessments and trainer notes (branch: plan). GO fit lines contradict the station-based, partly self-guided assessment. ~20 Benefit lines and others state "typed weight" pains as company facts. Data handling: "a scan record in Min side would carry a randomly generated identifier" (Lindberg) and "each scan record in a client club's app is tied to a randomly generated identifier" (Hernández) misstate compliance.md (the random ID is on 3DLOOK's side). "The record stays with …" ×3 implies 3DLOOK keeps nothing (use "owns"). Karol Cender M1 names Jatomi Fitness (another chain). Overclaims: Kolsrud "without extra preparation", Vanberg "both start from the same numbers".
- **C.** ~15 pains criticise staff, coaches, the app or the platform (nicolas S., Tortosa, Hellström, Hernández, Montero, Colomina, Martos, Mermans, Montero H., Prieto García, Vilhena Silva, Ramirez). 16 ungrammatical easy outs ("I can show…, or point me") (14 Benefit, Lundgren, Teixeira). Broken lines for non-native readers (Aleksandravica, Subbotina, Giæver, Andås, Wille, Collet, Montero H., Stensrud M2 no verb, Martos M2, Dieieva, comma splices). Generic opener (Raluca Marin). Idioms ("operations seat", "chief of staff seat", "operating floor up", "You know…" ×10).
- **D.** mixed-2: no blank line before `Olena` in all 35 M2s. Storm-Olsen legal@ between call offer and link. Montero, Colomina: value sentence after the call offer. Gualix "The integration page". Puchalska "redesigned this month".
- **E.** Near-identical cross-company M2s missed by the gate (Lehner Bodystreet vs Brestrich Gymondo; training-lane value ~12×); Gualix/Chamizo shared M1 sentence. M2s not continuing M1 (Marin, Evertsen, Zulpo, Ciechomski, Hellström, Barbosa). Strongest: Actic (Viktor Johansson), Activerse, Fastic, Freeletics, Yazio, INJOY, Bodystreet (Matthias Lehner), Fitness24Seven, SportCity, Pablo Fridlender.

## Top 3
1. Basic-Fit M1s state a false pain (scale weight / unmeasured photo) against Account facts.
2. ~40 pains stated as company facts, ~15 criticising staff or product; VivaGym and GO fit copy invents or contradicts assessments.
3. Structural gaps: ~36 M1s without a company line; 12 non-buyers without easy out; 16 ungrammatical easy outs; two random-ID misstatements; people notes ignored.

## Line-level fixes by batch

### benefit-systems
- lukasz-gadek: M1 "Today that is often a typed weight or photos…": state the pain as a method, not as how Zdrofit+ works.
- anetabarańska: M1 open on a fact from Account facts instead of "For Zdrofit+, a new feature also means a new flow…". Reword "Body progress in the app is often…" as a method pain. M2: add an easy out (whoever reviews new app vendors).
- ann-bieńkowska: M1 open on a fact from Account facts, not the T-Mobile line plus "a new step has to earn its place". M2: "I am glad to show it, or point me" → give "point me" its own subject ("or you can").
- filipcybulski: M1 add a company line from Account facts. Reword "body progress is often a typed weight with no structure" as a method pain. M2 "The record stays with Benefit Systems" → owns wording.
- jakub-kloch-7b411293: M1 "In the Zdrofit+ app, that is often a typed weight…" → method pain. The question is about his past trainer role: tie it to his own partner-relations work. M2: fix the easy-out grammar.
- jaroslaw-zulpo: M1 open on a fact from Account facts. M2 value line must answer the scheduling question. Fix the easy-out grammar.
- jarosław-czyż-9a8a0795: M1 "Their progress then lives in the app, often as a typed weight" → method pain. M2: fix the easy-out grammar.
- joanna-balcerzak-058b1711: M1 reword the app-fact pain. M2: fix the easy-out grammar.
- jolantarycerz: M1 reword the app-fact pain. M2: fix the easy-out grammar. Cut the speed sentence (speed is not the point here).
- jwojcinski: M1 reword the app-fact pain. M2: add an easy out.
- karol-cender-491407136: M1 remove "Jatomi Fitness". Remove "it can differ from club to club" (unsupported). Make the question readable ("How do business projects decide…"). M2: fix the easy-out grammar. Cut the speed sentence.
- karol-smolag-2a873a117: M2 "The record behind it stays with Benefit Systems" → owns wording. Fix "I am glad to join, or point me".
- karolinawojtowicz: M1 add a company line from Account facts. Replace the pasted question target "judge a new step's effect on onboarding completion". M2: fix the easy-out grammar.
- katarzyna-głowacka-: M2: fix the easy-out grammar.
- katarzyna-puchalska-77ba6366: M1 "redesigned this month" → "in November". M2: add an easy out.
- magdalena-siwek-730249119: M2 "A short call would go deeper, or point me" → fix the grammar.
- michał-zawalich-381239b6: M2: fix the easy-out grammar.
- paweł-ciechomski: M2 value line must continue M1's question about signals for a new product (it currently switches to trainer review). Fix the easy-out grammar.
- radosław-wojtczuk-b845bab4: M1 reword the app-fact pain. M2: add an easy out.
- tomasz-zareba-b69157109: M1 "The progress record beside those workouts is mostly a typed weight" is an unsupported company fact → method pain. M2: fix the easy-out grammar.
- zdzisław-sondej-862279b5: M1 replace "fits a question the Zdrofit+ app raises" with a fact from Account facts. M2: add an easy out.
- zefiryn-tora-479b897a: M1 "which makes onboarding steps important" does not follow from the line before it: make the link logical. M2: add an easy out.

### mixed-1
- elo%c3%afse-cilia-6131b3147: Greeting "Eloïse". M1 pain contradicts Account facts (body-composition results are already in the app): rebuild on the Use item plus one neutral MSG-4 addition. M2: fix the comma splice.
- henk-jan-thoes-7629356: Greeting "Henk Jan". M1 add a company line from Account facts. Same Basic-Fit pain rebuild.
- edgar-damen-b2340928: M1 "usually differs from club to club, because it rests on a scale weight…" is false: rebuild on the assessment branch. M2 "read the same way in every club" implies clubs differ today: reframe.
- ievaaleksandravica: M1 opener "Got me thinking, your background…" is ungrammatical. "key on" is an idiom. Pain contradicts the facts. Add a company line.
- jakehofmeester: M1 "Body progress in the app is usually self-reported weight…" is false. Replace the pasted question target. M2: add "rollout only if met".
- pierre-coolen-770755164: M1 "Member questions about progress usually meet a scale weight…" is awkward and contradicts the facts. Add a company line.
- raluca-marin-3b25391a1: M1 replace "Wanted to reach out to the Basic-Fit business side in Belgium" with a fact from Account facts. M2 value line must continue the question.
- rédouane-zekkri-a89689b8: M1 pain contradicts the facts. Add a line from Account facts next to the profile hook.
- sec-ching-yong-msc-54432a58: M1 "ends up resting on a scale weight or a photo" contradicts the facts (results are in the app, where Ruby could answer from them).
- sébastien-taylor-19823218: M1 "a progress check often looks different from club to club, a weight here, a photo there" is false and a comma splice. M2 "reads the same wherever they train" implies clubs differ today.
- valentina-subbotina-bb9245182: M1 "counts calories and club visits, and body change is usually added through a scale weight" is false (the app tracks body composition and weight). Fix the opener "Had a thought from your analyst background". M2: add "rollout only if met".
- youri-van-baast-8178b71a6: M1 pain contradicts the facts. M2: fix the comma splice.
- christopherhenriksen: M1 "usually checked with a scale weight or a photo" is unsupported for SATS: use a method pain or the Q3 line. M2: fix the comma splice. Add "rollout only if met".
- ellen-marie-vanberg-53098b7b: M1 "Your remit covers group training and personal training" is not in Account facts: use "earlier Head of Group Training". M2 remove "Group and personal training both start from the same numbers".
- gaute-thu-sandal-ab25602: M2: fix the comma splice. Add "rollout only if met".
- kine-stensrud-5b347829: M1 remove the title "Country Manager Product" (people note: role area only). M2: the first line has no verb. Add an easy out.
- annika-stark-844a1920: M2: add an easy out.
- camilla-westad-kolsrud-0a066b16: M1 "Data and insight at SATS reads what members do" is awkward. "body progress today sits outside that data" contradicts the facts. M2 remove "without extra preparation".
- hwille: M1 "Noticed your background from digital head at Vipps to…" is ungrammatical. Add a company line. M2: add "rollout only if met".
- kristianandas: M1 opener "This stood out in your headline…" is awkward. Add a company line from Account facts.
- margrethe-giæver-379614104: M1 opener "Had a thought from your Nordic role…" is awkward. Add a company line. M2 "shows a member measured numbers" is a garden path.
- martinstormolsen: M1 add a company line. The opener presumes the reader's view. M2 move the legal@ sentence before the call offer.
- wencheevertsen: M1 add a company line. M2 value line must continue the question. Do not start a sentence with the bare URL.

### mixed-2
- ALL M2s in this batch: add a blank line before `Olena`.
- jesus-diaz-garcia: M1 remove the idiom "how much the 'te evaluamos' step … carries". Soften "often rests on a weight the member types in" (te evaluamos is also self-guided in My GOfit).
- bart-mermans-08932782: M1 "depends on who runs the assessment" criticises staff and contradicts the facts. Drop the new-centre framing, which leans toward expansion (Never).
- darío-cruz-terrón-9663362a: M1 remove "from the operating floor up". "usually measured when the member comes to the centre" ignores the self-guided option.
- davidmonteroh: M1 remove "You work with data that has a shape." "depends on who runs it" criticises staff.
- eugenio-perez-carlini-6887b2100: M2 retention → "members still active in the app's progress journey" (term unknown). Add an easy out to the My GOfit owner (the card doubts his title covers the app).
- javier-gualix-vidal-038bb5141: M1 add a company line. The "several places, each in its own form" sentence also appears at VivaGym. M2 "The integration page" → name it correctly. Add an easy out.
- maria-jose-pascual-0b9a8281: M1 "The numbers often stay in the trainer's notes, with no structured record in My GOfit" contradicts the facts and blames trainers.
- mario-barbosa-7b652a: M2 "Here is a short version of how I see the design" is vague: tie it to the M1 question.
- marioprieto6: M2: add an easy out.
- clement-collet-0b195390: M1 remove "You know what you say about the member side." Verify or drop "more than ten years".
- clément-c-23b377345: M1 add a company line from Account facts.
- josenercellas: M2 "the record stays with l'Orange bleue" → owns wording.
- jérôme-olivard-900181128: M1 the coach builds the programme after a conversation, then the programme sits in the app: fix that order. Soften the app-fact pain.
- nicolas-imielski: M1 replace "You need a progress check that works the same in each" with the one-app-across-the-network fact from Use.
- nicolas-s-a9532325: M1 "because each coach records it in their own way" criticises coaches and ignores the four-week bilan in the app.
- xavier-seignour-🌐-8005a8133: M1 "the coach has only what the member reports" is a pain stated as a company fact → method wording.
- kribba: M1 "only as regular as the member's routine" implies members lapse: reword.
- cecilia-girell: M1 "and that is where body progress stops" frames the log as a gap (Never). M2 value line must continue the question.
- dtsomaia: M1 replace the pasted question target. Cut the presumptions "You own growth product… You watch each step".
- juanmamontero: M1 "only as recent as the last visit" calls the device insufficient (MSG-4). Replace the pasted question target and the tag ", as a module in Manager?". M2 move the SDK sentence before the call offer.
- rafael-martos: M1 "Body evolution sits outside that loop" is gap framing. Replace the pasted question target "beyond booking and access" (access control is Never). M2 "A pilot … scans" is ungrammatical. Add the criteria and rollout parts. Do not paste the lane note.
- bernardo-hernandez-bola%c3%b1o: M1 "leaves no route for a scan taken at home" criticises the platform. M2 "each scan record in a client club's app is tied to a randomly generated identifier" → each scan uses a random ID on 3DLOOK's side.
- iñigo-colomina-fajardo-b94476a0: M1 "only as recent as the last one" calls the device insufficient. M2: do not paste the lane note.
- pablofridlender: M1 "only as far as members type" implies members lapse: reword.
- albachamizo: M1 add a company line. The "several places" sentence is identical to GO fit's.
- antonioprietogarcia: M1 "the body check depends on who is free to run it" invents an in-club check (none published) and implies staff shortage.
- aurelio-arpaia-3a4754122: M1 "which today rests on a weight they type in" is unsupported. Remove the idiom "chief of staff seat".
- cristinaburzako: M1 "mostly typed by the member" is unsupported → method wording.
- dipanda-vilhena-silva-b8326248: M1 "Too often it is a note with no structured record" invents assessments and blames trainers. "You run … personal training" is not verified.
- esmeralda-ramirez-sanchez-b2171a168: M1 the trainer-notes line invents an assessment and implies a staff-time pain. "sit in no structured record" is ungrammatical. The question presumes a staff-time problem.
- francisco-tortosa-aguilar-36b67349: M1 "has little else in the VivaGym app" criticises the app.
- jaime-huete-ormaechea-ab923726: M1 "varies from club to club, and each club keeps its own numbers" is invented.
- jaime-olazabal-83423ba9: M1 "differs from club to club, with no measurement behind it" is invented. Add a company line.
- jose-medina-3a0b065b: M1 "In the VivaGym app, a scale reading misses…" is wrong: the app takes no scale reading. Remove "You think about what a member sees".

### mixed-3
- cathrine-alterlund-654a09b8: M1 "Your background … fits a question about the Actic app" is awkward. M2 "one clear object to look at" is awkward.
- niklas-johansson-b7913443: M2 "A call would show it on real screens." → make it an explicit call offer.
- emma-lehner: M1 "background as a sports physiotherapist shows in how Bodystreet works" is not in Account facts and adds health framing. M2 value line is near-identical to beatrice-brestrich-84539a175: rewrite one of them.
- yara-pastrelli-kamada-b1a76857: M1 soften the claim about ELEMENTS trainers' picture of body change. M2 has "see … sees" repetition.
- andre-nagel-067b96145: M1 "a typed weight as the only number in the app" is unsupported (the app logs workouts and activity levels).
- leolindberg: M1 "Today body progress there would mean a typed weight or photos" is invented: the scan would be the first record in Min side. M2 "a scan record in Min side would carry a randomly generated identifier" is a misstatement. Add an easy out (whoever owns Min side).
- martinmazanec: M1 rewrite the card wording ("second option … on Fitify's own users", "how Fitify judge[s] the scan it offers today"). Ask one question, not two.
- peter-wiwen-nilsson: M1 question "Where in your work does the onboarding … meet the data the app collects?" is abstract: make it concrete.
- beatrice-brestrich-84539a175: M2: add an easy out. The value line is near-identical to Emma Lehner's.
- alexander-schopenhauer-a16502325: M1 "progress is mostly a typed weight" is unsupported → method wording.
- johannes-ma%c3%9fen-649645142: M1 "a progress check rests on a typed weight" is unsupported → method wording.
- martin-seibold-76992615: M1 "progress rests on a typed weight or photos" is unsupported. The question "come into those trainer sessions in your view today" is awkward.
- jenny-lundgren-84026a48: M2 "a call could show it, or point me" → fix the grammar. Remove "From an operations seat".
- josmteixeira: M2 "a call would show the record, or point me" → fix the grammar. "adds a phone record" is odd wording.
- varvaradeeva: M1 "A weight reading … gives no measurement of body change" is illogical. M2 "rollout needs them met" → "only if they are met".
- marjolijnmeijer: M1 "Your work is about helping people lead healthy lives" is generic and unverified: use the training-plans fact as the opener.

## Coordinator review

```
agreement: ✅ agree
top_issue: Basic-Fit M1s state a pain the Account facts contradict (device in every club, results in the app; Never "that Basic-Fit lacks body data"), confirmed by the coordinator against the Basic-Fit bullet.
```

Coordinator's own errors this round, to fix in the same pass: (1) the two random-ID sentences (Lindberg, Hernández) were the coordinator's own edits to break a cross-company twin, and they misstate compliance.md; (2) the writer brief told writers to greet with the profile's first name, overriding the People note "Henk Jan"; LinkedIn slug confirms "Henk Jan"; (3) the Collet / Clément C. identity was resolved by the coordinator (two people: different careers in the raw rows) but the Account facts bullet still flagged it; both stay, no check needed. Rules for the fix round: the pain is about the METHOD (never "the app holds only a typed weight" as a company fact); a company line from Account facts opens every M1; non-buyers get an easy out with its own subject ("or you can point me to …").
