# UI/UX pass

Phase 3, pass 5. The page already has structure and copy; this pass decides whether a buyer can
actually use it on the device they are holding.

---

## The rule that decides every conflict

**`DESIGN.md` wins.** Colours, type, spacing, radius, button shapes and imagery direction come from
the 3DLOOK design system, confirmed from the Figma export. A generic recommendation never overrides
it, however good it looks in isolation. A page that is beautiful and off-brand has failed, because the
buyer's first judgement is "is this the same company I was just talking to".

| Decided by `DESIGN.md` | Decided by this pass |
|---|---|
| Palette, Satoshi type scale | Layout and section rhythm |
| Spacing steps, radius scale, shadows | Which component carries which slot |
| Button shapes and fills, focus ring | Hierarchy and scan path |
| Imagery direction, the triangle motif | Accessibility and touch behaviour |
| Motion character | Loading and empty states |

`ui-ux-pro-max` is not installed in this project, and it is not needed: the tokens question is already
answered. If it is ever installed, never run it with `--design-system` for a 3DLOOK page — that flag
generates a fresh palette and type pairing, which is exactly what `DESIGN.md` already decides.

### The tokens, in short

Satoshi only — **Bricolage Grotesque and IBM Plex Sans are superseded and must never reappear**.
Electric blue `#143DFF` stays a single sharp accent, never a large fill; `#0F2ECD` on hover. Navy
`#050F40` carries hero, proof and CTA bands with a radial glow plus grain or a measurement-grid
texture — never a flat navy block. Radius: 4–5px buttons and inputs, 15px chips, 20px cards, 30–40px
large surfaces, pill for circular. Spacing only from the 2 · 4 · 8 · 12 · 16 · 20 · 24 · 32 · 40 · 48
· 60 · 80 · 96 · 120 scale; container `1200px`, padding `clamp(24px, 5vw, 80px)`. Focus ring
`#B1BDFF`, 3px, 2px offset. On navy, the primary CTA is a white button with dark text. Copy-paste
`:root` block is in `DESIGN.md` §13.

Proof moments lead with oversized numerals — the number is the hero. Prefer the three carrier assets
(3D body-scan render, guided-capture phone UI, admin panel in a browser frame) over icon grids.

### Composition references — Inspo MCP (optional)

Before building the HTML prototype, the right-hand column of the table above can be informed by real
shipped sites. The `inspo` MCP server (archive of ~830 production sites, connected 2026-10-02 in
local scope for interactive sessions in this repo only, so autonomous Conductor runs never see it)
answers "how do other sites lay out a stat strip, a comparison block, a demo CTA band". It is a
reference for **composition only**. If the tools are not available in the session, skip this step;
it never blocks the pass.

- **Budget:** `recommend(brief)` plus one or two `search_screens` / `find_examples_for_macrostructure`
  calls and `get_screen` on the 3-5 references you keep. `find_by_color("#143DFF")` returns sites
  that carry our accent (headroom.com, calendly, coinbase), which is useful for seeing how others
  keep electric blue a single sharp accent.
- **Ignore from every response:** `paletteSuggestion`, fonts, palettes and radii. On a navy + electric
  blue brief, `recommend` suggested neon green `#04f17e`; extracted palettes are unreliable (Linear's
  read as mustard `#b69a24`). Tokens come from `DESIGN.md`, always.
- **Ignore the text-only hero.** `recommend` often proposes the "Marquee" hero (type only, no
  imagery). `DESIGN.md` §1 says product over icons: our hero carries a carrier asset.
- **Expect thin vertical coverage.** On 2026-10-02 the archive had 9 `health` sites (mostly consumer
  wellness), 0 insurance and 4 `stat-led`. Use it for section patterns, never for "what healthtech
  looks like".
- **The brief leaves the building.** It goes to a third-party server. Describe the page type and the
  layout problem only: no client names, no internal numbers, nothing that is not already public.
- **Record what you used.** List the reference slugs in `workspace/pages/{slug}/log.md` and, if a
  layout choice came from one, say so in `fact-sheet.md`.
- **When the server is missing or thin for the vertical,** look by hand, with the same rules
  (composition only, tokens from `DESIGN.md`): Saaspo (`saaspo.com`, SaaS marketing sites, the
  closest to our problem), Lapa Ninja (`lapa.ninja`, browse one section type at a time: pricing
  blocks, hero sections), Land-book (`land-book.com`, landing pages by industry), Navbar Gallery
  (`navbar.gallery`, header patterns). Godly and Awwwards are agency showpieces with heavy motion:
  mood only, never a pattern for a B2B health page. Saaspo, Lapa Ninja and Land-book refuse `curl`
  from the VPS (429 / 403, checked 2026-11-28): open them in a browser.

The two composition rules the server sends with every `recommend` are checks in §4 below; they hold
whether or not the server was used.

---

## Review order — highest cost of failure first

### 1. Accessibility — blocking

- [ ] Contrast at least 4.5:1 for body text, 3:1 for large text and meaningful icons
- [ ] No light text over imagery without a scrim
- [ ] Visible focus ring on every interactive element; focus order matches visual order
- [ ] Alt text on every meaningful image; empty alt on decorative ones
- [ ] `aria-label` on icon-only buttons
- [ ] Every form field has a real `<label>` tied by `for` — the demo form especially
- [ ] Operable by keyboard alone, including the primary action and the FAQ accordion
- [ ] No `outline: none` without a `:focus-visible` replacement; the sticky header never covers the
      focused element
- [ ] `<button>` for actions, `<a href>` for navigation; no `<div>` or `<span>` with a click handler
- [ ] Anchor targets carry `scroll-margin-top` equal to the sticky header height
- [ ] Zoom never disabled: no `user-scalable=no`, no `maximum-scale=1`

A page that fails contrast or keyboard operation fails the pass outright. It is also a hard fail at
the blind judge, and for a company selling into US healthcare and EU enterprises it is a procurement
question, not a polish item.

### 2. Touch and interaction — blocking

- [ ] Touch targets at least 44×44 px, with spacing between adjacent ones
- [ ] Nothing important revealed only on hover — there is no hover on a phone
- [ ] Submit button disables and shows state during async work
- [ ] Errors appear next to the field that caused them, in plain language
- [ ] FAQ accordion opens on tap, and its state is announced
- [ ] `cursor: pointer` on anything clickable
- [ ] Decorative layers over content (scrim, navy glow, texture, full-bleed `::after`) have
      `pointer-events: none`; otherwise the button underneath looks live and does nothing
- [ ] Form inputs, selects and textareas at `font-size: 16px` or more; iOS Safari zooms the page on
      anything smaller and does not zoom back
- [ ] Inputs have the right `type` (`email`, `tel`, `url`), `inputmode`, `autocomplete` and a
      meaningful `name`; paste is never blocked
- [ ] `html{-webkit-tap-highlight-color:transparent}` and `touch-action: manipulation` on buttons
      and links, with an `:active` state on each to replace the feedback the browser gave
- [ ] A logo or testimonial carousel uses native `scroll-snap`, not a hand-rolled drag

### 3. Performance

- [ ] Images WebP with `srcset`, lazy-loaded below the fold, under 200KB where possible
- [ ] Space reserved for async content so nothing jumps as it loads
- [ ] Every `<img>` has explicit `width` and `height`; the hero image is `fetchpriority="high"` and
      never `loading="lazy"`
- [ ] Looping product motion is `<video autoplay muted loop playsinline poster>`, never a GIF; it
      stops under `prefers-reduced-motion`, and a loop longer than 5 seconds has a pause control
- [ ] `<link rel="preconnect">` for the font and asset domains
- [ ] `prefers-reduced-motion` respected — required by `DESIGN.md` §9
- [ ] Satoshi subset and preloaded; no layout shift when it swaps in

### 4. Layout and responsive

- [ ] Viewport meta present
- [ ] Hero complete in the first viewport at 1280×800: nav, H1, supporting line, primary CTA and the
      hero visual all visible without scrolling (`min-height: 100svh`, never a fixed height that
      overflows). At 375×667 at least the H1 and the primary CTA are above the fold; the visual may
      follow. H1 sized to 2-3 balanced lines; an oversized heading that pushes the CTA below the fold
      is the most common failure of a generated page
- [ ] Mid-page sections keep their block padding: a container's `padding` shorthand
      (`.wrap{padding:0 32px}`) silently zeroes `section{padding:96px 0}` on the same element. Give
      the container `padding-inline` only, and check that a mid-page section's computed block padding
      is not `0px`
- [ ] Body text at least 16px on mobile
- [ ] No horizontal scroll at 320px
- [ ] Comparison tables, accuracy tables and diagrams scroll inside their own container, not the page
- [ ] A comparison with four or more columns becomes one card per option under 960 px (table hidden, the
      FitXpress card first and highlighted), as on the fitness final (2026-10-07); the copy counts once
- [ ] Section rhythm from the spacing scale; no invented gaps
- [ ] A defined z-index scale rather than ad-hoc numbers

### 5. Typography and colour — inside the design system

- [ ] Line height 1.5–1.75 for body copy
- [ ] Line length 65–75 characters at desktop width
- [ ] Heading levels used for hierarchy, not for size
- [ ] Sentence case in headings, per the humanisation pass
- [ ] Colour never the only carrier of meaning
- [ ] `text-wrap: balance` on headings and short subheads, `text-wrap: pretty` on paragraphs; never
      `balance` on a paragraph
- [ ] `font-variant-numeric: tabular-nums` on stat rows, pricing, and numeric table columns
- [ ] `&nbsp;` between a number and its unit (`45&nbsp;seconds`, `1.5-2.0&nbsp;cm`) so the value
      never splits across lines
- [ ] Line height unitless, letter-spacing in `em`; text that wraps to three or more lines has line
      height 1.4 or more, even in a card
- [ ] Nothing lighter than weight 400 below 18px
- [ ] `overflow-wrap: break-word` wherever a long URL, email or ID could escape its container

### 6. Motion

- [ ] Scroll-reveal with stagger on section entry, subtle and precise — no bounce or overshoot
- [ ] Transitions ~150ms; hover lift `translateY(-1px)` on buttons
- [ ] Animate `transform`, `opacity` and `clip-path`, not `width` and `height`
- [ ] No `transition: all`, no `ease-in`, no entry from `scale(0)` — `DESIGN.md` §9
- [ ] Entries use `var(--ease)`; UI transitions ≤ 250ms, only reveals and product animation run longer
- [ ] Buttons and clickable cards have `:active { transform: scale(.97) }`
- [ ] Hover motion sits inside `@media (hover: hover) and (pointer: fine)`
- [ ] Menu, tabs and accordion use `transition`, not `@keyframes`; closing is faster than opening
- [ ] Stagger 30–80ms per item; nothing blocks clicks while it plays
- [ ] Reduced motion removes movement but keeps short opacity fades
- [ ] Watched once at 10% speed in DevTools → Animations
- [ ] Loading states are skeletons, never a blank region

### 7. Finish

Small things nobody names and everybody feels. None of them blocks; check them last.

- [ ] Nested radii are concentric: outer radius = inner radius + padding, taken from the nearest step
      of the `DESIGN.md` §5 scale. The same radius on a card and on the image inside it looks pinched
- [ ] A button with a trailing arrow has about 2px less padding on the icon side; the play triangle
      is shifted about 2px toward its point. Centred by the box, both look off-centre
- [ ] Screenshots and product images on a white or `--g50` background carry
      `outline: 1px solid rgba(0,0,0,.1); outline-offset: -1px`, so a light image edge does not melt
      into the page. `outline`, not `border`: it does not change the image size
- [ ] One entrance per section, cast by role: the heading moves first and furthest, supporting copy
      and CTAs follow with less travel, pills and badges only fade, the container and background
      stay still

---

## The 60-second scan test

Look at the page for one minute the way a stranger from the target vertical would, and answer:

1. What does this do, and for whom in my market?
2. What is the one action this page wants?
3. Why should I believe them — which number or customer did I actually notice?

If any answer takes longer than the minute, the problem is hierarchy, not copy. Fix it here rather
than sending it back to the writer.

---

## What this pass hands to the blind judge

The judge scores **Design and technical layer** without opening a browser, so `fact-sheet.md` states
plainly: measured performance, viewport widths checked, contrast results, whether keyboard operation
was verified manually, and which tokens came from `DESIGN.md` versus anything improvised. Unverified
items are reported as unverified, never as passed.

`⚠` Logo geometry, clearspace and minimum sizes are not in the current export. Request the brand-mark
asset kit before reproducing the triangle mark at small sizes — do not redraw it.
