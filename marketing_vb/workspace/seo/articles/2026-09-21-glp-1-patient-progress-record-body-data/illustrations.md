# Illustrations: What Body Data Should Be Included in a GLP-1 Patient Progress Record?, round 2, 2026-12-10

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
