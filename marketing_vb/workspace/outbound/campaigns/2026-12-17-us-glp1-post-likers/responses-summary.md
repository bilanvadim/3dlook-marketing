# Responses Summary — 2026-12-17-us-glp1-post-likers (as of 2026-12-29)

## Counts
- Total responses: 5
- Interested: 2 (40%) ← **передать сейлзам**
- Maybe-later: 0
- Referrals: 0
- Decline: 0
- Negative: 0
- Questions: 2 (требуют личного ответа Вадима на часть пунктов, драфты подготовлены)
- OOO: 0
- Other/unclear: 1

## Interested — for sales handoff

### Joonas Soininen — Head of Product and Growth — StickyHealth
- Replied to: Message 1
- Their message: «Hey sounds interesting let's chat after the holidays»
- Extracted intent: wants a 20-minute call once the holidays are over, no fixed date yet
- Suggested next step: Hlib confirms timing, hands the call to a colleague on sales (Hlib does not run demos per Vadim, 2026-12-26)
- Full thread: `messages/joonasisoininen.md` + response in CSV
- Draft ready in `responses-classified.csv` (`suggested_reply_draft`), no CHECK flags

### Orlando Garcia — Client Success & Business Growth Manager — eMed
- Replied to: Message 1
- Their message: «Looks interesting. How about next week?»
- Extracted intent: wants a call next week to discuss how eMed's partner/employer programs could track body changes between check-ins; no specific day/time given, no colleague named for the hand-off yet
- Suggested next step: Hlib confirms a day next week, hands the call to a colleague on sales (same hlib-calendar rule as Joonas)
- Full thread: `messages/orlando-garcia-57b862152.md` + response in CSV
- Draft ready in `responses-classified.csv` (`suggested_reply_draft`), no CHECK flags

## Questions — Vadim needs to reply personally (or confirm the draft)

### Johanna Whetzel — Co-Founder/CEO — Biomarker Health
- Question: «Could you send a sample report and any scientific validation comparing your fat and lean mass measurements with DXA? I'd also like to understand how the technology integrates into an existing patient portal and how patient photos are stored and protected.»
- Four-part ask: sample report, DXA validation data, portal integration, photo storage/protection.
- Suggested draft answer (Hlib, edit to taste):
> [CHECK: confirm there is an actual sample report to send, the kit only has the 2-page overview PDF] Hi Johanna, thanks for the detail. We have not independently validated FitXpress against DXA, and it is not equivalent to DXA or BIA when a protocol requires those methods; methodology is available under NDA. Integration is via iOS/Android SDKs, a React SDK and a REST API into your patient portal. Photos are deleted after processing or within 30 days, encrypted in transit and at rest. I can send our overview and set up a short call to walk through a sample report. Hlib
- Flag: no confirmed "sample report" asset exists in the reply kit (only the 2-pager overview PDF) — Vadim should confirm what, if anything, gets sent before Hlib sends this.

### Shaminie Athinarayanan, PhD — Director of Clinical Research — Virta Health
- Question: «Is FitXpress validated against bioimpedence scale or DEXA? You have any papers or data on that? For any prospective study, we need to use validated methodology.»
- Suggested draft answer (Hlib, edit to taste):
> Hi Shaminie, thanks for asking. FitXpress has not been independently validated against DXA or bioimpedance; it is not equivalent to those methods when a study protocol requires them. Detailed methodology, including sample size and measurement-level results, is available under NDA. For most evaluated measurements, repeated scans showed typical scan-to-scan differences of less than 1 cm. Happy to share what we have and discuss whether it fits your protocol on a short call. Hlib
- No CHECK flag — draft stays inside approved accuracy-formulations wording (no equivalence claim, NDA line, approved repeatability formulation).
- Context: clinical research buyer, rigor-gated — this one may not move forward without a formal validation study; flagging for Vadim's awareness, not just a reply-and-move-on.

## Other/unclear

### Kim Hunter — COO — Ginger Lily Medspa
- Their message: «Yes» (to a two-part opener: does Ginger Lily Medspa offer weight care, and how do clients see progress today)
- Too thin to classify as interested per the "no explicit call ask" rule. Could mean "yes we offer weight care" without any signal on next steps.
- No draft generated (category is other/unclear, drafts are empty per the reply kit table). Needs a human clarifying question before any outreach continues; not flagged in Closely for auto-send.

## Negative responses — pattern check

None in this batch. Nothing to flag.

## Recommendations

- Joonas and Orlando (both interested) are ready to route to sales once Hlib confirms a call window with each (post-holidays for Joonas, next week for Orlando). Neither draft names a specific colleague yet — Hlib or Vadim should pick who takes the hand-off before sending.
- Both question-repliers are clinically/scientifically minded (CEO of a weight-management practice building fitness partnerships, and a PhD running outcomes research at Virta Health) — both want DXA/BIA validation data or papers. This is now 2 of 5 responses on this campaign asking the same unanswered question; if GLP-1 post-liker campaigns keep surfacing this, worth asking Vadim whether an NDA-gated technical packet (methodology summary) is worth assembling once, rather than redrafting the same NDA line reply by reply.
- Kim Hunter's one-word reply needs a human decision before Hlib sends anything; recommend a short clarifying DM rather than treating it as a dead end.
