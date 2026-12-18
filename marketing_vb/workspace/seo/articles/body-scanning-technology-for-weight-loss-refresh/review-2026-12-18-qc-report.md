---
qc_date: 2026-12-18
agent: external colleague pipeline (run outside this repo; author prompt not available)
artifact: /tmp/claude-1006/s/256252600819/scratchpad/rewrite/version2.md
track: seo
artifact_type: seo-final
total_score: 14/20
status: marginal
coordinator_review: pending
---

# QC Report: body-scanning-technology-for-weight-loss refresh, Version 2 (2026-12-18)

**Artifact:** `/tmp/claude-1006/s/256252600819/scratchpad/rewrite/version2.md`
**Total: 14/20, marginal.** The frontmatter hard rule caps D at 1, because the doc tab has no frontmatter and no `product:`. Without that cap the score is **15/20, good**. The content does not need regenerating. Five sentence-level edits fix the substantive issues, about 20-30 minutes of work.

Not re-checked (the caller already verified): lint, the AI-tells detector, the 11 internal URLs, `#form`, and the NICE / Heymsfield / Turicchi originals.
Unverified by me: what today's live `/pricing/` lists on Starter vs Pro; the exact wording of NG246 rec 1.9.3. The author agent's prompt is outside this repo, so I judged adherence against plan, publish pack and canon only.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 3 | 3 |
| D | Format & structure | 1 (2 without the cap) | 3 |
| E | Output quality | 3 | 4 |

---

## 1. Does the argument hold, and does each section earn its place?

The chain works: the scale alone is noisy and can't show composition (S2), then methods compared by signal (S3), then what a check-in record holds (S4), then where FitXpress fits (S5), then the limits (S6). It has two weak links:

- **l.31 implies more than a scan can deliver.** "A check-in that records only weight cannot say which of these changed" (fluid, food, tissue). The article then adds circumferences and composition estimates, which suggests a scan can tell fluid from tissue. A scan can't. Waist size also moves with food and fluid, and the composition estimates come from the same measurements. The honest payoff is the one in l.39: "more context for the next conversation". The article should end S2 on that point instead of implying the scan answers l.31.
- **l.35 (Heymsfield) ends on "an open research question".** It only weakly supports "composition matters". It also invites the reader to expect that a scan can show the fat-free-mass share of weight lost. Canon does not support that: roadmap.md l.22 says the composition validation report is still pending and no fat % figure may be published.

| Section | Verdict |
|---|---|
| Intro + scope note (l.5-9) | Earns its place. The scene closely copies the sibling's opening (see section 3). |
| S1 short answer (l.11-27) | Earns its place: an answer block assistants can quote, plus the early CTA. Has the 3D-model attribution problem (section 2, #1). |
| S2 (l.29-41) | Turicchi and NICE earn their place. A product lead skims Heymsfield (l.35). l.39 repeats the intro ("barely moves"). l.41 repeats S1 "What it records" and the S3 opening: the three signals are listed at l.17, l.41 and l.45. |
| S3 table (l.43-61) | The strongest comparison block; keep. l.61 is a paragraph made only of links. |
| S4 check-in record (l.63-89) | The most useful section, and the one that is the article's own: weight labeled by source, and the scan ID. The "Capture conditions" field (l.81) doesn't say who records it. The scan does not return clothing or lighting data (tech-spec.md l.63). |
| S5 (l.91-109) | l.93 repeats l.23 almost word for word (the outputs list). l.103 puts plan, SDK and white-label in one paragraph with no common thread. The "three places" in l.95 are features, not places. The accuracy paragraphs are required by canon. |
| S6 (l.111-123) | Required. Bullet l.121 duplicates FAQ 2. |
| FAQ 1 | Earns its place: the weight-estimate answer appears nowhere else. |
| FAQ 2 | Repeats l.107 and l.121. Its only unique value is the pointer to the GLP-1 muscle-loss article. |
| FAQ 3 | Earns its place. Its first sentence repeats the S4 scan-ID bullet. |
| Closing | Fine. |

**A product lead at a weight-loss app would skip:** l.35, l.39, l.61, l.103 and FAQ 2.
**Repetition counts:**
- The outputs list appears 4 times: l.23, 93, 129, 141.
- "Lean mass is an estimate" appears 3 times: l.107, 121, 133.
- "Not interchangeable / own trend line" appears twice: l.21, 59.
- "Depending on the technology / solution / system" appears 5 times: l.13, 17, 21, 54, 55.

---

## 2. Canon contradictions and overreach

| # | Line | Article | Canon | Severity |
|---|---|---|---|---|
| 1 | l.23, l.93, l.129, l.141; meta description ("3D progress views") | "It returns 80+ body measurements, a 3D body model, and composition estimates..." / "From two smartphone photos, it returns a 3D body model, 80+ body measurements..." | FIT-PLAN note (`workspace/seo/_context-packs/ai-body-scanning-for-fitness-refresh.yaml` l.89): "Name the 3D features only with 'on the FitXpress Pro plan'. The live /pricing/ lists no 3D model on Starter." The landing fact-sheet l.127-128 says the same. The sibling article removed the plain "a 3D model" for this reason (sibling final.md l.25, decision 1). **Canon is split here:** compliance.md §3 and pricing.md l.26 list "3D model" among the outputs of the full solution. Removing the plain mention under-claims, which is safe under either reading. | Medium. Unverified: today's /pricing/ |
| 2 | l.33 | "1,421 participants weighed themselves on smart scales. Their weight fluctuated by 0.35% within a typical week" | Per the caller's check of the paper: 1,421 is the subsample used for the weekly analysis, and the paper says "around 0.35%", a mean deviation from each person's detrended weight trend. | Medium-low. This is the number a reader remembers. |
| 3 | l.89 | "Repeatability decides whether a small change between two check-ins can be read at all." | accuracy-formulations.md §3.4: "Review 1 item 16 struck 'repeatability outranks accuracy' as too absolute. The defensible form: the acceptable error depends on the expected magnitude of change and the workflow; repeatability is especially important for longitudinal tracking" | Medium-low |
| 4 | l.119 | "It does not replace DXA, BIA, or a calibrated scale where a protocol requires them." | accuracy-formulations.md §2.1, option 2: "FitXpress is not equivalent to DXA, BIA, or a calibrated scale when the workflow, protocol, or regulatory standard requires those methods." The article narrows the condition to "a protocol". Read next to FAQ 1 ("helps when no scale reading is available"), that leaves room to read the scan as a scale replacement. | Low-medium |
| 5 | l.19 | "the member takes two guided photos, front and side, and the app gets structured results in under 45 seconds." | tech-spec.md l.71: "The only public timing definition ... 'under 45 seconds from the photos to structured results'." The article's sentence can be read as capture time plus results. | Low |
| 6 | l.133 | "an estimate derived from body measurements, height, and weight." | FIT-OUTPUTS-NOTE and compliance.md §3: "with height and, where provided, weight". Weight is optional. This also contradicts the article's own l.107. | Low |

**Canon split, not the writer's error.** l.97 says Real-Time Pose Validation "pauses capture until pose and framing requirements are met". tech-spec.md l.63 says new pages since 2026-10-07 use "gives pose and framing guidance during capture". The FIT-RTPV claim and the live sibling article (final.md l.167) use "pauses capture". Leave l.97 as it is and settle the canon wording once.

**Gaps (no contradiction):**
- **FAQ 3 (l.137) leaves out the app's side of photo retention.** compliance.md §3: "When a customer collects photos through its own app with the FitXpress SDK, the customer decides whether copies stay in its own systems". The question asks who sees the data and how long it is kept, and this is the half the app controls. It also matches Vadim's note in the coordinator session: photos stay with the client, and on the full solution 3DLOOK deletes them immediately or within 30 days.
- **FAQ 3 restates three retention facts.** compliance.md says "In content, link to the FAQ instead of restating it." The plan allowed this (FXS-RETENTION), so accept it.
- **l.123 (population limitation) keeps the first two sentences but doesn't say what the app does instead.** accuracy-formulations.md §5 asks for that.
- **l.37 (NICE):** if rec 1.9.3 says "waist-to-height ratio", the sentence should name the ratio rather than waist circumference. I did not open NG246.

**Clean:** the 96-97% / 1.5-2.0 cm paragraph (verbatim §5), the framework link in both figure paragraphs, the evidence-limit sentence (verbatim), "FitXpress is not a medical device.", FXS-IDS and FIT-PLAN (both verbatim), the weight-estimate wording (proof-points.md l.29, roadmap.md l.21 override), and the SDK wording. No prices, clients or competitors. "Future Body" is used as a proper noun (blog-style-guide.md l.85).

---

## 3. Cannibalization vs ai-body-scanning-for-fitness

**No section covers a topic the sibling owns.** There are no member-journey placements, no cohort test (only a pointer at l.109), no "fits when" lists, no software checklist and no premium-tier strategy.

**Three sentences closely copy the live sibling:**

| This article | Sibling final.md |
|---|---|
| l.5 "The weight chart has barely moved since the last one. The member's waist may have changed, but the app records only weight. Nothing on the screen shows the difference." | l.74 "The weight chart has barely moved, though waist and hip measurements may have changed. Nothing in the app shows it." |
| l.59 "Each keeps its own trend line, because their numbers are not interchangeable." | l.161 "Each method should keep its own trend line, because numbers from different methods are not interchangeable." |
| l.87 "The program compares two scans it selects, and the app shows the member the change between them." | l.103 "The product team chooses which two scans to compare, and the app shows the member the change between them." |

The sibling links here with "Weight-loss programs face the same slow-scale problem" (sibling l.123). A reader who follows that link lands on the same opening scene.

**Overlap in meaning, acceptable:**
- The S3 rows for in-club scanner, progress photos and phone scan carry the same caveats as the sibling's "fits when" lists (a visit for each scan; photos vary with lighting, pose and clothing). The table frames them by signal and adds four methods the sibling doesn't cover.
- l.87's "first scan sets the baseline ... fixed interval" touches the sibling's baseline and check-in placements, but stays at the level of the record.

**Keyword note:** the S5 H2 targets "AI body scanner for weight loss". The sibling earned that query before its refresh (128 impressions, position 2.9, Aug-Nov 2025; sibling context pack l.275). Moving it here matches the ownership split. After republishing, check GSC to see which of the two URLs ranks for it.

**Outside the sibling:** how-to-measure-body-composition covers the basics of BIA, DXA and tape. This article links to it only in Further reading. A link from S3 (next to the table) would be better.

---

## 4. Ranked edits

**1. 3D model only with its plan** (l.93; apply the same fix at l.23, l.129, l.141 and in the meta description)
- l.93: "From two smartphone photos, it returns a 3D body model, 80+ body measurements, and body composition estimates, with BMI and basal metabolic rate (BMR) as calculated metrics." → "From two smartphone photos, it returns 80+ body measurements and body composition estimates, with BMI and basal metabolic rate (BMR) as calculated metrics."
- l.23: "It returns 80+ body measurements, a 3D body model, and composition estimates through an application programming interface (API) and a software development kit (SDK)." → "It returns 80+ body measurements and body composition estimates through an application programming interface (API) and a software development kit (SDK)."
- l.129: "The scan adds circumferences, body composition estimates, and a 3D body model." → "The scan adds circumferences and body composition estimates."
- l.141: "A phone scan gives members a fuller view of progress: body measurements, body composition estimates, and a 3D body model, captured at home." → "A phone scan adds body measurements and body composition estimates to each at-home check-in. On the FitXpress Pro plan, 3D Body Progress tracking shows the change in body shape."
- Meta description: "...composition estimates, and 3D progress views that a bathroom scale cannot show." → "...composition estimates, and progress views that a bathroom scale cannot show." (155 characters)

**2. Turicchi sentence: correct sample and metric** (l.33)
"In the NoHoW weight loss maintenance trial, 1,421 participants weighed themselves on smart scales. Their weight fluctuated by 0.35% within a typical week, rising over the weekend and falling on weekdays, as reported by [Turicchi and colleagues in PLOS ONE (2020)](https://doi.org/10.1371/journal.pone.0232152)."
→ "[Turicchi and colleagues in PLOS ONE (2020)](https://doi.org/10.1371/journal.pone.0232152) analyzed smart-scale readings from 1,421 participants in the NoHoW weight loss maintenance trial. Within a typical week, weight deviated by around 0.35% from each person's underlying trend, rising over the weekend and falling on weekdays."

**3. An opening scene of its own that sets up S2** (l.5)
"The weight chart has barely moved since the last one. The member's waist may have changed, but the app records only weight. Nothing on the screen shows the difference."
→ "The check-in falls just after a weekend, and the weight chart shows almost no change since the last one. The member's waist may have changed, but the app records only weight."
This stops copying the sibling's opening. It sets up l.33's weekend pattern and "A weekly weigh-in can land on either side of that pattern". It also removes the "barely moved / barely moves" repeat with l.39. The edit adds no new claim, because the weekend effect is already sourced in S2.

**4. Repeatability stated conditionally** (l.89)
"Repeatability decides whether a small change between two check-ins can be read at all."
→ "Whether a small change between two check-ins can be read depends on the size of the change and on scan-to-scan repeatability."

**5. Equivalence sentence in canon wording** (l.119)
"It does not replace DXA, BIA, or a calibrated scale where a protocol requires them."
→ "It is not equivalent to DXA, BIA, or a calibrated scale when the workflow, protocol, or regulatory standard requires those methods."

**Second-priority edits (one line each):**
- l.137, after the photo-deletion sentence, add: "The app decides whether to keep its own copies of the photos, under its own retention policy." (compliance.md §3)
- l.19: "...front and side, and the app gets structured results in under 45 seconds." → "...front and side. It takes under 45 seconds from the photos to structured results."
- l.133: "derived from body measurements, height, and weight" → "derived from body measurements, height, and, where provided, weight"
- l.59: "Each keeps its own trend line, because their numbers are not interchangeable." → "Each reading stays on its own chart, labeled with its method." (removes the sibling echo and the repeat of l.21)
- l.87: "The program compares two scans it selects, and the app shows the member the change between them." → "The program picks which two scans to compare, and its progress view shows the difference."
- l.81: "Capture conditions, such as clothing, lighting, and phone position." → "Capture conditions the member confirms at each scan, such as form-fitting clothing and a stable phone position."
- l.95: "in three places:" → "in three ways:"
- l.37: "kg/m2" → "kg/m²"
- Move the how-to-measure-body-composition link from Further reading into S3, after the table.
- Publish pack:
  - Close the byline open item (l.27 still shows it as open; l.42 and l.50 say it is decided) and use one spelling of the name ("Assel" vs "Asselya").
  - Use one word count (2,112 / 2,105 / 2,109 now appear in different places).
  - In l.29, change "nine 3dlook.ai URLs" to the current 11.

---

## What was wrong, by category

### A. Adherence: 4/5
- The plan was followed: section order, H2 questions, map anchors (Hub 1 row), CTA in the first 30%, demo `#form` only in the closing section, claim IDs per section, scope note, boundary section, three FAQs, three external sources.
- The sibling's Hub 1 decision on the 3D model (final.md l.25) was not applied to this article in the same hub.
- l.123 drops the population limitation's "say what the workflow does instead" (accuracy-formulations.md §5).
- FAQ 3 restates the retention policy instead of only linking to the FAQ (compliance.md header). The plan allowed this, so it is minor.
- TBD rule: "no Ahrefs figure" for the primary keyword is carried into Open items (publish pack l.26), so no cap applies.

### B. Factual accuracy: 3/5
- Every number appears in proof-points.md or a verified source. No invented clients, competitors or prices. No hard rule triggered.
- Six wording and attribution drifts against canon (section 2, #1-6). The repeated 3D-model attribution and the Turicchi sample/metric description carry the most weight.
- **Sourcing:** three neutral, good-quality outside sources: a peer-reviewed trial paper (PLOS ONE), a critical review (Obesity Reviews via PubMed), and a NICE guideline. No vendor blogs.

### C. Brand & tone: 3/3
- No banned words, no hype, no medical or diagnostic language, US spelling. "Customer" appears only in the contract sense. The opening uses the house reframe move, written as a statement.
- One minor actor drift: who selects the scans is "program" in l.87, "app" in l.99 and "platform" in l.103. Not enough to cost a point.

### D. Format & structure: 1/3 (hard cap)
- No frontmatter and no `product:` in the article or the publish pack. This is a mechanical cap for a Google Doc tab; uncapped, D would be 2.
- Meta is within limits: title 58 characters, description 158.
- The publish pack contradicts itself: byline open vs decided, two name spellings, three different word counts, a stale "nine URLs" line.

### E. Output quality: 3/4
- Real value: the S3 table compares methods by signal, and S4 gives a check-in record design a product team can copy.
- Costs: the repetitions listed in section 1; l.39 is generic; l.103 is a grab-bag paragraph; the l.31 → scan inference overreaches; three sentences copy the sibling.

## Top 3 issues (priority for improver)

1. The 3D model is presented as a base output four times and in the meta description, against the Hub 1 rule to name 3D features only with the Pro plan.
2. The Turicchi sentence misdescribes the sample (1,421 is the weekly-analysis subsample) and the metric ("around 0.35%" deviation from each person's trend).
3. The opening scene and two sentences (l.59, l.87) closely copy the live ai-body-scanning-for-fitness article.

## Coordinator review

(pending)

Notify: not sent. This QC run has no shell tool, so notify.py has to be run by the caller.
