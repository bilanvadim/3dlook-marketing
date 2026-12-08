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
