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

**Coordinator edits already in your batch (keep them):** CEOs Niklas Johansson, Martin Seibold, Johannes Maßen, Magnus Wilhelmsson have no easy out now; "including fitness teams" removed; six "A call would…, or point me" lines got "or you can". Leo Lindberg M2: the Min side random-ID sentence was the coordinator's edit and is wrong (rule 8): fix it.

## QC lines for batch mixed-3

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
