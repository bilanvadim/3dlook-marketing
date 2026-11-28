# Fix round 1 rules (coordinator, 2026-11-28, after opus QC 9/20)

Apply rules 1-12 to EVERY message in your batch, not only the lines named below. QC named examples; the same patterns sit in unnamed sentences too. These rules name targets, not sentences: do not copy their wording into messages.

1. **Pain = the method, never the company.** State what a typed weight, a scale reading or an unmeasured photo cannot show, in general terms. Never describe the company's app, clubs, staff or members as having only a typed weight, only photos, or no body data ("at X progress rests on…", "in the X app it is mostly a typed weight", "body progress today sits outside that data"). Account facts set what each app really holds.
2. **Never criticise people or product.** No line saying or implying that results depend on who runs a check, differ from club to club, sit in trainers' notes, are only as recent as the last visit, stop somewhere, or that the app or platform "has little else" or "leaves no route". No line implying members lapse or type irregularly.
3. **Every Message 1 opens on a company line** taken from that company's Account facts Use item (a fact about the company, its app, its programme or a dated release). A short personal hook may follow it. Never open on the person's CV alone.
4. **Basic-Fit (all 12):** the app already holds each member's training plan and body-composition results from a scan in the club (Account facts). The angle is what a phone scan ADDS between club visits (at home, 80+ body measurements, a 3D model, in the same app), in one neutral sentence at most about the club check; never that data is missing, never the device or its name.
5. **VivaGym (plan branch):** no in-club assessment is published. Never invent assessments, trainer notes, club differences or a scale reading in the app.
6. **GO fit:** the My GOfit assessment is station-based and can be self-guided (Account facts). Never "depends on who runs it", never "only when the member comes in".
7. **Easy outs.** Buyers (founders, CEO, managing director, VD, chairman or owner, CPO, CDO, P1 app owners) get none. Every other person (referral, technical-integration including CTOs and IT heads, training people below the head of training, P2/P3 product owners) gets exactly one, naming a role. The easy-out clause has its own subject ("…, or you can point me to…", or its own sentence). Never "I can show it, or point me to…".
8. **Data handling.** The random identifier lives on 3DLOOK's side: only "each scan uses a randomly generated identifier" or the card's compliance wording; never say a record in the company's system, app or Min side carries a random ID. Ownership: the company OWNS the record (card data-handling target); never "the record stays with X".
9. **Pilot design** (member-app and partnership M2s) always carries its decision part: criteria set before the start, and a wider rollout only if they are met, in your own words for each company. Identical pilot sentences at two companies fail the gate.
10. **People.** Greet "Henk Jan" (henk-jan-thoes-7629356) and "Eloïse" (elo%c3%afse-cilia-6131b3147). Clement Collet and Clément C. are two different people (coordinator checked the raw rows): write both, no identity note. Kine Stensrud: no title in copy, role area only.
11. **No card wording as copy.** Never paste a question target or a Use phrase as a sentence. Phrases QC caught: "judge a new step's effect on onboarding completion", "beyond booking and access", "a second option … on Fitify's own users", "how Fitify judges the scan it offers today", "Web and mobile SDKs and the API are ready/available".
12. **Plain English for non-native readers.** No idioms ("seat", "operating floor", "data that has a shape"), no openers like "Got me thinking", "Had a thought", "This stood out", "Noticed your background", "Wanted to reach out", no "You know…", no comma splices, every sentence has a verb, never presume what the reader thinks or watches.
13. **Message 2 layout:** value sentences first, then the call offer, then the calendar link as the last line. Nothing (legal@, SDK lines) between the call offer and the link. A blank line before the signature "Olena".

Work: edit `messages/_batch-<batch>.md`, re-run `split-messages` until exit 0, then re-read every message you changed. Final report: per person one line (what changed), the split exit code, and anything you could not fix.

**mixed-1 only:** rewrite ALL 25 Message 1s (QC: Basic-Fit pain lines and the openers at both Basic-Fit and SATS), following rules 1-4 and 12. Keep each Message 2 and apply the named M2 fixes.

## QC lines for batch mixed-1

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
