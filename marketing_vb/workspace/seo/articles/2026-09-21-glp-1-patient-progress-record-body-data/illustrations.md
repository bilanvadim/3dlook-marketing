# Illustrations: What Body Data Should Be Included in a GLP-1 Patient Progress Record?, round 3, 2026-12-11

**This brief replaces round 2 (2026-12-10, commit 30f54ce3) and round 1 (2026-12-08).** All files are new
and have new names (WordPress reuses uploads by filename stem). Review: Asel's file
`illustrations-review-round-3-asel-2026-12-11.md` (verbatim copy in this folder; DM thread
1796748216.994699, 2026-12-11 16:27). Sources and build: `../_visual-src-2026-12-08/` (glp-cover,
glp-cover-og, glp-sites + `gen_glpsites.py` + `make_silhouette.py --neutral`, glp-entries + `gen_glpentries.py`).
Series rules (background, one accent, text floor, phones): see the telehealth `illustrations.md`, round 3.

## Files

| # | File | Size | Placement (Final version) | Alt |
|---|---|---|---|---|
| Cover | `glp-1-patient-progress-record-field-groups-cover.webp` | 1774×1158, 128 KB | Featured image; replaces the line «Cover: a single record split into three blocks…» under the H1 | Diagram of a body-data record split into submitted, generated, and capture-log fields, next to an illustrative AI-generated 3D figure |
| og | `glp-1-patient-progress-record-field-groups-og.jpg` | 1200×630, 77 KB | Yoast → Social → Facebook and X image | GLP-1 patient progress record: one entry, three groups of fields |
| 1 | `glp-1-record-weight-lean-fat-mass-body-sites-outline.webp` | 98 KB | «What programs measure when the question is muscle loss» | Body outline with waist, hip, thigh, and upper-arm sites next to weight, lean mass, and fat mass fields. |
| 2 | `glp-1-progress-record-two-successful-entries-same-fields.webp` | 139 KB | «Cadence, and what keeps entries comparable» | Two body-data entries from different dates showing the same fields filled in for comparison, with illustrative values. |

## Review decisions (Asel, round 2 → round 3, 2026-12-11)

| # | Item | Verdict | What changed / why |
|---|---|---|---|
| B1 | Cover: four or five layers of blue | applied | Navy background kept; panel and group boxes neutral dark glass; field chips white outline and white text; saturated blue only on the 1/2/3 badges; green «Processing status» chip neutral; figure neutral, no blue halo |
| B2 | Image 1: blue figure on blue next to a blue panel | applied | Outline now light grey (`make_silhouette.py --neutral` → `assets/glp-silhouette-neutral.png`); rings saturated blue (#4F6DFF) and the accent |
| B3 | Image 2 is the reference | applied | Its light-background balance is now the series rule (neutral background on all in-body diagrams) |
| R1 | Image 2: 13 rows, the badge's backing line the smallest grey text | applied | Timestamp and Scan ID moved into each entry's header line; Waist · hips and Thigh · upper arm paired; 10 rows at 29 px (were 23). «Same instructions version, no fallback» 16 → 28 px, dark; «Same fields, same capture protocol» 30 px |
| R2 | Cover: disclaimer small and low contrast | applied | 21 → 28 px, white |
| R3 | Image 1: callout lines and placeholders get lost | applied | Callout lines 2 → 4 px, brighter; ring stroke 6 → 8 px; placeholders 20 → 25 px, light text, kept (they show the field is filled at each scan) |
| O1 | Serial comma | applied | Image 1 «organs, bone, and fluids»; image 2 «Body fat %, lean mass, and fat mass». `editorial-rewrites.md`: «Serial comma, always» |
| O2 | Image 1 disclaimer wording; open question on a standard line for outlines | applied, proposal | «Illustrative AI-generated outline, not a scan. No values shown.» The outline comes from the AI-generated figure's mask, so the standard line keeps «AI-generated» and swaps «3D figure» for «outline». Proposed as the standard for flat outlines; to confirm with Vadim and Asel |
| O3 | og:image crop cuts disclaimer and logo | applied | Separate 1200×630 og: title, the three group names, the figure, the disclaimer, all ≥30 px inside the 1.91:1 and 2:1 crops. The full chip panel is left out (texture at feed size) |
| O4 | Headline drops «successful» (optional) | applied | «Same fields at every successful entry» |
| Phones | Vertical mobile version for image 2 (one of three options) | not taken | Rows cut and enlarged instead; Vadim 2026-12-10: horizontal only |

Captions on the images, verbatim: cover «Illustrative AI-generated 3D figure, not a scan. BMI and BMR are
calculated; body composition figures are estimates.»; og «Illustrative AI-generated 3D figure, not a scan.»;
image 1 «Illustrative AI-generated outline, not a scan. No values shown.» and «Lean mass includes organs,
bone, and fluids as well as muscle.»; image 2 «Illustrative example. Body fat %, lean mass, and fat mass are
estimates; weight is self-reported.» Values unchanged from round 2: 212 = 140 + 72 (34%), 196 = 136 + 60 (31%).

Round 2 files, superseded, do not upload: `glp-1-progress-record-entry-three-field-groups-cover.webp`,
`glp-1-record-body-sites-weight-lean-fat-mass-fields.webp`, `glp-1-progress-record-two-dated-entries-same-protocol.webp`.

---

## Round 2 notes (2026-12-10), kept for history

#### Was: Illustrations: What Body Data Should Be Included in a GLP-1 Patient Progress Record?, round 2, 2026-12-10

**This brief replaces round 1 (2026-12-08, commit 25c13ce7).** All three files are new (new names, so
WordPress does not reuse a round 1 upload by filename stem).

Placement follows Asel's Doc `1XHsliNuHRPpzHW-64oawgiQQ-Y1lQ6dG3jaIAJ0AFR8`: tab «Illustrations»
(`t.jf0t4lujxodm`, her concepts and alts) and the anchors in tab «Final version» (`t.tx60dyqotod2`), read
2026-12-10. Sources and build: `../_visual-src-2026-12-08/` (glp-cover, glp-sites + `gen_glpsites.py` +
`make_silhouette.py`, glp-entries + `gen_glpentries.py`). Review: Asel's file
`glp-1-illustrations-feedback-2026-12-10.md`, DM thread 1796748216.994699, 2026-12-10 16:01.

## Files

| # | File | Size | Placement (Final version) | Alt |
|---|---|---|---|---|
| Cover | `glp-1-progress-record-entry-three-field-groups-cover.webp` | 116 KB | Featured image / og:image; replaces the line «Cover: a single record split into three blocks…» under the H1 (styled as an H2 in the Doc, delete it) | Diagram of a body-data record split into submitted, generated, and capture-log fields. (Asel's, still accurate) |
| 1 | `glp-1-record-body-sites-weight-lean-fat-mass-fields.webp` | 90 KB | «What programs measure when the question is muscle loss», replaces «Image 1: a body silhouette…» | Body outline with waist, hip, thigh, and upper-arm sites next to weight, lean mass, and fat mass fields. |
| 2 | `glp-1-progress-record-two-dated-entries-same-protocol.webp` | 106 KB | «Cadence, and what keeps entries comparable», replaces «Image-2: two records from different dates…» | Two body-data entries from different dates showing the same fields filled in for comparison, with illustrative values. |

All 1774×1158 WebP q88.

## Review decisions (Asel, 2026-12-10)

| # | Item | Verdict | What changed / why |
|---|---|---|---|
| 1 | Cover: fingerprint icon for Scan ID | applied | `#` (Lucide hash). The article: «Scan records are associated with anonymized, randomly generated IDs». Same swap on the telehealth record card |
| 2 | Cover: photos shown as stored fields | applied | Group 1 split into «Input to the capture» (front photo, side photo, dashed chips) and «Stored in the entry» (gender, height, weight optional and self-reported). Article: «Gender, height, and weight remain in the entry as separate fields. The photos are the input to the capture.» |
| 3 | Image 2: «same capture protocol» badge not backed | applied | Final version: «The program adds what it controls: the version of the capture instructions and whether a manual fallback was used in place of the scan.» Both entries now end with «Logged by the program: Capture instructions v2 · Manual fallback No»; the badge adds «Same instructions version, no fallback». The cover's group 3 gets the same two fields as «Added by the program» |
| 3a | Open question: R1-1 vs the article | answered, no conflict | R1-1 limits what 3DLOOK records technically (processing status, timestamp, scan ID). Instructions version and fallback are logged by the program, and the article says so. The images keep them visually and verbally separate from the 3DLOOK fields, so R1-1 holds |
| 4 | Image 1: headline promises the weight breakdown, no weight field | applied | «Weight · Self-reported · Optional, entered with the capture» above lean and fat mass. Article: «Lean mass and fat mass estimates sit in every entry, next to the weight figure» |
| 5 | Cover: composition chips not marked as estimates | applied | «est.» on body fat %, lean mass, fat mass; caption adds «BMI and BMR are calculated; body composition figures are estimates.» |
| 6 | Image 2: numbers suggest a 38% lean share; 0.1 lb false precision | applied | Whole pounds: 212 = 140 lean + 72 fat (34%), 196 = 136 + 60 (31%). The 16 lb change splits 4 lean / 12 fat = 25%, the trial average (SURMOUNT-1 DXA substudy, about 25% of weight lost was lean; verified for the GLP-1 landing 2026-10-07), so the example does not point to an unusual lean loss. Circumferences keep one decimal (they are measurements, not estimates) |
| 7 | Image 2: height missing | applied | «Height 5 ft 10 in» in both entries |
| m1 | Image 1: callouts singular, chips plural | applied | Chips now «Waist, Hips, Thigh, Upper arm», same as the callouts |
| m2 | Image 1: realistic render can read as product output | applied | Flat translucent body outline from the figure's alpha mask (`make_silhouette.py`), as in her brief («a body silhouette»). Caption: «Illustrative figure, not a scan. No values shown.» |
| m3 | Image 1: pulse icon on lean mass | applied | Lucide chart-pie |
| m4 | Cover: figure shows through the panel | applied | Panel made near-opaque (navy 84–88%) |
| m5 | Notes say «3D figure», image says «figure» | applied | Notes record what is on each image (table above and captions below) |
| m6 | Same male body twice; image 2 the only light image | deliberate | Cover keeps the 3D figure; image 1 is now an outline, so the body no longer repeats as a render. Image 2 is a data card, and light data cards match the telehealth set |
| m7 | Image 2 alt lacks «Illustrative values» | applied | Alt above |

Captions on the images, verbatim: cover «Illustrative AI-generated 3D figure, not a scan. BMI and BMR are
calculated; body composition figures are estimates.»; image 1 «Illustrative figure, not a scan. No values
shown.» and «Lean mass includes organs, bone and fluids as well as muscle.»; image 2 «Illustrative
example. Body fat %, lean mass and fat mass are estimates; weight is self-reported.»

## Pre-delivery checklist (Asel's 11 points)

| Point | Cover | 1 Body sites | 2 Two entries |
|---|---|---|---|
| 1 Brief (latest, Final version anchors) | ✓ | ✓ silhouette per brief | ✓ |
| 2 Claims carry the article's condition; figures in `proof-points.md` | ✓ 80+ body measurements | ✓ | ✓ badge backed by visible rows |
| 3 Every field Live (`roadmap.md`) | ✓ scan-to-scan comparison = Body Progress (Live) | ✓ | ✓ |
| 4 Data logic: one entry, one scan ID | ✓ | n/a | ✓ one scan ID per entry |
| 5 Example data adds up; «Illustrative» label | ✓ no values | ✓ no values | ✓ 140+72=212 (34%), 136+60=196 (31%), lean share of the change 25% |
| 6 Terminology; no dashes | ✓ BMI/BMR calculated, composition est. | ✓ estimate tags | ✓ |
| 7 One date format; parallel content | ✓ | ✓ singular sites | ✓ «Mar 3 · 09:14», «Jun 2 · 09:22» |
| 8 Representation | ✓ figure not framed as a problem | ✓ outline | ✓ no body |
| 9 Availability labels | n/a | n/a | n/a |
| 10 Text and image agree | ✓ input vs stored; program-logged fields | ✓ weight field present | ✓ |
| 11 Files | ✓ 116 KB | ✓ 90 KB | ✓ 106 KB, new names, alts above |

## Round 1 (2026-12-08), superseded

`glp-1-patient-progress-record-three-field-groups-cover.webp`, `glp-1-record-body-sites-lean-fat-mass-fields.webp`,
`glp-1-progress-record-two-dated-entries.webp`. Do not upload them.
