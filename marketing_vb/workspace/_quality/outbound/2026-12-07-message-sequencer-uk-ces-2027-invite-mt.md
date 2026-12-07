---
qc_date: 2026-12-07
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-07-uk-ces-2027-invite-mt/messages/_batch-all.md
track: outbound
artifact_type: messages
product: mobile_tailor
total_score: 12/20
status: marginal
scored: 17 of 17 pairs (34 messages) + app-text.md, 6 companies
coordinator_review:
  agreement: agree
  top_issue: "CES context missing in 8 of 17 pairs and booth/call lines not separable for Jan 8+ sends; fix round sent to the same writer (one M2 per person, standalone call sentence)."
---

# QC Report - message-sequencer - uk-ces-2027-invite-mt - 2026-12-07

**Artifact:** `workspace/outbound/campaigns/2026-12-07-uk-ces-2027-invite-mt/messages/_batch-all.md` (+ `app-text.md`, `_summary-all.md`, `_grid-all.md`)
**Total: 12/20, marginal.** The writer does not need to regenerate. The copy is clean on numbers, names and the health boundary. It needs a targeted fix round: 8 pairs never mention CES, 1 Message 2 has no booth, and no booth line can be deleted cleanly.

Scoring basis: scored against `card-messages.md` (Rules + `#### Account facts`) and `_profiles-all.md`. I took the gate results (limits, signature, bans, detector, completeness: 0 hard, 7 soft) as fact. D is not capped for the missing `product:` in split files. `split-messages` writes those files, and that is how this has been scored since 2026-09-29.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 2 | 5 |
| B | Factual accuracy | 4 | 5 |
| C | Brand & tone | 2 | 3 |
| D | Format & structure | 2 | 3 |
| E | Output quality | 2 | 4 |

## What was wrong (specific)

### A. Adherence - 2/5
- **8 of 17 Message 1s are missing the CES 2027 context.** Rule M1 part (1) requires "...and that it exhibits at CES 2027". The 8 are phoebe-tan-b6a3166, andrea-ferrone-phd-23b30230, brianchesser, eric-robert-77b363a8, nomansufi, amish-raza-980a6931b, hassan-khawaja-85bb38307 and ji-soo-yoon-0395034. Their Message 2s don't say "CES" either; only anyacheng's M2 does ("During CES"). So for these 8 people the word CES never appears in the pair. CES is the only "how she found them" the rules allow, so these M1s give no reason why a CEO is writing. Each has 150+ characters of headroom (362-449/600).
- **simon-sang-kim M2 has no booth invitation.** It reads "If someone else leads this, point me to them. Or take a 15-minute call:". The angle and the M2 rule require the booth line in every M2. The grid records this as a choice ("call only, no booth line mention of theirs"). It looks like a mix-up between "shared pavilion booths are never named" (Comfo's 63312) and our own 55630. wonsuplee at the same company got the booth. Count: 16 of 17 M2s carry it.
- **nomansufi M1 has no who-she-is clause, and 3DLOOK is not named anywhere in it.** It opens "Caught my eye: Bromely Sports makes custom uniforms...". This breaks the First-contact rule.
- **No booth line can be deleted cleanly.** The rules say the booth line comes out of every M2 sent on or after Jan 8, and out of the call-only M2 for Jan 6-9 acceptors, and that "the message must still read whole with the call and the link". 0 of 16 pass:
  - 6 put booth and call in one sentence: melissa-slavick, tonychahine, andrea-ferrone-phd-23b30230, qasim-malik-593083aa, wonsuplee, ji-soo-yoon-0395034.
  - 10 leave a call sentence that depends on the booth line ("Or take…", "also works", "is also fine", "is the other option", "If a call suits you better"): anyacheng, phoebe-tan-b6a3166, jacek-rudnicki-41819590, steve-quintin, brianchesser, eric-robert-77b363a8, nomansufi, amish-raza-980a6931b, hassan-khawaja-85bb38307, 崇康-赵-b91670a0.
  - The card's "a 15-minute call as the alternative" partly invites this, but the removal requirement is explicit.
- **Minor:**
  - qasim-malik-593083aa M1 says "Bromely Sports is at CES 2027 too". "Too" announces 3DLOOK at CES, which the M1 rule holds back for Message 2.
  - amish-raza-980a6931b is in the partnerships lane, but his M2 uses the retention line and the web flow. The lane value is API, 3D model and the scale line.
  - steve-quintin M1 asks "How often do size exchanges come up in the business today?". That leaves Myant's question target, which is how a wearer's size is chosen.

### B. Factual accuracy - 4/5
- **Clean:**
  - Numbers: only 2 photos, 80+, "3DLOOK has worked with 100+ clients", and "112,100 scans in 2025 across all 3DLOOK customers" as its own sentence. "4 legacy … 5+ years" appears only in M2 and is not tied to an industry. The speed sentence is in the correct form (phoebe-tan, wonsuplee, ji-soo-yoon), and the repeatability sentence is verbatim from §1.2 (eric-robert).
  - Names: no client, competitor, partner or former employer is named, and no shared-pavilion booth number appears.
  - Boundaries: Myant and Bromely stay inside the health boundary (no sensor or reading link). BYTESIZE has no footwear. Nuvatech gets no size-label pain and no comparison. Comfo gets no scanner comparison and no counts.
- **Company claims beyond Account facts:**
  - amish-raza-980a6931b M1: «Clubs send a list of sizes with a team order». Neither the Bromely bullet nor the angle table gives this way of collecting sizes. The facts only say sizes are collected player by player for each order and that customization includes sizes. This is the "how Bromely's sizes arrive" problem.
  - nomansufi M1: «sizes reach you by chart or sample set». This takes the angle-table method pain and states it as Bromely's own intake. The Account facts round did not confirm chart or sample set for Bromely. qasim-malik's «Sizes come from a chart or a sample set» has the same source but reads as a general method, so it is acceptable.
  - jacek-rudnicki-41819590 M1: «The size behind a swap often began as a number typed at sign-up». The facts give no frequency, so "often" is unsupported.
- **Watch (close to "3DLOOK picks the size"):**
  - jacek-rudnicki M1: «Mobile Tailor replaces that number with 2 photos».
  - tonychahine M2: «A measured size before the set ships is what the scan is for.»
- **Watch, not counted:** Myant's Never list includes "shipping", in the shop-page context. tonychahine says «before a set ships» and eric-robert says «ships in the size». Both use the verb and don't touch the shop's shipping terms.
- No compliance line is required (MT apparel ICP).

### C. Brand & tone - 2/3
- The rules ask for plain English for ESL readers (Pakistan, Korea, HK). Three lines miss:
  - 崇康-赵-b91670a0 M1: «body data may already be on your mind». This is both an idiom and a presumed reaction.
  - amish-raza M2: «A measuring step is easier to offer when it lasts:».
  - steve-quintin M2: «Staying power counts for a business like Myant.». It is a non sequitur, followed by the fragment «4 legacy Mobile Tailor customers with 5+ years of retention.».
- eric-robert-77b363a8 M1: «Running operations and smart integration at Myant means each SKIIN Garment set ships in the size the buyer picked from a chart.». The logic fails in the opening line, since his role does not "mean" that.
- hassan-khawaja M1: «As CEO of 3DLOOK, I looked at Bromely Sports and its export orders.». It reads as if she researched their orders, and it explains how she found them through something other than CES.
- Low: three-part procedural lists in melissa-slavick M2, andrea-ferrone M2 and simon-sang-kim M2, and «chosen, made or shipped» in app-text.

### D. Format & structure - 2/3
- The batch format, the hook/proof lines, the summary, the grid and the app text are all present.
- `_summary-all.md`:
  - It says "leadership 6". The real count is 7 (anyacheng, phoebe-tan, tonychahine, steve-quintin, qasim-malik, wonsuplee, 崇康-赵), so the lanes add up to 16, not 17.
  - It says "soft notes: a few"; the prompt asks for a number (7).
  - "Flagged for Vadim" leaves out Simon's call-only M2 and the 8 pairs without CES.
- `_grid-all.md` claims "No shared cell inside a company". That is false: the 100+ clients line sits in two Taelor M2 cells (anyacheng, jacek-rudnicki) and two Bromely M2 cells (qasim-malik, hassan-khawaja), and the brianchesser and eric-robert question cells say the same thing.

### E. Output quality - 2/4
- **What works:**
  - Myant hooks are built for each person: honoree, Textile Computing, integration work, production background, operations.
  - brianchesser M2 (one record per wearer through the API) and andrea-ferrone M2 (web flow, RTPV, scan link, SDKs) fit both lane and person.
  - Comfo and Nuvatech partner framing stays inside very narrow Account facts.
  - The booth wording varies, and no two M2s at one company open the same way.
- **Same-company frames.** Vadim's decision 9 allows repeats where they fit each person. These still read as one template when forwarded:
  - **Bromely** (4 people, ~15-person company):
    - The product sentence is near-identical in 3 of them (qasim-malik, nomansufi, amish-raza: "player takes 2 photos on their (own) phone … Bromely gets 80+ body measurements and a 3D model per player").
    - The pain is near-identical for qasim and nomansufi ("chart or a sample set … a remake").
    - The questions overlap: qasim «How are sizes collected for a team order today?» and amish «What do clubs send you today when they place a team order?».
    - qasim and hassan both get the 100+ line in M2.
  - **Myant** (5 people):
    - The same pain in all 5 (soft tape + chart → exchange) is fine.
    - steve-quintin and andrea-ferrone share a near-identical product sentence ("adds (one) step on the wearer's phone: 2 photos, then 80+ … for Myant's own size table").
    - brianchesser and eric-robert get the same argument (sizes known before production) and the same question: «How is the size range for a knitting run planned today?» against «How does production plan the mix of sizes per batch today?».
    - «I'm the CEO of 3DLOOK.» appears in 3 Myant M1s (tonychahine, andrea, brian).
  - **Taelor** (4 people):
    - The two co-founders get the same question: anyacheng «How are a new member's sizes set before that first box today?» and phoebe-tan «How does a member's first box get its sizes today?».
    - The "typed at sign-up" pain appears in 3 of 4.
    - Two M2s use 100+.
  - **Comfo** (2 people): «a client's own users rarely come to a scanner» appears word for word in both M1s.
- **Persona fit:** melissa-slavick M2 opens «A practical detail for your stylists:» and then describes how the member stands the phone. That follows the lane, but stylists act on what comes back, not on the capture pose.
- **app-text.md:**
  - It works as a slot text that follows decision 3.
  - The voice is a risk. It is written as Katerina ("I'm Katerina"), but its header says "Sent by whoever runs the CES app", and decision 3 assigns that to Asel (E6). If it goes out from another person's app account, the voice is wrong.
  - It copies the angle sentence «before a garment is chosen, made or shipped».

## Top 3 issues (priority for improver)

1. **CES missing.** It is absent from both messages for 8 of 17 people. nomansufi's M1 also never names 3DLOOK. Prompt gap: the sequencer does not check M1 part (1) "exhibits at CES 2027", and the gate does not check it either.
2. **Booth line.** simon-sang-kim's M2 has none, and none of the 16 booth lines can be deleted cleanly for Jan 8+ sends and Jan 6-9 acceptors. Prompt/card gap: "call as the alternative" pulls the writer toward «Or…» / «also works».
3. **Bromely.** amish-raza's size-intake claim is invented, and 3 of 4 Bromely pairs share the product sentence. Two other same-company pairs ask the same question: brianchesser/eric-robert and anyacheng/phoebe-tan.

## Fix list (person id → sentence → what must change)

QC gives no replacement wording. Rerun `split-messages` after the fixes.

1. **phoebe-tan-b6a3166 M1:** add that Taelor exhibits at CES 2027. There is no CES anywhere in the pair.
2. **andrea-ferrone-phd-23b30230 M1:** add Myant at CES 2027, either as exhibiting or as the SKIIN 2 honoree.
3. **brianchesser M1:** add Myant at CES 2027.
4. **eric-robert-77b363a8 M1:** add Myant at CES 2027. Rewrite «Running operations and smart integration at Myant means each SKIIN Garment set ships in the size the buyer picked from a chart.» so his role does not "mean" the shipping fact.
5. **nomansufi M1:**
   - Add the who-she-is clause (CEO of 3DLOOK) and Bromely at CES 2027.
   - Restate «sizes reach you by chart or sample set» either as a general method or in the Account-facts version (sizes collected player by player for each order).
6. **amish-raza-980a6931b M1:**
   - Add Bromely at CES 2027.
   - Remove «Clubs send a list of sizes with a team order» as a Bromely fact.
   - Make the question «What do clubs send you today when they place a team order?» differ from qasim-malik's.
7. **hassan-khawaja-85bb38307 M1:** replace «I looked at Bromely Sports and its export orders» with the CES 2027 context.
8. **ji-soo-yoon-0395034 M1:** add that BYTESIZE exhibits at CES 2027, with no booth number (shared booth).
9. **simon-sang-kim M2:** add the booth line before the call: booth 55630 at the Venetian Expo, January 6 to 9, try a scan on a phone. Keep the easy out.
10. **All 16 booth-carrying M2s:** make the call sentence stand on its own once the booth line is deleted. That means no leading «Or» and no «also works», «is also fine», «is the other option» or «If a call suits you better».
    - Split the fused booth+call sentences in melissa-slavick, tonychahine, andrea-ferrone-phd-23b30230, qasim-malik-593083aa, wonsuplee and ji-soo-yoon-0395034.
    - Alternatively, provide a call-only M2 per person for Jan 8+ sends and Jan 6-9 acceptors. The coordinator chooses which.
11. **Bromely, de-template:**
    - Vary the product sentence in two of qasim-malik-593083aa, nomansufi and amish-raza-980a6931b.
    - Move one of the two 100+ M2s (qasim-malik or hassan-khawaja) to a different allowed value.
12. **eric-robert-77b363a8 M1 question:** «How does production plan the mix of sizes per batch today?» duplicates brianchesser's «How is the size range for a knitting run planned today?». It needs a question from Eric's operations and smart-integration side.
13. **anyacheng / phoebe-tan-b6a3166 M1 questions:** «How are a new member's sizes set before that first box today?» and «How does a member's first box get its sizes today?» are the same question. Change one; Phoebe's circular-model hook supports a question from the swap side.
14. **wonsuplee / simon-sang-kim M1:** «a client's own users rarely come to a scanner» appears in both. Reword one.
15. **崇康-赵-b91670a0 M1:** «With your fashion tech and textile R&D background, body data may already be on your mind.» is a presumed reaction and an idiom. Use a fact line or drop it.
16. **steve-quintin M2 and amish-raza-980a6931b M2:**
    - steve-quintin: «Staying power counts for a business like Myant. 4 legacy Mobile Tailor customers with 5+ years of retention.» is a vague lead followed by a fragment.
    - amish-raza: «A measuring step is easier to offer when it lasts:» is too abstract for an ESL reader.
17. **jacek-rudnicki-41819590 M1:**
    - Drop «often» in «The size behind a swap often began as a number typed at sign-up».
    - «Mobile Tailor replaces that number» edges toward 3DLOOK setting the size. tonychahine M2 «A measured size before the set ships is what the scan is for.» has the same problem.
18. **qasim-malik-593083aa M1:** «Bromely Sports is at CES 2027 too.» Drop «too»; 3DLOOK at CES belongs in M2.
19. **app-text.md:**
    - Confirm it goes out from Katerina's own CES app account. If another person sends it from their own account, the first person has to change.
    - Reword the copied angle sentence «before a garment is chosen, made or shipped».
20. **_summary-all.md and _grid-all.md:**
    - In the summary, set leadership to 7 and soft notes to 7, and add Simon's booth and the CES round to "Flagged for Vadim".
    - In the grid, drop the «No shared cell inside a company» claim or make it true.

**Score: 12/20 (marginal). A 2 · B 4 · C 2 · D 2 · E 2.**

## Coordinator review

(filled in by Claude in chat after the auto-QC)
