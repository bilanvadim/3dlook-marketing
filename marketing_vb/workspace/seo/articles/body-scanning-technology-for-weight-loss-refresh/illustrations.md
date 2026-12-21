# Illustrations: Body Scanning Technology for Weight Loss (Version 3)

Round 1, 2026-12-21. Built with the kit in `../_visual-src-2026-12-08/` (`gen_wlcover.py` → `wl-cover-sky.html`, `wl-cover-sky-og.html`, `wl-record.html`;
`python3 gen_wlcover.py && python3 build.py wl-cover-sky wl-cover-sky-og wl-record`).
Follows `illustration-guardrails.md` v1.1 and the round 3 kit rules (neutral in-body theme, text floor 28 px).

**Font:** rendered in Satoshi (official Fontshare download, installed in the session; font files not committed, per the ITF Free Font License).

| File | Placement | Alt text | Caption | Disclaimer on image | Illustrative values |
|---|---|---|---|---|---|
| `images/body-scanning-weight-loss-cover.webp` (1774×1158), from `wl-cover-sky.html` | Cover | Two illustrative 3D figures with waist rings beside a check-in chart where the weight line stays flat while the waist line falls | none | "Illustrative AI-generated 3D figures, not scans. Trend lines are an illustrative example." | Trend lines (no numbers) |
| `images/body-scanning-weight-loss-cover-og.webp` (1200×630), from `wl-cover-sky-og.html` | og:image (G33) | Two illustrative 3D figures with waist rings next to the headline "Progress the scale does not show" | none | "Illustrative AI-generated 3D figures, not scans." | none |
| `images/check-in-record-example.webp` (1200×1200), from `wl-record.html` v2 | After the Section 4 field list | Illustrative example of one check-in record with scan measurements, body composition estimates, weight with its source label, self-reported height, and calculated BMI | none | "Illustrative example. Composition values are estimates." | All values |

## What is on the final renders (G39)

- **Cover (Asselya's choice, 2026-12-21).** The light-figures layout on the light blue background of the hand-and-phone draft: white to light blue gradient with a soft blue glow behind the figures, navy headline, eyebrow "Weight-loss apps", subline "Body measurements, composition estimates, and a 3D record at each check-in"; two kit figures (`fit-baseline.png` woman, `glp-base2.png` man), grayscale, blue waist rings; white card "Check-ins" with Weight (navy, flat) and Waist (blue, falling), points 1 to 5, no values. Two different members, not a before-and-after pair (G29, G30); figure reuse from the fitness and GLP-1 sets is logged (G31).
- **Drafts not used:** navy, warm off-white, and hand-and-phone versions were tried on 2026-12-21 and left out of the repo (squashed commit, Vadim 2026-12-21).
- **Image 1 (dropped 2026-12-21).** The methods summary repeated the Section 3 table; at phone width its text was 5 to 6 px, while the HTML table reads normally. Removed with Asselya's agreement.
- **Image 2 (v2, 2026-12-21, square for desktop and phones).** Headline "One scan, each value labeled by type". Header: "Mar 9 · 7:40", "# 7f3a…c2". Group 1 Measured: waist 91 cm, hip 104 cm, 3D body model (product render `3d-body-models.webp`). Group 2 Estimates: body fat 30%, fat mass 25 kg, lean mass 57 kg. Group 3 Entered or calculated: weight 82 kg "Synced scale", height 174 cm "Self-reported", BMI 27 "Calculated". Footer "Illustrative example. Composition values are estimates." Cut from v1: eyebrow, the other-source-labels line, the change-from-baseline and capture-conditions strips (both stay in the article text). Every text 48 px or more (headline 60 px). Square format instead of 1774×1158 (G38), logged under G40, so one file reads on desktop and phones.

## Checks

- G5/G6: only Live outputs; every value type matches Version 3 Sections 3 and 4.
- G9: scan ID uses the hash icon. G10: no pulse or clinical icons.
- G12: exact disclaimer on the cover and og. G22: 25 + 57 = 82 kg; 25/82 = 30%; 82/1.74² = 27.1 → 27. No clinical reading implied. G23: whole units.
- G29/G30/G31: two different members side by side, no before/after pairing; figures reused from the fitness and GLP-1 sets (logged reuse).
- G44: one blue accent per image (waist rings and line on the cover; group badges on Image 2). G45: cover text 26 px or more; Image 2 text 48 px or more.
- G28: no em or en dashes; minus signs in "−3 cm" are U+2212; Oxford comma in the subline.
## Website checks (2026-12-21, one file per image)

- **Hub feed crop.** Cards show a centred 2.04:1 strip of the cover (y 144 to 1014 of 1774×1158). Logo, text, chart, figures and disclaimer sit inside y 170 to 990.
- **On-screen text size.** Cover: headline 35 px on desktop (700 px column) and 17 px on phones (343 px); subline, chart labels and disclaimer 11 to 13 px on desktop and 5 to 7 px on phones, accepted for a cover because the feed card and headline carry it. Image 2: all text 48 px or more in the 1200 px file, so about 28 px on desktop and 14 px on phones.
- **No separate phone images** (Asselya, 2026-12-21). Image 1 dropped instead of shrinking further.
- **Contrast (WCAG).** Lowest pair 5.9:1 on the cover; Image 2 grey #3A4163 on #F7F8FA 9.3:1, navy on white 18:1. All pass AA (4.5:1).
- **Files.** WebP q88: cover 1774×1158 about 91 KB, og 1200×630 about 49 KB, Image 2 1200×1200 about 78 KB. Kebab-case names, one alt text each.
- **Still to check on staging:** the featured-image crop on the article page and the link preview in LinkedIn or Slack.

## Section 5 (open suggestion, not built)

`brand-assets/product-imagery/fitxpress/3d-goal-visualization-card.webp` and `3d-progress-comparison-card.webp` are real
/pricing/ imagery for 3D Goal Visualization (Future Body) and 3D Body Progress. Two concerns before using them: they are
about 365 px wide (too small for a full-width image), and a current-state vs future-state pair with lower weight reads as
before/after framing (G30). Decision for Asselya.
