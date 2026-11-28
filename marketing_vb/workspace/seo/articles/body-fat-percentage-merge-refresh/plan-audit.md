---
plan: plan.md
slug: body-fat-percentage-men-women-ai-3d-scanning-goals
workspace: body-fat-percentage-merge-refresh
product: fitxpress
created: 2026-11-28
status: draft
mode: no-checkpoint (decisions recorded, not awaiting approval)
---

# Plan audit: body-fat-percentage-men-women-ai-3d-scanning-goals (refresh in place + merge)

This file explains why `plan.md` looks the way it does. It is read by `seo-publisher` and people; the
writer does not need it.

Inputs: context pack `_context-packs/body-fat-percentage-merge-refresh.yaml`, `refresh-gap-analysis.md`,
`published-live-2026-11-28.md`, `merged-source-body-fat-percentage-old-2026-11-28.md`, the precedent
`ai-body-scanning-for-fitness-refresh/plan.md` and its audit, `content-plan.md` Hub 9 rows,
`landing-map.md`, `about-me.md`, `hard-bans-card.md`, `blog-style-guide.md` §5 (CTA rules only) and
`scripts/article_lint.py`. Web fetches were made on 2026-11-28 (§D4).

## 1. Coordinator decisions: where each is applied

| Decision | Applied in plan.md |
|---|---|
| d1 H1 and post title, meta title proposed and flagged, "men and women" kept, AI-estimator family not primary | Recommended Title; frontmatter `meta_title` and `meta_title_status`; S1 first sentence; Open item 3 |
| d2 avatars as designer briefs (non-blocking); banner_1 kept; body_fat_1.jpg embedded; new alts; descriptive filenames; banner_2 retired; trio aligned with the image | Visuals table; S5, S6 and S7; writer rule "Avatars are non-blocking"; Open items 6-8 |
| d3 the lowest chart row relabelled, no waiver | S4 must-cover 1(a) and 7; writer rule "Lint traps"; §D5 |
| d4 FitXpress block after the short answer, landing link, «Book a demo»; closing `#form`; no `/contact-us/`, no homepage; conflict noted | S3, S11, Phase 0 "CTAs"; §D6; Open item 5 |
| d5 footer alt out of scope | Open item 14 only |
| d6 no BodySpec or InBody | Writer rules "Banned"; S8 (galleries by category) |
| d7 chart from the fetched primary source or flagged; header fixed; labels fixed; "average" kept apart from "healthy"; no invented ranges | S4; FAQ 1-3 placeholders; §D4; Open item 1 |

## 2. Decisions

### D1. Primary keyword: `what different body fat percentages look like` (350 / KD 6)

- Seed had data (350, KD 6, TP 6,200, parent topic `visual body fat percentage`). It is the row's H1
  text, and the survivor's peak impressions were the visual-estimation family it answers.
- Gate 7 needs the exact string in the H1 and one H2. Section 2's H2 is `What different body fat
  percentages look like: the short answer`.
- **Rejected as primary:**
  - `body fat percentage chart` (11,000 / 33): a different intent and the row's H1 decision. It is
    carried by S4 and proposed for the meta title.
  - `15% body fat` (5,600 / 0): one level of many. Its natural home is the H3s, and the P2 series later.
  - `body fat percentage` (66,000 / 53): out of reach.
  - The AI-estimator family: owned by the homepage and `/fitxpress/` (pack).
- Row demand figures differ from live Ahrefs (20%: row KD 11, live 0; 25%: row KD 29, live 12). Live
  figures are used.

### D2. H1 and meta title

- **H1:** What Different Body Fat Percentages Look Like (45 characters). This is the row text, Vadim's
  decision of 2026-11-18. It is Title Case like the other content-hub H1s.
- **Meta title proposed:** What Different Body Fat Percentages Look Like (Chart and 3D), 60 characters.
  - "Chart" picks up the 11,000 / 33 family, about 30 times the H1 phrase.
  - "3D" keeps the only words that ever clicked: body fat 3d, visualizer, estimator.
  - Variants considered:
    - "…: Chart and 3D Models" (66 characters) is likely truncated in results.
    - "… in Men and Women" (62 characters) keeps the row's wording and is the fallback.
    - The H1 alone (45 characters) loses both signals.
  - "Men and women" moves to the first sentence (d1 allows it).
- **Meta description draft:** about 117 characters, with "men and women", "chart" and "3D". If the
  chart does not publish, "chart" comes out.
- Landing-map rule 3 is respected: no title field contains `body scanning for fitness apps`. That
  phrase appears only as the Section 11 anchor.

### D3. Structure against the skeleton hint

The skeleton in the pack and the gap analysis is followed with four deliberate changes:
1. **One chart, not two.** The hint had "a compact sourced summary chart" in the short answer and a
   "full chart" later. Two tables with the same ranges add nothing, and both would wait on BF-005.
   - The short answer instead carries the level-by-level visual summary, which answers the H1 query.
   - The sourced chart sits under its own H2, where the `body fat percentage chart` query matches it
     (S4, about 14% of the body).
   - Editorial guardrail #2 (one number everywhere) is easier to hold with a single table.
2. **The FitXpress block stays right after the short answer** (d4), ahead of the chart. The Clarity
   data (mobile 4% scroll) argues for the chart first. The coordinator's decision wins, and the block
   is short.
3. **`body_fat_1.jpg` sits with the same-weight trio (S7), not in the men's section.** d2 asks for the
   trio text to be aligned with "whichever image goes with it". Putting the two together makes the
   alignment visible: 30% / 25% / 15% in both. The image still carries the `15 body fat male`,
   `25 body fat` and `skinny fat` image queries through its URL, alt and the surrounding text.
4. **Four FAQ questions, not the hint's eight.**
   - "What does 15% / 20% / 25% / 30% look like" is answered by the H3s and would be deleted by the
     editor.
   - The FAQ keeps "is 15% good", "healthy range", "considered obese" (hedged) and "AI from a single
     photo". The last one keeps the AI-estimator queries without targeting them.
   - The live "How to know body fat percentage?" goes; the methods hub owns it (`how to measure body
     fat` sits at 1.3 there).

The 12-part standard structure in about-me.md is adapted for a consumer TOFU page, as the pack and the
LBM precedent do. There is no "what FitXpress does not do" section: the boundary sits in the scope note
(S1), the estimate wording (S3, S9, FAQ 4) and the disclaimer (S12). The disclaimer moves to its own
final H2, which fixes the live H3 sitting under an unrelated H2 (AEO recommendation 183469683).

### D4. Chart source (BF-005): not fetched, chart planned as PENDING

Fetch log, 2026-11-28:

| URL tried | Result |
|---|---|
| https://www.acefitness.org/resources/everyone/tools-calculators/percent-body-fat-calculator/ | Serves "Fitness Tools & Calculators \| ACE" (the tools index). No body fat calculator, no chart. The page appears to be removed. |
| https://www.acefitness.org/education-and-resources/lifestyle/tools-calculators/percent-body-fat-calculator/ | Same tools index. |
| https://www.acefitness.org/resources/everyone/blog/112/what-are-the-guidelines-for-percentage-of-body-fat-loss/ | Serves the ACE blog index; the article is not returned. |
| https://www.acefitness.org/education-and-resources/lifestyle/blog/112/what-are-the-guidelines-for-percentage-of-body-fat-loss/ | Same blog index. |
| https://www.acefitness.org/about-ace/press-room/in-the-news/8540/demystifying-body-fat-percentages-a-healthy-range-explained-medriva/ | Serves the press-room index. The item is a syndicated third-party article (Medriva) in any case, not ACE's own chart. |
| https://www.acefitness.org/continuing-education/certified/october-2018/7086/ace-sponsored-research-can-the-leanscreen-app-accurately-assess-percent-body-fat-and-waist-to-hip-ratio/ | Fetched. An ACE-published research summary (*Certified*, October 2018). It has no category chart; its Table 2 is circumference sites (image checked). Its text carries one threshold sentence, quoted by the fetch tool: "Women with a %BF of 32% or higher, and men with a %BF of 25% or higher, are considered to have obesity." This is partial (top category only) and must be re-verified verbatim before any use. |
| web.archive.org copies of the ACE calculator page | Not reachable from this tool. |
| https://pmc.ncbi.nlm.nih.gov/articles/PMC2877506/ and the PubMed record (BF-001) | Bot check or cookie wall; the wording was not re-checked (Open item 10). |

Search also surfaced reproductions that **must not be cited**: the TomTom and Garmin device manuals,
Livestrong, Very Well Health, Bodybuilding.com, and InBody and BodySpec blogs. They disagree with each
other. Garmin gives a narrower lowest row and calls the middle row "Acceptable" rather than "Average",
and the Medriva text also says "Acceptable". That disagreement is itself the reason not to fill the
table from memory or from a reproduction: the category names and the lowest-row ranges depend on which
version is cited.

**Plan consequence:**
- The S4 table has a fixed structure (header, relabelled lowest row, "Average" alone, the source's word
  for the top row). Its cells read `PENDING-BF-005`.
- FAQ 1-3 copy their ranges from the table and carry the same placeholder.
- Every other section is written without chart ranges, so nothing else waits on the source.

### D5. The chart's lowest row (d3)

`article_lint.py` retires `essential fat` everywhere (SUPERSEDED row, Review 1 item 13, 2026-09-02).
Per d3 there is no waiver request. The row is labelled "Minimum for basic body function", and S4
explains it in one sentence. The source's own name for the row is described, not reproduced, in the
text and the caption, so the lint passes on the article.

### D6. CTAs and buttons (d4)

- **Early CTA (S3):**
  - The block image and the in-sentence anchor «body composition tracking for fitness apps» go to the
    landing, as do the landing-map row and the Hub 9 rule.
  - The «Book a demo» button goes to the bare landing URL. blog-style-guide §5 says the early CTA goes
    to the landing, not the demo form. The LBM refresh shipped its block that way (gap analysis §9).
- **Closing CTA (S11):** the landing via the anchor `body scanning for fitness apps` (an anchor, which
  rule 3 allows) and «book a demo» → `#form`. The landing has `id=form` and no `#demo`, as verified for
  the fitness refresh on 2026-11-18.
- **Conflict noted, not resolved:** blog-style-guide §5 and landing-map rule 4 say a TOFU article gets
  no demo push, and both CTAs should be soft links. The Hub 9 sheet rule asks for «Book a demo» on every
  row. The plan follows Hub 9 (d4) and the LBM precedent. See Open item 5.

### D7. Images (d2)

- **Kept under their URLs:**
  - `2026/02/cover.webp`: the alt now says "estimated", not "measure".
  - `2026/02/banner_1.webp`: likely carries the 14,756 `body fat percentage women` image impressions.
    New alt without the em dash or filler; the caption uses decimal points.
- **Embedded from the merged page under the same URL:** `2025/08/body_fat_1.jpg`. It carries the old
  page's image rankings: `body fat percentage` 49,530 impressions all time, `25 body fat`,
  `15 body fat male`, and `body fat percentage skinny fat` at 12.5. The new alt drops "essential metric".
- **Retired:**
  - `2026/02/banner_2.webp`: "YOUR TOOL FOR PRECISE BODY FAT" is baked into the image.
  - `2025/12/linkedin_featured.webp`: the eBook block is off-topic here, and its alt is broken HTML.
- **New avatars:** 11 designer briefs with descriptive filenames (AEO recommendation 183469677). They
  are non-blocking; the text is written to stand without them.
- **Labels:** each label is FitXpress's body fat estimate for that scan or model (BF-003). `tech-spec.md`
  documents a model at a goal *weight*, not at a body fat %, so no label may read as a target.

### D8. Claim traceability: BF-007 is needed

Gate 3 fails any prose line with a % figure that has no marker resolving to the pack. The per-level
descriptions and the same-weight trio carry levels (10%, 15%, 30%...) but match no existing claim:
- BF-003 covers avatar labels.
- BF-005 covers chart ranges.
- BF-001 covers BMI's limit.

Paste this into the pack's `approved_claims` before the writer runs:

```yaml
    - id: BF-007
      text: "Hedged visual descriptions of typical appearance at approximate body fat levels (men about 10% to 30% and above, women about 15% to 35% and above), and a hypothetical same-weight example (three men of the same weight at about 30%, 25% and 15% body fat). Illustrations of typical appearance; they are not thresholds, targets or health categories. Height, frame, muscle mass, fat distribution and age change how a level looks."
      source: "editorial description, licensed by the pack's tone_topic_adjustments (hedged visual descriptions); the same-weight example is the merged article's hypothetical, renumbered to match 2025/08/body_fat_1.jpg (30/25/15)"
      note: "Use typically / often / usually. No chart category per level, no 'healthy', 'ideal' or 'obese'. Levels must match the H3s and the short answer exactly."
```

### D9. The Hub 9 caption says "measurement"

«If your app or program needs this measurement at scale: FitXpress API» is the sheet rule's verbatim
text, and the LBM refresh shipped with it. On this page "this measurement" points at body fat
percentage, which terminology §2.13 calls an estimate. The plan keeps the caption verbatim and puts the
estimate wording in the block sentence (S3 item 1) and everywhere else (Open item 4).

### D10. AEO

- `no_prompt_covers_topic`: the pack flag is `false`, but the 8 matches share only generic words
  (match 0.39). The effective reading is that no tracked prompt covers this topic. This is a signal for
  Vadim, not a plan change: the question this page answers is not tracked in HubSpot AEO.
- Open recommendations:
  - 183469677 (descriptive image filenames): **applied**. New avatars are named
    `body-fat-{level}-percent-{male|female}-3d-model.webp`; ranked files keep their URLs.
  - 183469683 (logical heading order): **applied**. The disclaimer is its own H2, there are no skipped
    levels, and captions are real captions.
  - 184342662 (Best Mobile 3D Body Scanners Compared for Enterprises): **not applied**, off-topic for a
    consumer TOFU page; it needs its own content-plan row.
  - 185154393 (Mobile Tailor for Bariatric Pre-Auth Measurements): **not applied**, off-topic and a
    different product; it needs its own content-plan row.
- The 8 matched prompts are accuracy, tool and privacy questions. Answering them here would break the
  Hub 9 rule that accuracy questions belong to `mobile-body-scanning-accuracy`.

## 3. Deletions ledger (live survivor)

| Live element | Fate | Why |
|---|---|---|
| Meta description "check body fat percentage accurately" | Replaced | Bare accuracy claim; no body-fat accuracy figure exists in canon |
| H1 "…Set Smarter Composition Goals with AI-Driven 3D Body Scanning" | Replaced | Row decision |
| H2 "Why Traditional Measurement Methods Fail" | Deleted | "objectively obsolete"; the 3-8% figure cites PMID 15086864, a childhood-obesity classification paper; presumed reaction; corrective "rather than" |
| H3 "Disclaimer" under that H2 | Moved to S12, shortened | Heading order; "this article"; no medical-device line |
| H2 "Reverse Engineering Body Composition" | Text deleted, banner_1 kept (S6) | B2B framing; "definitive"; "ideal… safely"; "outperforms"; "transformational… dramatically increases adherence"; PMID 18444705 mis-anchored |
| H2 "Understanding the Body Fat Percentage Benchmarks" + H3 "Gender-Specific Metrics" | Folded into S4 and S7 | Em dash; "fat-to-lean mass ratio" is wrong (BF-002); broken bold markup |
| Chart table + bold-italic caption | Rebuilt in S4, pending source | Malformed header; unsourced; "Average / Healthy"; "Obesity Body Fat Percentage"; the lowest-row term is retired by the lint |
| Homepage link "AI-powered mobile 3D body scanning" | Removed | landing-map: Hub 9 links the fitness landing |
| "maps clients' 3D avatars… against clinical benchmarks" | Deleted | A fitness chart is not a clinical benchmark; Body Progress compares two scans the program selects |
| eBook block (GLP-1/telehealth) | Deleted | Off-topic; "accurate"; broken alt |
| H2 "Beyond Average" + H3 "Athletic Profiles and Identifying Skinny Fat" | Skinny fat kept as one S7 paragraph | "B2B providers", "outlier clients"; **visceral fat** (not a FitXpress output); "reveal the true body types" |
| H3 "Clinical Oversight" | Deleted | "early-warning system for clinical concerns"; "accurately determining" obesity and underweight |
| H2 "The Tech Edge" + banner_2.webp | Deleted; idea rebuilt in S8 and S9 | "clinical accuracy", "high-fidelity metabolic data", "professional-grade accuracy", "less than a minute", "robust", "validate", "ensuring every client stays…" |
| H2 "Implementing AI 3D Body Scanning in a Professional Setting" | Deleted | "fundamentally transforms", "Utilizing", "significantly reduces churn", "foster", premium pricing |
| Conclusion + "Book a demo today" → `/contact-us/` | Replaced by S11 | "definitive answer", "precise comparisons", "more accurate definition of health"; CTA to `/contact-us/` |
| FAQ (8 questions) | Replaced by 4 (S10) | "the article categorizes…"; "naturally, the internet…" aside; "How to know body fat percentage?" belongs to the methods hub; ranges tied to the unsourced chart |
| Further reading (BMI Verification, "…Revolutionizing Business", GLP-1 visual progress) | Deleted | Off-topic; a banned word in an anchor |

## 4. Merge ledger (old `/content-hub/body-fat-percentage/`)

| Old element | Fate |
|---|---|
| Three hypothetical 150-lb people (28% / 22% / 15%) | **Taken** into S7, renumbered 30% / 25% / 15% to match `body_fat_1.jpg`, men only (the image shows men) |
| BMI cannot separate fat from muscle | **Taken** into S7 with BF-001 (PMC2877506). The Mayo Clinic Proceedings quote is left out because its wording is unverified |
| Skinny fat | **Taken** as one S7 paragraph with a link to `skinny-fat-body-type`. "Hidden health risks" is left out (unsourced) |
| Hydration before BIA, technician skill with calipers | **Taken** as BF-006, one sentence in S9, without the British Heart Foundation attribution (no link) |
| `2025/08/body_fat_1.jpg` | **Taken**, same upload URL, new alt (S7) |
| Gym-retention stats (50%, 71.4%), market size ($124.7B → $202.78B), millennials 46% / 54% | Left: vendor blogs |
| "Healthy 18-28% women / 10-20% men", "high above 25% / 20%", "1-2% per month" | Left: they contradict the chart, and the last is unsourced |
| WHtR, WHR, BIA, calipers, DXA and hydrostatic weighing comparison; device costs | Left: the methods hub owns it |
| FitXpress paragraph (96-97% applied to body fat, "under 30 seconds", "breakthrough", "comprehensive", "3DLook") | Left: misapplied and non-canon |
| "Choosing the right method for your clients" + `body_fat_3.jpg`, `body_fat_cover.jpg` | Left: B2B practitioner angle |
| "DEXA" spelling, "objective data", "unparalleled", "you" coaching copy, em dashes | Left (DXA is the canon spelling) |

## 5. Open items

1. **BF-005 chart source (publish blocker).** No primary ACE chart could be fetched on 2026-11-28 (§D4).
   The chart cells and the FAQ 1-3 ranges read `PENDING-BF-005`. Options for Vadim:
   - (a) Provide the primary ACE source: a live acefitness.org URL that serves the table, or the ACE
     manual edition and page. The writer or editor copies the ranges verbatim; the caption cites the
     source with its date.
   - (b) Approve a different primary source that publishes a category chart. The coordinator fetches
     it, and labels and ranges follow that source.
   - (c) Publish S4 without ranges. Not recommended: the page would lose its claim on
     `body fat percentage chart` (11,000 / 33).

   The ACE 2018 LeanScreen summary has only the top-category sentence. It could support FAQ 3 alone,
   after verbatim re-check.
2. **BF-007 claim ID (lint blocker).** The coordinator adds the YAML in §D8 to the pack's `approved_claims`
   before the writer runs. Otherwise gate 3 fails every per-level paragraph.
3. **Meta title.** The proposal "What Different Body Fat Percentages Look Like (Chart and 3D)" adds two
   words to the row's title. Vadim decides; the fallback is "… in Men and Women".
4. **Hub 9 caption wording.** «…needs this measurement at scale…» calls body fat % a measurement, while
   terminology §2.13 calls it an estimate. Kept verbatim as the sheet rule (LBM precedent). Vadim may
   amend the rule text for Hub 9 pages about composition.
5. **CTA intent conflict.** blog-style-guide §5 and landing-map rule 4 say TOFU gets no demo push; the
   Hub 9 rule asks for «Book a demo». The plan follows Hub 9 (d4): the early button goes to the bare
   landing and the closing link to `#form`.
6. **Avatar production (non-blocking).** Men at 10, 12, 15, 20, 25 and 30%+; women at 15, 20, 25, 30
   and 35%+. Open points:
   - Who renders them, and from what: real FitXpress scans with consent, or generated models.
   - One body at several levels or different bodies.
   - Every label must be FitXpress's estimate for that scan or model.

   Specs are in plan.md Visuals. If the models are generated at a target *weight*, the body fat label
   has to come from FitXpress output for that model, or it cannot be published. The publisher inserts
   the images with captions and alts (each with a BF-003 marker) as they arrive.
7. **banner_1.webp decimal format** (35,5% / 42,5% next to 37.9%). Optional designer re-export under
   the same URL; the caption already uses points.
8. **Cover.** Keep `cover.webp` with the new alt, or a designer replacement for the new H1 (optional;
   keep the URL if it stays og:image history).
9. **FitXpress block image.** The publisher reuses the block image live on `lean-body-mass-vs-muscle-mass`
   (same upload URL). If there is none, it goes to the designer.
10. **PMC2877506 wording.** The fetch was blocked by a bot check today. Re-check the title and the
    conclusion before publish; the plan's anchor claims only that the research compares BMI with
    measured body fat.
11. **Body Fat Percentage Calculator.** Add one sentence and a link in S9 when the tool ships (P1 developer row).
12. **After publish:**
    - Update the anchors to the new H1 on `beyond-bmi-business`,
      `remote-body-measurement-online-fitness-coaching` and `lean-body-mass-vs-muscle-mass` (relinked
      from the old URL).
    - Inbound links from `visible-abs-myths…` and `skinny-fat-body-type` come with their own rows (Visible
      Abs CTR refresh; the Hub 9 link pass).
13. **FAQPage schema.** The publisher replaces the eight live questions with the four in S10.
14. **Sitewide footer alt "HIPAA Compliant"** (d5): out of scope; reported separately.
15. **P2 «X% body fat» series:** check this page's position 6-8 weeks after republishing (condition: top 20).
16. **Image search watch:** GSC image impressions for `body_fat_1.jpg` (now on this URL) and
    `banner_1.webp`, 4-8 weeks after republishing. This confirms the old page's image history followed the 301.
17. **AI-estimator clicks:** the new H1 drops "AI". Watch `body fat percentage ai` / `body fat visualizer`
    clicks after republishing; "3D" stays in the meta title proposal and the captions to limit the loss.
18. **`12% body fat`** was not pulled from Ahrefs (the row gives 2,400 / 0). Pull it if the P2 series starts.
