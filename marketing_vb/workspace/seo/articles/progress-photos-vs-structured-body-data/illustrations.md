# Illustrations: progress-photos-vs-structured-body-data

Round 3, 2026-12-23: new cover background and Satoshi on all three files. Concepts approved in the external review. Rebuild: `cd images/src && python3 render.py`. Sources are in `images/src/`; icons come from the shared kit.

| File | Placement | Alt text | Caption | Disclaimer | Illustrative values |
|---|---|---|---|---|---|
| `progress-photos-vs-structured-body-data-cover.webp` (1774×1158) and `-cover-og.webp` (1200×630) | Cover and og:image | Two loose progress photos of one person beside a check-in record card with body data fields | none | none: no simulated figure, no values | none |
| `progress-photo-upload-vs-guided-capture-paths.webp` (1200×1200) | After "What it leaves open" | Two paths for a check-in image: conventional photo upload and FitXpress guided capture with a dated record | none | none | none |

## What is on the renders (G39)

- **Cover.** Logo; "From Photos to Comparable Body Data"; "Progress records in virtual weight-loss programs"; two tilted photo prints; card "Check-in record" with Waist and hips (Measured), Body fat (Estimate), BMI (Calculated), Date and time (Logged), Scan ID (Logged).
- **Image 1.** "Two ways a check-in image enters the record". Conventional photo upload: Photo chosen by the patient, Image file, Visual review. FitXpress guided capture: Live front and side photos, Dated record with scan ID, Program review. Below both: "Identity check: set by the program".

## Deviations from the brief (G40)

1. Cover: photo prints of a real person replace the flat silhouettes, and there is no hand with a phone. The body composition cover, published on December 22, already uses that hand photo.
2. Background: soft teal (#B9E0DD to #6FB4B3), outside the blue palette in `DESIGN.md`. Asselya chose it from three options (bright blue, soft teal, warm stone) shown beside the five previous covers: two pale blue, three navy. Earlier versions: pale green (too close to the previous covers) and apricot (did not suit the brand).
3. Image 1 is square, so one file reads on desktop and phones.
4. Font: Satoshi on all three files since round 2. The font files are not in the repository.

## Photo sources (G32)

`front-clean.jpg` and `side-clean.jpg` come from the shared kit: real product capture photos from `brand-assets/product-imagery/fitxpress/`, with the pose skeleton and green tint removed by a Seedream edit (kit README, round 2). Resized here; no other change. Also used in the telehealth documentation article (reuse logged, G31).

## Checks

- G7: no product screen. The record card is generic and holds field names only.
- G9: the scan ID uses a hash icon. G14: every field carries its type.
- G22, G27: no values. G29, G30: one person, two views, no before-and-after pair.
- Hub feed crop (y 144 to 1014): logo, text, photos, and card fit inside it.
- 343 px: the headline and Image 1 read clearly. The cover's field labels are small there; the headline carries the cover.
- Still to check on staging: the featured-image crop and the link preview.
