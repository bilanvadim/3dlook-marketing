---
qc_date: 2026-12-17
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-17-us-glp1-post-likers/messages/ (9 sampled pairs + _check.json + _summary-mixed-1.md + _summary-mixed-2.md; all 45 pairs read via _batch-mixed-1.md / _batch-mixed-2.md for campaign-wide patterns)
track: outbound
artifact_type: messages
product: fitxpress
total_score: 9/20
status: failed
scored: against card-messages.md + _profiles-mixed-1.md + _profiles-mixed-2.md only; gate (limits, signature, bans, detector, completeness) taken as fact
coordinator_review: done
---

# QC Report - message-sequencer - us-glp1-post-likers - 2026-12-17

**Artifact:** `workspace/outbound/campaigns/2026-12-17-us-glp1-post-likers/messages/`
**Total: 9/20, failed.** The hard rules hold and mixed-2 (10 people) is close to usable. The failures: three GLP-1 boundary breaches in Message 1 (one implied Virta relationship, two that send body data to advisors or health-plan analytics), and a single Message 2 skeleton across all 35 mixed-1 people. Rubric action is regenerate. Recommended scope: regenerate the 35 mixed-1 Message 2s, and run a fix round on the Message 1s named below. A full rewrite of all 45 is not needed.

D is not capped for the missing `product:` in the split files: `split-messages` writes them (practice since 2026-09-29, same as the 2026-12-15 report).

**Clean (verified across all 45):**
- No "liked", "your like", "saw your" or any tracked-reaction wording. There is no mention of LinkedIn, the list, Nick or earlier messages (grep).
- Own-company likers get no post hook: all 8 at Virta, plus Joonas (StickyHealth). Abbey's Sami Inkinen hook is allowed: she is ex-Virta and now at Salvo.
- No calendar link. Every M2 ends in a soft ask, the page URL is plain, and the boundary line appears once in each M2.
- No invented number, no client name, no drug or maker name, no price.
- The HIPAA line was left out under the shared rule and flagged to Vadim. This is correct handling, because the card contradicts itself (see pipeline notes).
- Strong pairs: matthewleespaulding (M1 question), sergey-oreshko (build-or-buy), lakshmiramamurthy, baileyhawn, pascalhoffmann (M1). In mixed-2 the link sentences vary and the M2s carry real value points.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 2 | 5 |
| B | Factual accuracy | 2 | 5 |
| C | Brand & tone | 1 | 3 |
| D | Format & structure | 2 | 3 |
| E | Output quality | 2 | 4 |

## What was wrong (specific)

### A. Adherence - 2/5
- **M1 with two question marks (rule: "one question, the message's only question mark"):** seanmehra «raises a follow-up question: what do virtual visits see of body changes?», frankovatterott «…: what progress data travels with a program?», gnovacheck «…: what gets measured between visits, and by whom?», rickhudson1 «…: what shows a person progress when the scale stalls?». The gate did not catch these.
- **Pilot design cut down (pack: "whole or not at all"):** seanmehra, dave-appel-8211305, janet-dean-2b595a30 and rickhudson1 give only «a selected (patient) cohort scan at intake and at the scheduled check-ins while a comparable cohort keeps the usual check-in flow». None names the 2-3 measures or the joint review that sets the next scope. This is the gate's «and at the scheduled check…» note: pack text near-verbatim, and incomplete.
- **Soft ask copied from the card example (hypothesis: "own words each time"):** 44 of 45 closings begin «Would a short call…», and 27 are exactly «Would a short call make sense?». The same closing repeats inside one company: Virta ×6, OpenLoop ×3, Salvo ×2.
- **Link sentence (pack: "a sentence around it that differs each time"):** 24 mixed-1 M2s open with the label «The page for GLP-1 programs:» or «The GLP-1 program page:». `_summary-mixed-1` calls the page link "shared by design". Only the boundary line is shared by design.
- **M2 without a value point M1 did not use:**
  - Label plus number only: kimberly «The scale so far is…», pascalhoffmann (same), drdarrenwhite «A number for scale:», jeffglueck «On scale:», amr-deabes «Quick context on scale:», kangbryan «Worth knowing for any product work:», perrybroeseker «One more number from the 3DLOOK side:», marklindroth «Short note, with one fact:».
  - 6 M2s repeat M1's "80+ body measurements" through the prompt's own example sentence «It returns 80+ body measurements, under 45 seconds from the photos to structured results.»: abbey, hazel-levine, brendanoconnor2, tedvickey, gnovacheck, lakshmiramamurthy.
- **First names only:** «Hi Sean K,» (seanmehra), «Hi Dr. Darren,» (drdarrenwhite), «Hi Dr. Ted,» (tedvickey), «Hi Jennifer M.,» (jennifer-roney-mhed).
- **Hook from the profile, not the title (prompt rule 1):** 6 of 8 Virta M1s restate the title («Consultant relations at Virta means…», «Clinical research at Virta depends on…», «Enterprise partnerships at Virta rest on…»). Their profile specifics go unused, see E.

### B. Factual accuracy - 2/5
- **chelseagerman M1 «With FitXpress, Virta's own app, under Virta's brand, runs a guided two-photo scan»:** the present tense says Virta runs FitXpress. This breaks Virta's "Never: claim a 3DLOOK relationship" and the common rule that nothing may imply a prospect uses FitXpress.
- **kimberly-lozowski M1 «Advisors get 80+ body measurements and fat and lean mass estimates beside weight.»:** this sends member body data to employer-side benefits consultants. It breaks the GLP-1 boundary "no question routes body data to employers, HR or health-plan analytics", and it describes the data flow wrongly.
- **suzette-martinez-valentine M1 «Is body composition between visits something Molina Healthcare's population health team looks at for weight programs?»:** this sends body data to health-plan analytics (same boundary). It also presumes Molina oversees weight programs, against Molina's "Never: say Molina covers or runs a weight program".
- **chadaltman M2 «Founder to founder:»:** Hlib is lead gen, not a founder. This is a false sender identity.
- **The 34,000 client fact is made stronger than cleared:**
  - jacob-centra «…34,000 scans in 2025, each as a dated record the care team could open.»
  - orlando-garcia-57b862152 «…with each member seeing dated progress in the app.»
  - Neither claim about how that client works is in the card.
- **The pain is pinned to the company (rule: the pain is about the method, never this company or its staff):**
  - abbey «Between practice visits, nurses review weight.»
  - shaminie «weight typed or sent at a remote check-in is a thin record for that» (calls Virta's research data thin)
  - drdarrenwhite «platforms like ADURO, where weight is often the only body figure»
  - perrybroeseker «Weight is the main signal.»
- **Program-unclear companies treated as running a program:**
  - kathryn-brady «In the obesity management programs CMB Health designs» (Never: assume business)
  - drdarrenwhite «Does weight management support at ADURO include…» (Never: say Aduro runs a weight program)
  - joonasisoininen «what StickyHealth builds for weight programs» (Never: assume a program)
  - The pilot's «keeps the usual check-in flow» in seanmehra, janet-dean and rickhudson1 assumes a running program.
- **MSG-4 line misapplied (the rule applies only "where the company measures body composition in the clinic"):**
  - hazel-levine «In-clinic assessments stay wherever the protocol requires them.»: Virta is virtual-first, and the account facts show no in-clinic assessment.
  - william-steelman M2 «Clinic methods stay wherever your protocol requires them.»: the practice's specialty is unknown.
  - It fits john-barnes and askdrnandi.
- **abbey M2 «Time per record is a nursing concern. It returns… under 45 seconds»:** this presents processing speed as nurse review time. The two are not the same.
- Sourcing: n/a (outbound). Compliance override: the boundary line covers it. The shared rule bars HIPAA wording, and this was flagged to Vadim, so it is not penalized.

### C. Brand & tone - 1/3
- **Presumed-reaction bridges, a hard-bans category the detector missed:**
  - chelseagerman «Partners like to hear about volume.»
  - jennifer-roney-mhed «Coaches ask what other programs found.»
  - shaminie «A research view usually asks who has run this before.»
  - joel-a-jackson «Founders usually ask who else has done this:»
  - ginaluciano «For a product team, proof of use matters.»
  - baileyhawn «Partners tend to ask who has run it at volume.»
  - jacob-centra «Clinical success teams usually hear first…»
  - hema «you have likely seen…»
  - joonasisoininen M1 «you probably care about what data a feature actually returns.»
- **Dangling «It» after a subject that is not the scan:** abbey «Time per record is a nursing concern. It returns…», hazel «Clinician time is scarce, and speed counts. It returns…», tedvickey «Speed matters in a fitness-style flow. It returns…», lakshmi «Latency matters… It returns…». Prompt rule 12 requires the scan as the subject.
- **Double easy out (pointer in the first line and again in the closing):** kimberly, cynthia-brock, pascalhoffmann, melissacarroll.
- **Post hook gives the post a view the topic line does not carry:**
  - amber-witherbee «…keeps one gap in view: between visits, follow-up often rests on weight alone»
  - johanna «…points at a gap in weight programs: a scale shows…»
  - askdrnandi «…points at something a scale cannot show»
  - Five Sami hooks drop "the cost of" from the topic: abbey, perry, sean, franko, john-barnes.

### D. Format & structure - 2/3
- `_summary-mixed-1` angle counts are wrong. It says product 17, retention 1, referral 15. The profiles give product 18, retention 2, technical-integration 2, referral 13.
- `_summary-mixed-1` gives the soft notes as prose, not a number (the gate counts 51).
- The lane is not recorded per file: jacob-centra says «Angle: retention» but is written in the referral lane.
- Paragraphing, signature and file structure follow the template (gate exit 0).

### E. Output quality - 2/4
- **The Virta 8 read as one template.**
  - M1: the sentences differ, but 6 of 8 share one skeleton: [their function] at Virta means X, then the product line, then the question.
  - M1: none uses the profile, though each profile has something specific:
    - Kimberly: ex-Castlight alliances
    - Hazel: ex-Calibrate APRN
    - Brendan: health plan and PBM partnerships
    - Jennifer: GLP-1 coaching program manager at Wisdo
    - Mark: "GLP-1 off-ramp" headline
    - Cynthia: ex-Sword
  - M2: every one has the same shape: bridge or label plus number, pointer, label plus link, boundary line, «Would a short call make sense?» (6/8).
  - Hazel and Brendan share a whole M2 sentence. A forwarded M2 reads as a mail merge.
- **perrybroeseker (P1, the only route-in at a core account):** the pair is written to a clinical owner. «How does Form Health's care team see body changes between visits today?» does not touch employer sales, and M2 has no value point.
- **kangbryan:** Yōnggi is a ceramics brand (his bio). «Is body progress something you build at Yōnggi…» is a misfit. It is flagged in the summary. Vadim's call.
- **The 112,100 line goes to people who are not CEO, founder or sponsor** (the card limits it to those): joonasisoininen, kimberly, pascalhoffmann, amr-deabes, perrybroeseker, marklindroth.
- **Watch:** «One weight-management platform ran 34,000 scans» is sent to direct weight-management competitors: chelseagerman and jennifer at Virta, and orlando at eMed. The pack clears the sentence, but the common rule says nothing may imply that a competitor of theirs uses FitXpress.

## Card-wording soft notes: verdict
- **«and at the scheduled check…» ×4 (sean, dave, janet, rick):** this is a real leak. The pilot is copied from the pack and cut short, and at 3 program-unclear companies it assumes a program. The leak itself is low-visibility because the four are at four different companies. The truncation and the assumed program are the defects.
- **«stay wherever the protocol requires…» ×3, plus william in "your protocol" form:** the 2026-12-15 report treated this as licensed MSG-4 wording. It is fine for john-barnes and askdrnandi. It is misapplied for hazel (virtual) and william (unknown practice).
- **Leaks the gate did not flag:**
  - «Would a short call make sense?», the hypothesis example, ×27
  - the prompt's example speed sentence ×8
  - chelseagerman «progress they can see in dated form», from a pain bullet
  - shaminie «weight typed or sent at a remote check-in», from a pain bullet
  - abbey «Time per record», from the pilot measures

## Top 3 issues (priority for improver)

1. **Three boundary breaches in M1:** chelseagerman implies Virta runs FitXpress. kimberly-lozowski sends body data to benefits advisors. suzette sends it to Molina's population health team. Fix these before anything is sent.
2. **mixed-1 M2 is one skeleton for 35 people:**
   - a label or presumed-reaction bridge, then a number
   - «The page for GLP-1 programs:»
   - «Would a short call make sense?»
   - no value point that M1 did not use
   - It reads as a mail merge at Virta, OpenLoop and Salvo.
3. **M1 rule slips the gate missed:**
   - two question marks (4 people)
   - pilot cut short and assuming a program (4)
   - non-first-name greetings (4)
   - pain pinned to the company (4)
   - unclear-program companies presumed to run one (kathryn, darren, joonas)

## Pipeline, not the writer
- `outbound_pack.py profiles` emits «first name: Sean K / Dr. Darren / Dr. Ted / Jennifer M.». Strip titles and initials at the source.
- Gate gaps:
  - more than one «?» in M1
  - labels before the link («The page for GLP-1 programs:»)
  - the soft-ask example copied verbatim across companies
  - the prompt's own example sentence used as copy
- The card contradicts itself on compliance. The shared rules say no HIPAA in cold copy unless a line is allowed by name. The Compliance section says the sequencer puts one line in M1 or M2. Vadim should pick one for US GLP-1.
- The prompt's rule 12 example «It returns 80+ body measurements, under 45 seconds…» is being used as copy (8 messages). Mark it as illustration only, or move it out of the prompt.

## Coordinator review

agreement: ✅ agree
top_issue: one M2 skeleton for 35 people plus three M1 boundary breaches (Virta implied customer; body data to advisors and plan analytics).

Applied 2026-12-17: mixed-1 regenerated by a fresh sequencer with this report as rules; mixed-2 fix round on the named people. Pipeline: `greet_name()` in profiles («greet as»), hard gate on titles or initials in the greeting and on 2+ question marks in M1 (campaigns from 2026-12-17). Compliance contradiction: the shared rule I wrote on 12-17 (no HIPAA in cold copy) wrongly generalized EU/LatAm; every US health campaign since 2026-09-29 carried the US / health line (employer obesity 193/367, obesity medicine 83/112), so `rules/common.md` now requires it for US health and keeps the ban elsewhere. Bryan K. (Yōnggi, ceramics) out. Not done: gate on labels before the link and on the soft-ask example (soft notes already exist).
