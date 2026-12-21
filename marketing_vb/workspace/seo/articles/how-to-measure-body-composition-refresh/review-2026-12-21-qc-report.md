---
qc_date: 2026-12-21
agent: external colleague pipeline (Asselya, run outside this repo; author prompt not available)
artifact: /tmp/claude-1006/s/336443145335/scratchpad/bct-v2.md (snapshot of Google Doc tab "Version 2")
track: seo
artifact_type: seo-final
total_score: 14/20
status: marginal
coordinator_review: pending
---

# QC Report: how-to-measure-body-composition refresh, Version 2 (2026-12-21)

**Artifact:** `/tmp/claude-1006/s/336443145335/scratchpad/bct-v2.md`. Line numbers (l.NN) refer to this snapshot.
**Total: 14/20, marginal.** The content is good and does not need regenerating. One fix pass of about 30-40 minutes takes it to 17-18. Most of that time goes on placing the 8 source links and the serial-comma pass. B is capped at 3 by the hard rule "no external source link in the whole text".

The frontmatter cap was not applied, as the caller asked. I did not re-check the lint, the AI-tells detector, the live internal links or the external originals.
Inputs: the Doc snapshot, the Publish pack, Outline & Instructions, docs/quality-rubric.md, CLAUDE.md, about-me.md, audience.md, accuracy-formulations.md, compliance.md, proof-points.md, tech-spec.md, roadmap.md, terminology-guardrails.md, editorial-guardrails.md, editorial-rewrites.md, blog-style-guide.md, hard-bans-card.md and content-plan.md (Hub 9 and Hub 6). Siblings compared: ai-body-scanning-for-fitness-refresh/final.md, body-scanning-technology-for-weight-loss-refresh/review-2026-12-18-version2-snapshot.md, glp-1-muscle-loss-fitness-apps (published-live-2026-11-06), top-7 GLP-1 tools (published-live), bariatric-hub-refresh, body-fat-percentage-merge-refresh.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 3 (hard cap) | 5 |
| C | Brand & tone | 2 | 3 |
| D | Format & structure | 2 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence: 4/5
- The plan is followed closely. All 16 planned sections are present, and the Hub 9 block sits in the first 30%. The DXA, BIA, smart-scale and body fat % pages each get one link. The page has no accuracy figure, no body fat figure, and no competitor or scale brand (Bod Pod is named once, as allowed). The scope note and the boundary section are there, and links go up, sideways, down and to the trust page.
- Kuriyan 2018 is listed under "Sources used in the article", but the text never names it. The unattributed BIA and densitometry claims (l.36-37, l.42-43) probably come from it.
- The judgment checklist says "anchors_sources: descriptive in-sentence anchors". The body has no external anchors at all. Scored under B, so A loses no extra point.

### B. Factual accuracy: 3/5 (hard cap)
- Every FitXpress figure matches proof-points.md: two photos, 80+ body measurements, under 45 seconds, and the outputs. No accuracy figure is used, which is correct for Hub 9. The page has no invented clients, numbers or prices.
- **Sourcing:** 8 named outside sources and 0 external links. The sources are good and neutral: Nutrients, the ISSN position stand, NICE NG246 and a NICE news item, a DTIC report, National Academies, Frontiers in Medicine and the J Endocr Soc abstract. None of them is linked, which breaks terminology-guardrails §1.2-1.3 and about-me "Neutral authority ... with links". The siblings of 12-10 and 12-18 link every source inline.
- l.83 "each scan adds to the same record for scan-to-scan comparison". This contradicts compliance.md §4: 3DLOOK does not track individuals, and progress data is not stored as a person-level record.
- l.11 "Every method described here produces estimates." This contradicts terminology §2.13 and the article's own l.50: circumferences are body measurements, not estimates.
- l.75-84: the GLP-1 section argues for tracking lean mass. The FitXpress section then lists lean mass among its outputs, with no limit sentence. Canon says the scan cannot show the muscle share of the loss (live glp-1-muscle-loss page: "A scan's lean mass estimate cannot show what share of a member's loss was muscle"; roadmap.md l.22: no composition figures until the lab report).
- Wording drifts: the timing at l.82, the equivalence sentence at l.87, and the narrower "do not replace DXA where a protocol requires it" at l.98.

### C. Brand & tone: 2/3
- The voice is right: the reframe is written as a statement, limits are stated, actors are named, US spelling is used, and the text has no banned words, em dashes or "positioned as".
- **Serial comma:** 0 of about 29 three-item lists in the prose use it (editorial-rewrites §6, "Serial comma, always"). The 12-18 Version 2 had it, so this may be a pipeline change. Worth asking.
- **"so" introducing a consequence** appears 3 times (terminology §2.9): l.32, l.72 and l.94.
- **Sentences about the page** appear 3 times (terminology §2.4, editorial-rewrites §3): l.10 "Two closing sections look at…", l.60 "The table lists…", and l.74 "…summarized in the last column of the table above."

### D. Format & structure: 2/3
- The meta is within limits: title 55 characters, description 152. The H1 M1 case is documented. The H2s are plain, the FAQ has 5 questions for the schema, and the disclaimer is present.
- The publish pack contradicts itself or the text in four places:
  - **Word counts:** the outline says target 2,300, final 2,540, band 1,955-2,645. The pack says target 2,450, actual 2,804, band 2,082-2,817.
  - **Author:** the name is spelled "Assel" in one place and "Asselya" in the other. The pack also changes the byline from the live Oleksii Kaplanskyi to Asselya without listing it as a decision.
  - **AEO prompt:** Open item 4 says the prompt is answered in "How to measure body composition over time". FAQ 5 answers it.
  - **Sources:** the checklist claims in-sentence source anchors, and Kuriyan is listed but not cited.

### E. Output quality: 3/4
- The page has real value: a clean methods hub, a table without an accuracy column, honest limits by method, and concrete STEP 1 data. It reads like an editor wrote it.
- **Refrains:** the sentence pair "same way each time" and "repeat closely enough" appears at l.20, l.72 and l.90. The list of 3D outputs appears 6 times (l.19, 57, 68, 82, 98, 100). About 10 link-only sentences share the shape "X is covered in [link]".
- **l.57** adds nothing over l.56 and l.82. It also says change can be followed "from one remote check-in", but change needs two scans, and booth scans are not remote.
- **FAQ 4** pastes l.39 ("separate fat, lean tissue and bone by region"). Its question and first sentence ("They are different methods.") match the live ai-body-scanning-for-fitness FAQ.

## Section by section: does it earn its place?

| Section | Verdict |
|---|---|
| Intro + scope note | Earns it (a real-world hook and the reframe). Fix "produces estimates" and cut the sentence about the closing sections. |
| Short answer + Hub 9 block | Earns it; good material for AI answer engines. |
| What a body composition analysis measures | Earns it (compartments, indirect methods). |
| DXA | Earns it. Fix the "so" at l.32. |
| BIA | Earns it. The BIA vs DXA paragraph carries a target keyword. |
| Air displacement / hydrostatic | Thin but needed for "hydrostatic weighing" (2,600 searches). |
| Calipers | Earns it. |
| Tape / US Navy | Earns it. The NICE waist-to-height paragraph is the only health-target content on the page and is properly caveated. |
| 3D scanning | Earns it without l.57. |
| Comparison table | Earns it. Rewrite the lead-in so it is about the subject, not the table. |
| Over time | Earns it. Cut l.74. |
| GLP-1 | Earns it (the plan requires it). Needs one limit sentence, and its opening echoes a sibling. |
| Bariatric | The minimum the plan allows (no figures, no source). Keep it this short: the P1 row "Tracking Body Changes After Bariatric Surgery Beyond Weight Loss" (content-plan Hub 6) owns the depth. |
| Where FitXpress fits | Needed. l.83 has to change (compliance). |
| What FitXpress does not do | Needed and correct. |
| FAQ 1-5 | FAQ 2 and 5 earn their place. FAQ 1 repeats the body. FAQ 3 has a "so" and contradicts the GLP-1 and bariatric sections (it says composition changes slowly). FAQ 4 pastes l.39 and echoes a sibling. |

## Cannibalization and near-verbatim overlap

| This article | Sibling | Severity |
|---|---|---|
| l.73 "Each method should keep its own trend line." | ai-body-scanning-for-fitness final l.161 "Each method should keep its own trend line, because numbers from different methods are not interchangeable." (live). The weight-loss V2 l.59 had the same idea; we asked Asel on 12-18 to reword it there. | Medium: 8 identical words |
| l.76 "the scale shows how much weight was lost. It does not show whether the change came from fat or lean mass." | glp-1-muscle-loss live l.23 "The number shows the change in weight. It does not show whether fat mass, lean mass, or fluid made up the change." | Medium: same shape, same point. The sibling also includes fluid and is the more accurate of the two. |
| FAQ 4 "Is a 3D body scan the same as a DXA scan? They are different methods." | ai-body-scanning-for-fitness FAQ "Is a phone body scan the same as a DXA scan? They are different methods." | Low-medium: a duplicate Q&A pair across two pages |
| l.98 "they do not replace DXA where a protocol requires it" | weight-loss V2 l.119, the same narrowed wording, which edit 4 on 12-18 asked Asel to change to the canon | Low |
| Methods table rows (DXA, BIA, tape, 3D) | weight-loss V2 table l.47-55 | Acceptable. The overlap is in meaning only; this hub is the methods owner. |

**Topic ownership is respected.** body-scanning-technology-comparison stays one row and one link, accuracy goes to the framework, the DXA, BIA, scale and body fat pages get one link each, and the GLP-1 and bariatric sections stay short.
**Missing link:** glp-1-muscle-loss-fitness-apps owns "lean mass loss on GLP-1", and the GLP-1 section restates that evidence (from a different study) without linking it.

## Medical-advice risk (TOFU)
Low overall. Interpretation is assigned to a professional or the care team in four places (l.11, l.51, l.80, l.101). The page gives no dosing, eligibility or individual targets, apart from the NICE waist-to-height guidance, which is attributed and caveated. The STEP 1 dose is reported as a trial arm, not as advice. **The real risk is a product claim, not medical advice:** the lean-mass implication in the GLP-1 section (edit 3).

## Edits, "Было → Стало"

### Must
1. **Link every named source on its name** (terminology §1.2-1.3, about-me "Neutral authority", QC hard rule). The URLs are already in the Publish pack.
   - l.28 "A 2021 review in the journal Nutrients, by Kasper and colleagues, concludes" → "A [2021 review in the journal Nutrients, by Kasper and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC8065383/), concludes"
   - l.35 "The International Society of Sports Nutrition's 2017 position stand" → "The [International Society of Sports Nutrition's 2017 position stand](https://pmc.ncbi.nlm.nih.gov/articles/PMC5470183/)"
   - l.38 "NICE guideline NG246" → "[NICE guideline NG246](https://www.nice.org.uk/guidance/ng246/chapter/Identifying-and-assessing-overweight-obesity-and-central-adiposity)"
   - l.51 "NICE encourages adults with a BMI below 35" → link on "NICE encourages". Use the NG246 recommendation if the source check finds it there; the 2022 news item described the draft update.
   - l.52 "Hodgdon and Beckett developed it" → "[Hodgdon and Beckett](https://apps.dtic.mil/sti/tr/pdf/ADA143890.pdf) developed it". "A 1992 National Academies review of military body composition standards" → "A [1992 National Academies review of military body composition standards](https://nap.nationalacademies.org/read/2031/chapter/14)"
   - l.56 "A 2024 study in Frontiers in Medicine" → "A [2024 study in Frontiers in Medicine](https://doi.org/10.3389/fmed.2024.1485450)"
   - l.77 "reported by Wilding and colleagues in the Journal of the Endocrine Society in 2021" → "[reported by Wilding and colleagues in the Journal of the Endocrine Society in 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8089287/)"
   - Kuriyan 2018: either attribute l.36 to it with a link or remove it from the pack's source list.
2. **l.83** "Members or patients can check in from home between visits, and each scan adds to the same record for scan-to-scan comparison." → "Members or patients can check in from home between visits. The program links each scan to its own member or patient record and chooses which two scans to compare." (compliance.md §4: "3DLOOK does not track individuals…"; "the program compares scans it selects")
3. **l.78, after the first sentence, add:** "A phone scan's lean mass value is an estimate. It cannot show what share of the loss was muscle." A link to [GLP-1 muscle loss in fitness apps](https://3dlook.ai/content-hub/glp-1-muscle-loss-fitness-apps/) is optional. (Live glp-1-muscle-loss l.25, l.39, l.86; roadmap.md l.22; about-me "Honest about limits")
4. **l.11** "Every method described here produces estimates." → "Every body composition result described here is an estimate." (terminology §2.13; the article's own l.50)

### Should
5. **l.82** "Results arrive in under 45 seconds, without specialized scanning equipment." → "It takes under 45 seconds from the photos to structured results, with no specialized scanning equipment." (proof-points.md l.50, tech-spec.md l.71: the only public timing definition)
6. **l.87** "FitXpress is not equivalent to DXA, BIA or a calibrated scale where a workflow, protocol or regulatory standard requires those methods." → "FitXpress is not equivalent to DXA, BIA, or a calibrated scale when the workflow, protocol, or regulatory standard requires those methods." (editorial-guardrails #7, accuracy-formulations §2.1 option 2, verbatim)
7. **l.98** "These methods support ongoing tracking between visits, and they do not replace DXA where a protocol requires it." → "These methods support ongoing tracking between visits. None of them is equivalent to DXA when a workflow, protocol, or regulatory standard requires it." (editorial-guardrails #7; the same narrowing was sent as edit 4 on 12-18)
8. **l.73** "Each method should keep its own trend line." → "Results from different methods belong on separate trend lines." (removes 8 words identical to the live ai-body-scanning-for-fitness l.161)
9. **l.76** "GLP-1 medications can lead to large weight changes, and the scale shows how much weight was lost. It does not show whether the change came from fat or lean mass." → "Glucagon-like peptide-1 (GLP-1) medications can lead to large weight changes. Weight alone does not separate the loss into fat mass, lean mass, and fluid." (echoes glp-1-muscle-loss l.23. The expansion moves here only if edit 10 is applied: M1)
10. **l.10** "Two closing sections look at glucagon-like peptide-1 (GLP-1) medication programs and bariatric care." → cut (terminology §2.4, editorial-rewrites §3).
11. **l.60** "The table lists what each body composition test reports, what changes a reading and where each fits. It leaves out accuracy, which depends on the reference method, the population and the protocol." → "Each test reports different outputs and reacts to different conditions. Accuracy depends on the reference method, the population, and the protocol." (editorial-rewrites §3: "A lead-in to a table says something about the subject, never about the table.")
12. **l.74** "Which method fits which job is summarized in the last column of the table above." → cut (terminology §2.4 "above/below", editorial-rewrites §3).
13. **l.57** "A 3D scan returns several kinds of data from one capture: … from one remote check-in." → cut both sentences. They repeat l.56 and l.82, change needs two scans (compliance §4), and booth scans are not remote.
14. **l.90 (FAQ 1)** "For tracking, the best way to measure body fat is a method used the same way each time, with readings that repeat closely enough to show real change." → "For tracking, the best way to measure body fat is one method, used under the same conditions each time." (editorial-rewrites §2: an FAQ answer does not paste the body; the phrase repeats l.20 and l.72)
15. **l.94 (FAQ 3)** "Body composition changes slowly, so frequent tests add little unless conditions stay the same." → "Between two close tests, day-to-day variation can be larger than the real change. Frequent tests add little unless conditions stay the same." (terminology §2.9. The original also contradicts the GLP-1 and bariatric sections, where change is fast.)
16. **l.32** "The review cites a length of about 195 cm, so very tall people may not fit on some machines." → "The review cites a length of about 195 cm. Very tall people may not fit on some machines." (§2.9)
17. **l.72** "That repeatability differs by method, device and population, so a small shift can sit inside a method's normal variation." → "That repeatability varies by method, device, and population. A small shift can sit inside a method's normal variation." (§2.9, §1.4)
18. **Global:** add the serial comma to about 29 three-item lists, for example l.14 "fat, lean mass and bone" → "fat, lean mass, and bone" (editorial-rewrites §6). Leave the H1 and meta title as they are.

### Optional
19. **FAQ 4** "They are different methods. DXA uses X-ray absorption to separate fat, lean tissue and bone by region. A 3D scan reads body shape and estimates composition from it." → "No. DXA separates fat, lean tissue, and bone by how they absorb two X-ray energies. A 3D scan records body shape, and a model estimates composition from it." (drops the Q&A that echoes the live fitness FAQ)
20. **l.68**, 3D row, "Best suited for": "Remote progress tracking across many people" → "Repeat progress tracking, remote and at scale with a phone scan" (booths are on site)
21. **l.55** "Booth scanners use several fixed cameras or sensors." → "Booth and platform scanners use dedicated cameras or sensors." (rotating-platform scanners exist; fitness sibling l.141)
22. **l.80** "Weight and BMI show the overall trend, and body composition and circumferences show where the change happens." → "Weight and BMI show the overall trend. Body composition shows which compartments change, and circumferences show at which sites."
23. **l.82** "BMI and basal metabolic rate come as calculated metrics." → "BMI and basal metabolic rate are calculated metrics." (terminology §2.13)
24. **l.84, after "…do not describe the body composition estimates.", add:** "Body composition estimates are derived from the measurements with height and, where provided, weight." (compliance.md §3; FIT-OUTPUTS-NOTE, the same wording as the live fitness page)
25. **Further reading:** drop the two links already in the body (health hub, accuracy framework). This is the plan's "one link and no repeat" rule; the accuracy framework is linked 4 times now.

## Do NOT change
- H1 "DXA (DEXA)" (the documented M1 case) and the meta title with DEXA. Both come from the plan row and the search term.
- The Hub 9 block caption, verbatim, and "Book a demo" to the bare landing. This is the sheet rule plus Asel's Open item 5. The TOFU vs Hub 9 CTA conflict is logged (plan-audit D4).
- "FitXpress is not a medical device." once, in the scope note (canon, verbatim).
- l.86, the decision boundary (compliance.md §7 wording).
- l.84, the accuracy paragraph with no figures. Do not add 96-97% or < 1 cm here: under the Hub 9 rule, accuracy questions are answered only on the framework page.
- "3D body model" in the l.82 outputs. Starter includes it on the live /pricing/ (checked 12-18, see the weight-loss README).
- The STEP 1 paragraph with its caveat "exploratory … conference abstract", pending the source check.
- The NICE waist-to-height caveat "This is population guidance, and a clinician interprets it for an individual."
- The table without an accuracy column, Bod Pod named once, the closing disclaimer, the five FAQ questions (for the schema) and the section order.
- l.52, the bias of the Navy equations. It is accurate and honest. Awareness only: about-me.md lists the US Navy formula as the internal basis of FitXpress body fat %. The page does not connect the two, and it should not.

## Factual statements to hand to the source checker (not verified here)
1. l.28: Kasper says "no method is a universal gold standard for people in daily life". The phrasing is unusual.
2. l.32: "a meal before the scan can raise the fat mass reading". Check the direction and the compartment; the literature often reports food intake shifting lean mass.
3. l.32: "about 195 cm" scan length, and "DXA is not used for anyone who may be pregnant" (an absolute statement).
4. l.35: ISSN "about 73% of fat-free mass is water".
5. l.36: the population, sex, age, height, disease and race claims carry no attribution (probably Kuriyan).
6. l.38: NICE NG246, bioimpedance not to replace BMI. The wording came from search snippets (pack Open item 3).
7. l.43: underwater weighing, the athletes' density point and "needs regular cleaning and maintenance".
8. l.46: "moving a site by about 1 cm can change the result".
9. l.50-51: NICE waist-to-height ratio: "BMI below 35", "measure their own", "less than half of height, used alongside BMI". The 2022 news item was about the draft; check the NG246 wording.
10. l.52: Hodgdon and Beckett 1984, Naval Health Research Center. The women's equation is a separate 1984 report; the DTIC link covers the men's.
11. l.52: National Academies 1992, the direction of the bias.
12. l.56: Tinsley 2024, "results differ by system and processing method" and "earlier studies of apps using two photographs reported mixed results". The second claim is also brand-sensitive, because FitXpress is a two-photo app and Hub 9 sends accuracy questions to the framework. Decide whether to keep it after the check.
13. l.77: STEP 1 DXA substudy: n=140, 68 weeks, -15.0% vs -3.6%, fat -19.3%, lean -9.7%, +3.0 percentage points, reported as an abstract.
14. l.92: "Most smart scales use BIA" (unsourced, low risk).

## Publish pack, to fix or add to Open items
- One set of word counts and one band (outline and pack disagree).
- One spelling of the author's name. Record the byline change from Oleksii Kaplanskyi to Asselya as a decision.
- Open item 4: the AEO prompt is answered in FAQ 5.
- Make the "anchors_sources" line true (edit 1) and settle Kuriyan.
- New open item: when the P1 article "Tracking Body Changes After Bariatric Surgery Beyond Weight Loss" ships, link it from the bariatric section.

## Top 3 issues (priority for improver)
1. None of the 8 named outside sources is linked in the body, although the pack's checklist says they are (terminology §1.2-1.3; hard rule caps B at 3).
2. l.83 "each scan adds to the same record" contradicts compliance.md §4 (3DLOOK does not track individuals; the program chooses which scans to compare).
3. The GLP-1 section and "Where FitXpress fits" together imply that the scan can track lean-mass loss. One limit sentence is missing (live glp-1-muscle-loss page, roadmap.md l.22).

## Coordinator review

(pending)

Notify: not sent. This QC run has no shell tool, so the caller has to run notify.py.
