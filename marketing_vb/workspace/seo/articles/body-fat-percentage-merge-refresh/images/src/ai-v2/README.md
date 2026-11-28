# Body-fat figures v2 (2026-11-28)

AI-generated with Seedream 5.5 (`fusion-api.doubao_text_to_image_seedream_generate` via oo), replacing the MakeHuman v1 set (archived in `../v1-makehuman/`) after Vadim found v1 too simple.

- `prompts/m-base.txt`, `f-base.txt`: the base front + side image per sex (m-base = men 15%, f-base = women 25%), generated with the first test image as a style reference.
- Every other level: `prompts/<sex>-<level>.txt`, generated with the base image as the reference so pose, camera, light, clothing and material stay the same; only body composition changes.
- `gen.py`: one generation + download. `bf2.html`: the composer (lineups, cover, per-level overlays with labels), rendered with headless Chrome; all text is overlaid in HTML, never generated.
- Captions say: illustrative AI-generated 3D figures, not scans of real people, levels approximate (claim BF-008).

- Seam fix (2026-11-28 review): the generated front+side images had a background tone seam at x≈768; the band x 620–1020 is re-filled per row by interpolating the background between its edges (figures never enter that band), texture kept except on the seam line.
