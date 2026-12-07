---
qc_date: 2026-12-07
agent: hypothesis-generator
artifact: workspace/outbound/campaigns/2026-12-07-uk-ces-2027-invite-fx/hypothesis.md
track: outbound
artifact_type: hypothesis
total_score: 16/20
status: good
coordinator_review: done
---

# QC Report: hypothesis-generator, 2026-12-07 (CES 2027 invite, FitXpress, katerina, geo: any)

**Total: 16/20** (good). Approve after fixes. IN/OUT calls reasoned, counts check out (23 IN, 44 export people, 18 companies with people, 5 gaps). Every product number from proof-points.md. Camera-partner rules contradict themselves; Resmed's default IN runs against the file's own anti-case.

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 4 | 5 |
| C | Brand & tone | 2 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

## Findings
- A: icp-detail §8 titles (Product Manager, Digital Experience Manager, Fitness Program Director) missing from the parsed titles block without a departure line (same defect 11-19, 11-22). `use_case: fx-digital-fitness` feeds the card for 7 care/health platforms (OPH, SickGPT, Resmed, JODY, maihub, RealWorks, Signsbeat) that it does not cover; l.384 still claims it covers every claim.
- B: angle table is a valid pain source (l.299) but several angles state unsourced how a prospect's product works: HUMANICS l.280, IMOTEK l.279, maihub l.270, RealWorks l.271, OneStep l.276. l.66/l.77 «every exhibitor with its own booth / paid for a booth» wrong: LightWeight, HUMANICS, MORPHEUS share 50423 (pavilion), Resmed is not an exhibitor. l.65 «Health area of Halls A to D» vs l.295/298 «Digital Health area».
- C: corrective negations in card text: l.302 «(live, not this campaign's angle)», l.201 «Partner, not buyer», l.81. Resmed angle (neck size + BMI for sleep questionnaires, l.275, l.217) is STOP-Bang screening in substance, against anti-case l.328.
- E: camera-partner credible for ~2 of 6 (OneStep, IMOTEK); l.294 «pain about the method in use» vs l.305 «never imply they lack something». DRESIO sells to insurers and employers (FX's own segments): channel or competitor. OneStep and DRESIO outside the health boundary at l.306. Resmed: medical-device maker, intake step unverified, first likely reply («how accurate is neck?») has no permitted answer. M1 800 above every MSG-3 bucket (data stops at 549; 450-549 lowest replies 3/140), ESL readers. Timing: 2-day M2 delay tight for mid-December M1s; «some days later» in Rules vs 2 days in OQ4; Jan 5 stop and Jan 8 removal have no owner; accepts on Jan 6-9 get nothing. banned_terms is word-bounded, does not over-ban, but misses «screening». l.94 research-lab routing ambiguous (ALICE Pro R&D lab head, maihub 연구소장).

## Top 3 issues
1. camera-partner: resolve the l.294/l.299 vs l.305 conflict; Account facts must confirm no body-dimension capture before any camera-partner M1 (HUMANICS, AISION, DRESIO, IMOTEK); bring OneStep and DRESIO under the health boundary.
2. Resmed: hold or OUT until OQ7 is answered, or an angle without the sleep-questionnaire neck/BMI pain; add «screening» to banned_terms.
3. Operations and length: M1 cap ~650-700; owner and date for the Jan 5 stop and Jan 8 removal; call-only path for Jan 6-9 accepts; longer M2 delay for mid-December M1s; fix l.66/l.77, 50423 pavilion, l.302 corrective, l.94 routing, declare dropped §8 titles.

## Coordinator review
agreement: ✅ agree
top_issue: the camera-partner lane tells writers to name a method pain and also never to imply a lack, on angles that state unsourced what the prospect's product cannot do; fixed by the same agent before Vadim's checkpoint, with Resmed moved to hold and the M1 cap lowered.
