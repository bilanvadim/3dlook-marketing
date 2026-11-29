# Visual sources (v2, 2026-11-28)

- Covers: base photos from Pexels (free Pexels license, no attribution required; modifications allowed): wellness = Pexels photo 7669732, biometric = Pexels photo 8088865. Edited with Seedream 5.5 via oo (`fusion-api`): the phone screen now shows an unbranded body-scan guide; the biometric flat-lay gained a phone and an unbranded home blood test kit. Title and logo overlaid in `covers2.html`.
- Diagrams and cards: HTML (`visuals.html` / `bio.html`), Satoshi + #143DFF, icons from Lucide (ISC license, lucide-static 0.460.0).
- Figure on the biometric measure card: AI-generated illustrative 3D figure (Seedream 5.5), not a scan.

- Review fixes (2026-11-28): garbled micro-text on the phone button painted out (wellness); phone-screen blob and cuff markings incl. a partial brand name removed by a second Seedream edit (biometric); waist ring redrawn as a semi-transparent fading tape arc, hidden behind the arm on the side view; Lucide icons on the API/SDK diagram; component cards restacked.

## v3 cover (2026-11-29): real FitXpress screen, no generated UI

Vadim: the generated phone screens looked weak. The flat-lay photo stays (Pexels 8088865 + the earlier Seedream edits for the phone and kit); only the phone screen changed. It is now the **real FitXpress «Check out your results» screen**, rendered from Kristina's 3DLOOK website Figma file `nSO7lnnQqCaTRokR841Ew1`, node `5004:4380`, via `oo connector run figma --action render_images` at scale 4. The numbers on it are illustrative UI, never quoted in copy.

`phone-screen/`: `quad3.py` floods the screen opening inside the bezel (`b-open.png`) and fits its edges by tangent direction; `comp.py` warps the screen in with shading and white balance taken from the original screen. Config: `b.json`; `b-cover-crop-before.jpg` is the v2 crop. File renamed to `what-is-a-biometric-screening-phone-scan-results-cuff-kit.webp`, so a Media Library copy of the old cover is never reused.
