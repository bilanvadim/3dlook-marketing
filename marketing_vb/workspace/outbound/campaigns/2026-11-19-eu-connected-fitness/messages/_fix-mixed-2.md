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

**Coordinator edits already in your batch:** company-specific DPA sentences at Gualix, Chamizo, Hernández and the Lifesum criteria sentence at Tsomaia. Hernández's random-ID wording was the coordinator's edit and is wrong (rule 8): fix it.

## QC lines for batch mixed-2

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
