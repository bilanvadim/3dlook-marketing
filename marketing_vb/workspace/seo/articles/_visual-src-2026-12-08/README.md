# Visual sources: fitness refresh, Telehealth Documentation, GLP-1 Progress Record (2026-12-08)

Illustrations promised to Asel on 2026-12-03 for the three articles that wait only for images.
Style follows Kristina's published article banners (light frosted-glass cards on a soft blue
gradient, navy radial-glow covers with 3D figures or photo + glass data panel), not our earlier
flat cards. Format 1774×1158 (2× her 887×579 banners), WebP q88.

## Build

`python3 build.py <name> [...]` inlines the Lucide icons from `icons/` (lucide-static 0.460.0, ISC),
renders `<name>.html` with headless Chrome at 1774×1158 into `_build/<name>.png` (git-ignored).
Satoshi is loaded from `~/.local/share/fonts/satoshi/`. Three pages are generated first:
`gen_fitcover.py` → fit-cover.html, `gen_glpsites.py` → glp-sites.html, `gen_glpentries.py` →
glp-entries.html (figure positions and ring arcs are computed from the avatar alpha masks).
WebP export: PIL `save(..., 'WEBP', quality=88, method=6)` into each article's `images/`.

## Image sources and licences

- 3D figures `assets/fit-base.png`, `fit-baseline.png`, `glp-base2.png`: Seedream 5.5 via
  `oo connector run fusion-api --action doubao_text_to_image_seedream_generate`, transparent
  background. Prompts in `seedream/prompts/`. `fit-baseline` = `fit-base` as reference, body
  slightly fuller; `glp-base2` = `glp-base` with a featureless head. Illustrative, not scans,
  not FitXpress output; every image that shows them says so.
- Telehealth cover photo `assets/tele-cover-photo.jpg`: Pexels photo 5407253 (Tima
  Miroshnichenko, free Pexels licence), background replaced with a navy backdrop and recomposed
  to landscape by Seedream 5.5 (`seedream/tele-cover.req.json`). The person is unchanged.
- Chat photo `assets/chat-photo.jpg`: crop of Pexels photo 8433395 (free Pexels licence).
- `assets/front-crop.png`, `side-crop.png`, `3d-body-models.webp`: real product imagery from
  `brand-assets/product-imagery/fitxpress/` (capture-person-and-phone.webp, 3d-body-models.webp).
- No generated phone UI anywhere (feedback_article_visuals_quality).

## Canon held on the images

- Telehealth record card, group 3 = processing status (Success / Failed / Pending), timestamp,
  scan ID only (R1-1, same as the GLP-1 record). No quality or pose flags, clothing
  classification, face-obfuscation or request metadata.
- No compliance claims, no accuracy figures. Values on the two "filled" records (GLP-1 entries,
  telehealth fragmented vs structured) are labelled "Illustrative example"; body composition
  is labelled estimate, BMI calculated.

## Round 2, 2026-12-10 (Asel's review of all three sets)

Decisions per item are in each article's `illustrations.md`. What changed in this folder:

- `build.py` reads an optional `<meta name="size" content="WxH">` (og 1200×630, mobile journey 1080×1920).
- Fitness: `warp_waist.py` → `assets/fit-checkin.png` (check-in waist ~13% narrower than baseline,
  torso-only row warp, arms untouched); `gen_fitcover.py` reads ring ends from the masks;
  `gen_fitcover_og.py` + `fit-cover-og.tpl.html` (social version); `fit-journey.html` rebuilt (example
  label, no sequence, white Pro card with tag, larger type, no footer); `fit-journey-mobile.html` (vertical).
- Telehealth: `assets/front-clean.jpg`, `side-clean.jpg` = the product capture photos with the pose
  skeleton and green tint removed (Seedream edit, `seedream/prompts/front-clean.txt`, `side-clean.txt`);
  `assets/chat-selfie.jpg` = Seedream mirror selfie (`chat-selfie.txt`, then `chat-selfie-nologo.txt`;
  the faint phone logo left after the edit was filled locally). `chat-photo.jpg`, `front-crop.png`,
  `side-crop.png` are no longer used. Scan ID icon: `hash` instead of `fingerprint`.
- GLP-1: `make_silhouette.py` → `assets/glp-silhouette.png` (flat outline from the alpha mask of
  `glp-base2.png`) for image 1; cover and entries edited in place.
- `seedream/gen.py` accepts a local image as a reference (sent as a JPEG data URI). Raw Seedream output
  goes to `_gen/` (git-ignored).
- Image text rules checked on every page: no em or en dashes, dates «Mon D · HH:MM» without leading zero
  or year, «Illustrative example» on every image with values.

## Round 3, 2026-12-11 (Asel's three review files)

Decisions per item are in each article's `illustrations.md` (round 3 section, review copied verbatim next to it).
What changed in this folder:

- `common.css`: `.neutral` theme for in-body diagrams (white to light grey, navy and #3A4163 text), `.ncard`,
  `.ntile` (`.accent` = the one blue tile), `.nfoot` (28 px). Text floor: 24 px any text, 28 px for claims,
  disclaimers and labels, at 1774 px wide. `.light` and `.glass` are no longer used by any page.
- Fitness: cover and og figures neutral (grayscale, dark drop shadow, no halo), larger labels; journey without
  card descriptions, blue only on «Creates a scan record».
- Telehealth: all four diagrams on `.neutral`; record card without header chips and status legend, calculator
  icon; side by side with the claim as the record's second line; cover label on a dark pill; new
  `tele-cover-og.html` (1200×630).
- GLP-1: cover chips neutral, badges blue; `make_silhouette.py --neutral` → `assets/glp-silhouette-neutral.png`
  for image 1 (thicker callouts, blue rings); entries with 10 rows (timestamp + Scan ID in the header line,
  paired circumferences); new `glp-cover-og.html` (1200×630).
- New icon: `icons/calculator.svg` (lucide-static 0.460.0, ISC).
- Check before delivery: every image scaled to 700 px (article column on a 1440 desktop) and 343 px (phone).
