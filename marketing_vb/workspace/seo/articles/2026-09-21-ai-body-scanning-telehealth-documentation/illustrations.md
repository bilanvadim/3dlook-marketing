# Illustrations: How AI Body Scanning Supports More Consistent Telehealth Documentation, round 2, 2026-12-10

**This brief replaces round 1 (2026-12-08, commit 25c13ce7) and the older brief and alt text in her Doc,
tab «Publish pack 2», section 8 (superseded since round 1).** All five files are new: every image
changed, and new names keep WordPress from reusing a round 1 upload by filename stem.

Placement follows the anchors in Asel's Doc `1mvt73JNvyKWW-ALzokJKWnf0kOG5kUWaeUnfvUjOzrE`, tab
«Version 3» (`t.x3hi7c5y2ysh`), as of 2026-12-10. Sources and build: `../_visual-src-2026-12-08/`
(tele-cover, tele-inputs, tele-record, tele-pile, tele-pilot). Review: Asel's file «Illustration agent
feedback: telehealth documentation set», DM thread 1796748216.994699, 2026-12-10 16:01.

## Files

| # | File | Size | Placement (Version 3) | Alt |
|---|---|---|---|---|
| Cover | `telehealth-documentation-dated-scan-records-cover.webp` | 109 KB | Featured image / og:image | Clinician holding a tablet beside an illustrative list of dated scan records with scan IDs and processing status |
| 1 | `telehealth-body-data-three-inputs-three-formats.webp` | 107 KB | «Where telehealth documentation loses consistency», replaces «Illustration: three separate inputs in different formats…» | A weight typed at sign-up, a home scale reading and a mirror photo sent in a chat, each arriving on a different day and in a different format |
| 2 | `telehealth-one-scan-record-three-data-groups.webp` | 110 KB | «Short answer: what a structured body-data record contains», replaces «Illustration: a single record card divided into three data groups.» | One scan record divided into three groups: what the person submits, what the scan generates, and the processing status, timestamp and scan ID logged for the capture |
| 3 | `telehealth-fragmented-inputs-vs-one-structured-record.webp` | 98 KB | «Fragmented inputs and structured records, side by side», after the table, replaces «Illustration: a pile of scattered notes…» | Scattered intake notes, a scale reading and a photo attachment from a chat on one side, and one dated scan record with the same fields on the other |
| 4 | `telehealth-documentation-consistency-pilot-five-steps.webp` | 103 KB | «How to evaluate documentation consistency in a pilot», after the five steps, replaces «Illustration: five numbered steps…» | Five numbered pilot steps on a horizontal line, from establishing baseline performance to comparing against the baseline and evaluating operational fit |

All 1774×1158 WebP q88. Values on the cover and images 1–3 are example data, labelled «Illustrative example».

## Review decisions (Asel, 2026-12-10)

| # | Item | Verdict | What changed / why |
|---|---|---|---|
| Text | Version 3 «What the system records technically» | done by Asel, verified | Doc now reads «A processing status, a timestamp, and a scan identifier for each capture.»; the «Not every technical field…» sentence is gone. Image 2 group 3 matches |
| R1 | «Same fields» labels need the successful-scan condition | applied | Image 3: «Same fields at every successful scan» (the article's table: «Consistent fields when scans use the same successful capture configuration»). Cover: label dropped (its list holds a Failed scan); the slot now says «Illustrative example» |
| R2 | Pose skeleton over the photo implies pose validation | applied with a change | Skeleton removed from both photos (Seedream edit of the same product photos, lines and green tint only). Pushed back on the reason: Real-Time Pose Validation is Live in `roadmap.md`. The skeleton goes because this card is the stored record, and R1-1 keeps pose flags out of the record |
| R3 | One record listed two captures | applied | Group 3 shows this record's values only (Success, Feb 10 · 08:52, 5d07…e3). The three statuses moved to a «Possible statuses» legend; the note says a Failed status shows up before review. The scan history stays on the cover, as a list |
| R4 | «Height: —» | applied | Empty underlined field |
| R5 | Text fix proposals must carry knock-on sentences | rule accepted | Process rule. The only text fix this round was Asel's own; it is complete |
| R6 | One date format | applied | «Feb 9» (no leading zero), «Mon D · HH:MM» on every timestamp, no year, across all three sets (fitness has no dates; GLP-1 uses «Mar 3 · 09:14») |
| R7 | Sub-line on step 1 only | applied («none») | Step 1 sub-line removed; the «The baseline comes first» chip keeps the point. Titles 28 → 31 px |
| R8 | Same plus-size photo twice, both on the problem side (editor's call) | applied | Image 1: a different photo, a clothed mirror selfie (face behind the phone, average build), generated with Seedream; phone logo removed. Image 3: no body at all, a chat attachment card («IMG_2041.jpg»). No photo is reused |
| R9 | Cover list resembles the Admin Panel | kept as is | Unlabelled, so it implies no general availability |
| R10 | Latest brief = source of truth | applied | This file states what it replaces; Publish pack 2 §8 should be marked «superseded» in the Doc (her Doc, so a note to Asel, not an edit) |
| Icons | (from the GLP-1 review, lesson 1) fingerprint icon for Scan ID | applied here too | Image 2 used a fingerprint for Scan ID; now `#` (Lucide hash). A fingerprint reads as biometric identity, which the anonymized-ID wording contradicts |

## Pre-delivery checklist (Asel's 11 points)

| Point | Cover | 1 Inputs | 2 Record | 3 Side by side | 4 Pilot |
|---|---|---|---|---|---|
| 1 Brief (Version 3 anchor, latest brief) | ✓ no anchor, featured | ✓ | ✓ | ✓ | ✓ |
| 2 Claims carry the article's condition | ✓ no claim label | ✓ | ✓ | ✓ «successful scan» | ✓ article's five steps + measures |
| 3 Every element Live (`roadmap.md`) | ✓ statuses Success / Failed / Pending (Admin Panel, Live) | ✓ no product UI | ✓ no overlay | ✓ | ✓ |
| 4 Data logic | ✓ list = scan history | ✓ | ✓ one record = one scan | ✓ one record | n/a |
| 5 Example data | ✓ IDs 7f3a…c2 / 2b9e…41 / 5d07…e3 | ✓ 182 lb, 179.4 lb | ✓ 5d07…e3, Feb 10 · 08:52 | ✓ same ID and time; BMI 28.7 = 178 lb at 5 ft 6 in | n/a |
| 6 Terminology, no dashes | ✓ | ✓ | ✓ 80+ body measurements; estimates; BMI and BMR calculated | ✓ | ✓ |
| 7 One date format, parallel cards | ✓ | ✓ | ✓ | ✓ | ✓ no sub-lines |
| 8 Representation | ✓ clinician only | ✓ clothed, average build | ✓ capture photos of the product model | ✓ no body | ✓ |
| 9 Availability labels | ✓ unlabelled | n/a | n/a | n/a | n/a |
| 10 Text and image agree | ✓ | ✓ | ✓ after Asel's Version 3 fix | ✓ | ✓ |
| 11 Files | ✓ | ✓ | ✓ | ✓ | ✓ 98–110 KB, new names, alts above |

Photo sources: cover = Pexels 5407253 (unchanged since round 1); image 1 chat photo = Seedream 5.5
(`seedream/prompts/chat-selfie.txt`, then `chat-selfie-nologo.txt`, phone logo patched by a local fill);
image 2 capture photos = `brand-assets/product-imagery/fitxpress/capture-person-and-phone.webp`, skeleton
and tint removed by Seedream (`front-clean.txt`, `side-clean.txt`), person unchanged.

## Round 1 (2026-12-08), superseded

`telehealth-documentation-scan-records-cover.webp`, `telehealth-body-data-three-input-formats.webp`,
`telehealth-scan-record-three-data-groups.webp`, `telehealth-fragmented-inputs-vs-structured-record.webp`,
`telehealth-documentation-pilot-five-steps.webp`. Do not upload them.
