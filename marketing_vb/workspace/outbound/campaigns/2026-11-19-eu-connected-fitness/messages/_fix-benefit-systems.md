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

**Coordinator edits already in your batch (keep them):** the "112,100 scans … customers" fragments were removed at Wójciński, Sondej, Zulpo; Cybulski's easy out got "or you can".

## QC lines for batch benefit-systems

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
