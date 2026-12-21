# Illustrations: body-composition-testing-hub-refresh

Rules: project doc `claude/illustration-guardrails.md` v1.1. Cover plus one image (limit: cover plus at most two). Rendered (round 3, 2026-12-21): the final files and alt texts are in the next section; the brief and the round notes below are history.

## Final set (round 3, 2026-12-21): use these rows

| File | Placement anchor | Alt text | Caption | Disclaimer | Illustrative values |
|---|---|---|---|---|---|
| `images/body-composition-test-methods-cover.webp` (1774×1158) + `images/body-composition-test-methods-og.jpg` (1200×630, og:image) | under H1 | A hand holding a phone that shows front and side views of an illustrative 3D body figure, next to the title Body Composition Testing. Illustrative AI-generated 3D figures, not scans. | none | "Illustrative AI-generated 3D figures, not scans." (on the image) | none |
| `images/body-composition-methods-information.webp` (1774×1158) | under the comparison table | Matrix of seven body composition methods and the information each one reports, from whole-body fat estimates to body shape records | none | footer "Body composition results are estimates." | none |

Rebuild: `cd images/src && python3 cutout.py && python3 compose_phone.py && python3 render.py bct-cover bct-cover-og bct-methods-matrix` (Satoshi in `/home/vadim_prod/.local/share/fonts/satoshi/`), then export WebP q88 / JPG q88. Generated PNGs are not kept in the repo. Everything below is the history of the brief and the three rounds.


| File | Placement anchor | Alt text | Caption | Disclaimer | Illustrative values |
|---|---|---|---|---|---|
| `body-composition-test-methods-cover.webp` (1774×1158) + og crop 1200×630 | under H1 | A hand holding a phone with front and side silhouettes, surrounded by labels for six body composition test methods | none | none needed (flat silhouettes, no scan) | none |
| `body-composition-methods-information.webp` (1774×1158) | under the comparison table | Matrix of seven body composition methods and the information each provides, from regional detail to body shape records | none | none | none |

## Brief checks

- G7: no product UI; the phone icon shows two flat silhouettes only. G9/G10: no fingerprint, face, ECG or pulse icons; the DXA icon is a scan table, not a clinical monitor.
- G12: silhouettes are flat icons, not simulated scans; no disclaimer required. If a designer renders figures, add "Illustrative AI-generated 3D figure(s), not a scan/scans." and log it (G40).
- G13/G14 (Version 2 concept, external review): Image 1 is a matrix of methods against information types (whole-body fat estimate, regional detail, bone, circumferences, body shape record); filled dots only, no values; footer "Body composition results are estimates." keeps the article's estimate category.
- G20: grid, no connecting arrows (the article gives no order of methods).
- G44/G45: neutral grays, one blue accent (#143DFF); text at least 28 px in the 1774 px source; check at 375 px.

## Version 2 notes (2026-12-21)

- External review approved the cover concept; Asselya's new cover direction (real hands or people, product imagery, light backgrounds, `wl-cover-photo.html`) arrived the same day. Pick one before rendering.
- FitXpress block image kept: the reviewer's alternative would show product output on screen (G7; white-label rule).

## Second review (2026-12-21, 9.2/10)

- Cover: switched to the 12-21 direction (reviewer agreed). Light blue background, real hand and phone (stock photo, source ID logged per G32), generic phone frame with flat silhouettes (no product screen, G7), six equal method chips, headline "Body composition tests, compared". Template: `wl-cover-photo.html` from the weight-loss patch (not yet in origin). Hub feed crop: keep text inside y ~170-990.
- Image 1: filled dot = standard output, hollow dot = depends on device or model (some BIA devices give regional estimates; not every 3D system gives body composition estimates). Legend on the image (G13, G17).

## Render round 1 (2026-12-21)

Files in `images/` (sources and scripts in `images/src/`: `cutout.py`, `compose_phone.py`, `render.py`, `bct-cover.html`, `bct-cover-og.html`, `bct-methods-matrix.html`).

| File | Placement anchor | Alt text | Caption | Disclaimer | Illustrative values |
|---|---|---|---|---|---|
| `body-composition-test-methods-cover.webp` (1774×1158, 66 KB) + `body-composition-test-methods-og.jpg` (1200×630) | under H1; og:image | A hand holding a phone that shows two flat body silhouettes, next to labels for six body composition test methods | none | none (flat silhouettes, see G12 note) | none |
| `body-composition-methods-information.webp` (1774×1158, 68 KB) | under the comparison table | Matrix of seven body composition methods and the information each one reports, from whole-body fat estimates to body shape records | none | footer "Body composition results are estimates." | none |

**What is on the renders (G39).** Cover: 3DLOOK logo; headline "Body composition tests, compared"; six equal white chips "DXA", "BIA", "Air displacement", "Calipers", "Tape", "3D scan"; a real hand holding a phone with a white screen and two flat navy-grey silhouettes (front and side) on a thin ground line; light blue background. Image 1: title "What each body composition method reports"; rows DXA, BIA, Air displacement, Underwater weighing, Skinfold calipers, Tape measurements, 3D body scanning; columns Whole-body fat estimate, Regional detail, Bone, Circumferences, Body shape record; legend "Standard output", "Depends on the device, model, or equation", "Not reported"; footer "Body composition results are estimates."

**Matrix values, from the article text (G2, G6):** DXA: fat, regional, bone. BIA: fat. Air displacement and underwater weighing: fat. Skinfold calipers: fat hollow (only if an equation is applied), regional filled (fold thickness at set sites). Tape: fat hollow (US Navy equation), circumferences filled. 3D scanning: fat hollow (systems with prediction models), circumferences and body shape record filled.

**Photo and figures (G32).** Hand and phone: Pexels photo 8217463 (free Pexels licence), the same crop the wellness article cover uses (`2026-11-28-top-mobile-body-scanning-software-wellness-apps/images/src/phone-screen/pexels-8217463-crop.jpg`). Edits: background removed (`cutout.py`, background model plus GrabCut) and replaced by the light blue gradient; nothing on the hand or phone changed. Screen: blank in the photo; two flat silhouettes added (`compose_phone.py`) from the alpha masks of the illustrative AI figures `bio-fig-front.png` and `bio-fig-side.png` (biometric article, Seedream 5.5), filled flat #3A4163 with no shading. No product UI (G7).

**Deviations (G40).**
1. Chips sit in a 3×2 grid under the headline, not floating around the phone: around the phone they overlapped the hand or fell below 28 px. Equal weight kept.
2. BIA "regional detail" is not marked. The brief's example (regional estimates on some BIA devices) is not in the article, so the image would add a fact (G6). Restore it with a hollow dot if the article gets that sentence.
3. Legend says "Depends on the device, model, or equation" (brief: "device or model") because calipers and tape give a body fat figure only when an equation is applied, as the article says.
4. G12: flat silhouettes carry no disclaimer, as briefed (open note C4: no agreed wording for flat silhouettes). They come from AI figures but show no 3D shading.
5. Photo reuse: the same stock photo as the wellness cover (different hub, different background colour and screen). Logged per G31; swap if Asselya wants a different hand.
6. Font: Satoshi is not installed in the cloud session; this round renders in DM Sans as a stand-in. Re-render after installing Satoshi to `/home/vadim_prod/.local/share/fonts/satoshi/` (`python3 render.py bct-cover bct-cover-og bct-methods-matrix`), then re-export.

**Website checks.** Hub feed crop (y 144-1014): logo at y 190, chips end at y 820, phone inside. 700 px: all text readable. 343 px: cover readable; on the matrix the dots read clearly, labels are about 6-7 px (limit noted; one file per image, no phone version). Contrast: navy #050F40 and #3A4163 on white or light blue, above 4.5:1. Sizes 66 KB and 68 KB WebP, og 83 KB JPG.

## Round 2 (2026-12-21, Asselya: the flat silhouettes looked too plain)

- Phone screen: the flat fills are replaced by the shaded front and side 3D figures they came from (`bio-fig-front.png`, `bio-fig-side.png`, biometric article, illustrative AI figures, Seedream 5.5), toned slightly cooler, on a soft grey-blue screen gradient with a contact shadow (`compose_phone.py` → `hand-phone-figures.png`). Finger and notch stay on top. No product UI (G7).
- G12: shaded AI figures now carry the agreed disclaimer on the cover and og, exactly "Illustrative AI-generated 3D figures, not scans." (26 px at 1774, 18 px at 1200; inside the hub feed crop at y 930). Cover alt text: "A hand holding a phone that shows illustrative front and side 3D figures, next to labels for six body composition test methods. Illustrative AI-generated 3D figures, not scans."
- Font: Satoshi installed in the session (fonts not committed), all three images re-rendered; deviation 6 above is closed.
- Sizes: cover and matrix WebP, og JPG, all under 110 KB.

## Round 3 (2026-12-21, Asselya: screen figures still too plain; cover title should match the article)

Note: round 2 (commit 723130b2, shaded biometric figures) was made by a parallel session in the same workspace; this round replaces its screen content and headline and keeps its Satoshi install and G12 disclaimer.

- **Phone screen:** front and side 3D figures from the body fat percentage article ("What different body fat percentages look like"), raw Seedream 5.5 base image `body-fat-percentage-merge-refresh/images/src/ai-v2/raw/f-25.webp` (no label or logo in the raw file), copied as `bf-f-25-raw.webp`. Figures cut out of the grey studio background (`compose_phone.py`: background model plus GrabCut, floor shadows dropped, gap between the legs kept), set on a light grey studio gradient with soft contact shadows, inside the phone's blank screen. Finger and notch stay on top. No product UI (G7). Reuse of the body fat article's figure logged (G31); our article links to that page.
- **Headline:** now the article title, as Asselya asked: "Body Composition Testing:" with the subtitle "DXA (DEXA), BIA, 3D Scanning, Tape and Calipers Compared", same wording and title case as the H1 (no serial comma, as in the H1). G19 (no H1 word for word on a cover) is overridden by the article owner; logged here (G40). The six method chips are removed because the subtitle names the methods.
- **Disclaimer (G12):** "Illustrative AI-generated 3D figures, not scans." (26 px at 1774, 18 px at 1200), inside the hub feed crop at y 910.
- **Cover alt text:** "A hand holding a phone that shows front and side views of an illustrative 3D body figure, next to the title Body Composition Testing. Illustrative AI-generated 3D figures, not scans."
- **Render:** all three images in Satoshi. Cover 65 KB WebP, matrix 69 KB WebP, og 79 KB JPG. 343 px: title and subtitle readable; the disclaimer is about 5 px there (feed-size limit noted, G35).
