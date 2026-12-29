# Homepage (/) — log

Start here: `spec-2026-10-21.md` (Ukrainian), then `page-2026-10-21.md` (copy, EN) and `page-2026-10-21.html` (prototype).

## 2026-10-21 · v1

**Request (Vadim):** a new homepage that meets current standards and routes visitors through the site; 3 products today, more coming, so adding a product must be easy; study how others solved it; SEO and AEO; the old Figma homepage as a reference. Mid-task: «врахуй наш план і ранбук загальний по сео».

**Inputs:** Assel's Doc 1YuYdX… §«Главная страница и карта запросов» (agreed 10-12: title, H1, card grid, query map, what to drop from Figma); SEO plan 09-25 (§1.1a, §1.6, §5, §9); phase-0 runbook (0.2, 0.5, 0.7, 0.8, 0.9, 0.10); dev TZ (P0-3, P0-4, P1-3, P1-7, P2-1, release /fitxpress/); `site-inventory.md`, `landing-map.md`, `proof-points.md`, `accuracy-formulations.md`, `compliance.md`, `tech-spec.md`, `DESIGN.md`; live 3dlook.ai (/, /mobile-tailor/, /wrist-measurement/, /technology/, /about-us/, llms.txt) fetched 21.10; Figma file yQlvzqLeCJAAQjaHSKIduC, canvas 970:248 (frames 970:250, 5465:2044, 5982:7988) via `oo connector run figma`.

**Research:** `research-world-examples-2026-10-21.md` (18 live homepages); `research-seo-aeo-standards-2026-10-21.md` (Google, schema.org, web.dev, W3C, crawler docs). It changed three things in the spec: FAQ rich results are gone since 2026-05-07 (FAQPage markup now optional); GPTBot is training-only, so its 403 is not a release blocker (OAI-SearchBot serves ChatGPT search and gets 200); llms.txt instruction lines must become plain facts.

**Checks run:** `detect-ai-tells.py --channel page` on the copy: 0 hard bans, density 0.0; remaining flags are deliberate (H1 without a product name on a company page; GLP-1, IDs, IEEE left unexpanded). Prototype screenshots (jpeg in this folder): 1440 full page, 1440 with the Use cases menu open, 1280 stress test (6 cards), 390 full page; no horizontal scroll at 390 after the grid `min-width:0` fix; hero + CTA inside 1280×800.

**Not done / waiting:** open items O-1…O-10 in the spec (Wrist card with Sales, head/hand card, awards, logos, privacy scope for MT/Wrist, new form, Sign in, /developers/, visuals, comparison table). Nothing committed or sent.

## 2026-10-21 · Figma

Prototype imported into Figma as editable layers (no screenshot images): https://www.figma.com/design/6qdzFiKR1VWXYrD4zciVyK (file «3DLOOK Homepage v1 (2026-10-21)», 3Dlook inc org). One page «Homepage v1 (2026-10-21)» with two 1440 px frames: `2:2` homepage with the 3 live products, `3:2` stress test with 6 products (2 fictional, layout check only). Imported with the official Figma plugin (`html_to_figma`) from a static render of `page-2026-10-21.html` (prototype bar and notes removed, step numbers as text, closed FAQ answers hidden).

Known gaps: Satoshi is not available to the Figma agent, so text is set in Inter (swap the font in Figma, or upload Satoshi to the org fonts); layers are plain frames and text, not 3DLOOK-website components; no mobile frame yet (see `screenshot-390-full.jpeg`).

## 2026-10-22 · new navigation, interactive Figma prototype, hero motion

Vadim approved the site-architecture rules («ок», then «все роби»): see `../site-architecture/architecture-2026-10-22.md`.

- **Prototype header replaced** with the approved navigation: Products · Industries · Pricing · Resources · Company + `Log in ▾` (FitXpress Admin Panel, Mobile Tailor) + Book a demo; menus render from the registry (`family`, `login`, `allUseCases` added); use-case labels now match the menu (Telehealth and digital health, BMI verification for online pharmacies, Fitness apps, Uniforms and protective equipment), also in `page-2026-10-21.md`. Screenshots refreshed (1440 full, 1440 Industries open, 390 full; no horizontal scroll at 390).
- **Figma file 6qdzFiKR1VWXYrD4zciVyK rebuilt.** Page «Homepage v1 + navigation (2026-10-22)»: `12:2` desktop (start of flow «Desktop: homepage and menus»), `14:2`–`18:2` menu-open states (Products, Industries, Resources, Company, Log in), `19:2` mobile 390 (start of flow «Mobile: homepage and menu»), `20:2` mobile menu, `13:2` stress test. 38 click interactions: header buttons switch states with Smart Animate 0.25 s, the active button or a click elsewhere closes, «See all products» scrolls to the products block, Menu slides the mobile menu in and out. Old frames `2:2`, `3:2` deleted.
- **Gotchas:** overlay position is read-only in the Plugin API (overlays would open centred), so menus are separate state frames; html_to_figma ignores z-index and draws later DOM siblings on top, so in each state frame the hero was set to absolute and sent behind the header; mobile frames need the media queries unwrapped and `clamp(…vw…)` resolved before import, because the importer renders at desktop width.
- **Hero motion:** page «Hero motion (2026-10-22)», frame `21:2`, 3.2 s timeline (TextStagger by word on the H1, scan line `26:111` sweeping the phone screen, keypoints, results card, rows and tiles staggered). Exported and checked frame by frame: `hero-motion-2026-10-22.mp4`. Timing table for the developer: spec §13.

## 2026-10-22 · Vadim's answers on login, eBooks, head/ring, Satoshi

- **No header login.** FitXpress has no public admin login (credentials are given to some clients separately). GA4 (07-22…10-21): zero clicks from the site to `mtm.3dlook.me`. Header «Log in ▾» removed from both prototypes and from the Figma file (buttons in 6 frames, the Log in state frame `18:2`, the mobile-menu row); «Mobile Tailor login» added to the footer legal row (desktop, stress, mobile frames). Registry `login` = public cabinets only.
- **eBooks:** three on the site; the Resources item points to `/content-hub/category/ebooks/`, which today lists only «The Digital Health Revolution» (Asel to categorise the rest, architecture A-5).
- **Head and ring:** 2027, the product team is still exploring; the hidden extra card no longer names them («Other body measurements»).
- **Satoshi:** not available to the Figma agent (0 of 1,938 font families; `loadFontAsync` fails), while the old website file uses it on ~2,100 text layers, so it is installed locally by designers, not uploaded to the 3Dlook inc org fonts. An org admin must upload it; then the import can be switched to Satoshi in one script.
- **Satoshi done (later on 10-22):** Vadim got a Full seat and admin role in 3Dlook inc and uploaded Satoshi (10 static styles) to the org fonts. All Inter text in the Figma file switched to Satoshi with the same weights: 791 text layers on «Homepage v1 + navigation», 20 on «Hero motion» (H1 animation kept). Visual check: no clipped text.

## 2026-10-22 · v2 (Vadim's 7 points)

Product colour coding on a dark base (FitXpress blue, Wrist violet, Mobile Tailor monochrome), interactive hero «one scan, three products» (auto-cycles every 4 s, tile hover switches, wrist zoom), shorter hero with three proof chips, use-case and accuracy/privacy blocks removed (to product pages), new integration block from the telehealth demo deck (slide 14), latest Content Hub posts. Details and open items O-11…O-14: spec §14. Files: `page-v2-2026-10-22.{md,html}`, `hero-v2-interactive-2026-10-22.mp4` (browser recording via CDP screencast + ffmpeg), `screenshot-v2-*`.

Figma page «Homepage v2 (2026-10-22)» (`43:2`): `49:2` desktop, `50:2`/`51:2`/`52:2` hero lenses (auto-advance after 4 s with Smart Animate 0.8 s, tiles click through; flow «v2 hero»), `53:2` mobile. Importer lessons: embed Satoshi as base64 @font-face (the importer fetches no external fonts, so the layout came out with fallback metrics and the H1 broke into 5 lines); an inline `<span>` inside the H1 becomes separate text frames (import the H1 as plain text, then `setRangeFills`); SVG `clipPath` with several shapes and viewBox changes are lost, so the hero figure was rebuilt in Figma with `createNodeFromSvg` from the same geometry.

## 2026-10-22 · Vadim's answers on v2 + the 3D hero

- «No integration fee» is true for Wrist Measurement too → `pricing.md`; spec O-11 closed.
- Product colours added to `DESIGN.md` §2 «Product colour coding» and `:root` (O-12 closed).
- Removed content goes to product pages (O-14 agreed).
- 3D hero (O-13): «може десь скачаєш 3д модель стандартну і все сам зробиш?» → `page-v2-3d-2026-10-22.html` with the MakeHuman base mesh (body group, CC0 1.0, verified in the repo licence and the OBJ header), quantized by `tools/make-hero-mesh.py` into `hero-body-mesh.json`; WebGL scan-line shader, cross-section rings, tape lines, wrist camera; SVG fallback. Recorded: `hero-v2-3d-2026-10-22.mp4`. Production: swap in a body generated by the 3DLOOK model.

## 2026-10-22 · v2.1: Asel's review

Asel replied in the homepage thread in #marketing (C0C0TBSM90E, thread ts 1792665157.412819) with 8 points and a ChatGPT rebuild «v5», saved here as `asel-review-v5-2026-10-22.html`. Vadim: «оціни їх та внедри ті що мають сенс». Every point was checked against Vadim's v2 decisions, architecture A-1, the wrist claims registry and the live site; the verdict per point is in spec §15.

- **Taken:** audience-first hero tiles (phones: tiles before the visual); three equal product cards; «mobile» product labels; no «same capture and body model for every product» claim (new FAQ «Do all 3DLOOK products use the same scan?»); FitXpress returns + Smart Scales and Body Progress; Mobile Tailor returns + dashboard, scan links, widget, and «Start a 7-day trial» → `/pricing/`; 3-step flow with the customer/3DLOOK sides kept; one Safariland case line; a pinned guide + the 2 latest posts (also fixes stale posts); clinical trials and occupational health in the FitXpress column via Content Hub posts until landings ship; full footer list; scrollable mobile menu; audience-first form options.
- **Not taken:** «Use cases» label (A-1), «Mobile body scanning» title (tracked «3d body scan» keys), longer hero text, «AI Wrist Measurement» name (OQ-10), wrist «under 10 seconds» (CLM-PERF-002 unverified), wrist «embed guided capture» (no wrist SDK, CLM-CAP-006), the Validation & trust block (Vadim's point 5), duplicate-URL menu items.
- **Own fix found on the way:** v2 said «API and SDK delivery» for Wrist; the wrist claims registry rejects SDK, so the card now says «delivery through an API».
- Files: both prototypes (`page-v2-2026-10-22.html`, `page-v2-3d-2026-10-22.html`), copy `page-v2-2026-10-22.md` (status draft-v2.1), spec §15, screenshots `screenshot-v2-1-*`. Figma page «Homepage v2» not updated yet.
- **Vadim's answers (later on 10-22):** title keeps the key; longer hero not taken; «AI Wrist Measurement» name and «Processing in under 10 seconds» approved (recorded in the wrist repo: D-065, CLM-PERF-002 APPROVED, OQ-10 partly resolved), applied everywhere on the page; Validation and trust block back in Asel's form (`id="validation"`, three link cards + note + the Safariland case card moved up from under the client logos). Industries vs Use cases: recommendation «Industries» given in chat, A-1 unchanged. Screenshots `screenshot-v2-1-*` re-taken. Detector 0 hard bans; wrist lint only the old #28 comment hit.
- **SDK for Wrist (Vadim, 10-22: «sdk згадуємо для вріста. він вже є»):** wrist repo D-066, CLM-CAP-006 APPROVED; the homepage says «API and SDK delivery» on the Wrist card again and the SDK FAQ answer has no «for body scanning» caveat. The «own fix» above is reverted.
- **Figma v2.1 (10-22):** new page «Homepage v2.1 (2026-10-22)» (`63:2`): `64:2` desktop 1440 and `65:2` mobile 390 imported from the v2.1 prototype (Satoshi embedded, H1 phrase coloured with `setRangeFills`, the hero figure swapped for the vector figure from v2); `63:3` / `63:251` / `63:507` hero lens frames cloned from v2 with their 4 s auto-advance reactions remapped and the tiles switched to industry-first (titles 18 px so the arrow keeps its gap in a fixed-height tile). Flows: v2.1 hero, desktop, mobile. The old page is renamed «Homepage v2 (2026-10-22) · superseded by v2.1».
- **Slack (10-22):** reply to Asel in the homepage thread (#marketing, ts 1792680981.560199, Russian) with what was taken and what was not, the Figma link and the prototype file `homepage-v2.1-2026-10-22.html` (F0CAWGP390X).

## 2026-11-13 · Hero v3: scan lens (mannequin + cursor lens)

Vadim: landonorris.com as the reference (a cursor lens reveals a second layer), «гіфку або відео… 3д модель тіла типу манекена… плаваючий курсор… бачимо що всередині… показники як на обкладинці профілів в лінкедин» (the cover on Drive: `1769093679342.jpeg`, `1oKy6f478DR94_ZltBmaiPf006el4db5l`), body measurements, health metrics and the wrist, a slow turn, design system and product colours, for the homepage first screen. Then «і пальці можна додати» and «пальці покажи з розміром».

- **Files.** `hero-v3-lens-2026-11-13.html` (live WebGL page and frame-render mode), `hero-v3-body.json` (mesh + tape loops + anchors), `tools/make-hero-v3-mesh.py` (builds it from `hero-body-mesh.json`), `tools/render-hero-v3.mjs` (headless Chrome → ffmpeg), `renders/` (MP4, WebM, GIF, poster; a no-finger variant), `page-v3-2026-11-13.html` (the v2.1 prototype with the video in the hero instead of the 3D figure).
- **Mannequin.** Same CC0 MakeHuman body as v2. The script replaces the head with a clean ellipsoid cap (no face), smooths the nipples, navel and crotch, and lowers the arms 32° from the scan A-pose. Production: swap in a 3DLOOK-generated body and rerun the script.
- **Look.** Outside: a porcelain mannequin on the navy glow. Under the lens (gooey trail like the reference): an x-ray body glowing by thickness, a triplanar scan grid, the vertex point mesh as on the LinkedIn cover, a sweeping beam, Mobile Tailor paper tape loops (bust, waist, hips, thigh), Wrist violet loops (wrist, four fingers, ring finger bright). A card lights up when its anchor is under the lens. Left column: body composition (FitXpress blue) and wrist and fingers (violet); right: body measurements (paper). One product colour per element, Satoshi.
- **Motion.** 16 s seamless loop: the lens goes bust → waist → hips → thigh → ring finger → wrist → body fat → lean mass → BMI; the body turns ±21°. Live mode: the autopilot cursor; a real mouse takes over and hands back after 2.5 s idle; `prefers-reduced-motion` stops the turn.
- **Values** (one illustrative person, matches the female mannequin): BMI 22.7, lean body mass 103 lb, body fat 27 %, wrist 6.2 in, ring finger 2.13 in, bust 34 in, waist 27.5 in, hips 39 in, thigh 21.5 in. Body composition is labelled «estimates» and the note under the figure says «Example scan» (terminology guardrails §2.13).
- **Claims flag: fingers.** `roadmap.md` says «Fingers (ring sizing): not a product, no public claims»; the wrist repo has CLM-CAP-017 «Ring sizing from photos» REJECTED and the master deck says ring sizing is never offered. Vadim asked for the finger size explicitly, so the main render has it; `?finger=0` and the no-finger render are ready if Product or Whitney push back.
- **Sizes.** Typography is set for the hero column (~700 px wide on desktop: labels ~14 px, values ~29 px). On phones (390 px) the cards would be ~7 px: mobile needs its own portrait cut (open).
- **Renders** (`tools/render-hero-v3.mjs`, 480 frames at 30 fps, deterministic `renderAt(t)`, ~0.9 s per frame on this VPS): `renders/hero-v3-lens-1440x1200.mp4` (4.1 MB, master), `.webm` (2.2 MB, for the site), `hero-v3-lens-960x800.mp4` (1.2 MB), `hero-v3-lens-600.gif` (5.3 MB, preview only), `hero-v3-lens-poster.jpg`, `hero-v3-lens-no-finger-1440x1200.mp4`. Screenshots of the prototype: `screenshot-v3-1440-hero.jpeg`, `screenshot-v3-1280-hero.jpeg`.
- **Drive:** folder «Homepage hero v3 · scan lens (2026-11-13)» `14LO3k8OKzz1tIvg7qsxmljwFoTb-1XWJ` (not shared): all renders, both screenshots, `hero-v3-live-webgl.zip` (live page + mesh + README).
- **For the site:** `<video autoplay muted loop playsinline poster>` with WebM then MP4, as in `page-v3-2026-11-13.html`; the live WebGL page is the richer option (real mouse takes over) but costs three.js + 350 KB of mesh.
- **Committed later** with v3.1 (54ee49d), on Vadim's «коміт та пуш»; wrist confidentiality patterns: 0 hits, no accuracy figures.

## 2026-11-13 · Hero v3.1: luxury mannequin head, one metric at a time, product colours

Vadim on v3: «голова сильно на яйце схожа. давай візьмемо щось з манекенів для люксових брендів», «щоб всі показники цифри не світились а показувались по черзі», «просто давай фінгер. без рінг», then «фон давай змінювати по кольорах коли ми підсвічуємо що. хелс - синій. фінгер, вріст - фіолетовий, заміри тіла - мобайл тейлор - світлий білий люксовий».

- **Head.** New `tools/hero_head.py` (numpy): a couture window-mannequin head instead of the egg. The source MakeHuman head is voxelized, morphologically closed (the parted lips and eyelid folds close; a plug seals the neck) and turned into a blurred distance field: a soft sculpted face with nose, brow, cheekbones and chin, no ears, no eye or lip detail. On top: slicked-back sculpted hair (a shell that grows from nothing at the forehead hairline and fades out over the ears) and a low chignon; the head is raised on a slimmer neck, chin up 5°. Meshed as a ring lattice from the body's neck loop, ray-cast, relaxed tangentially on the surface; a Taubin band hides the seam. Mesh: 28.9k vertices (19.8k on the head), dots on the head at the body's spacing.
- **One metric at a time.** No columns of cards any more. When the lens reaches a point on the body, that one card opens beside it with the eyebrow of its product group, the leader line draws itself out from the point and the value counts up; the previous card fades first. Deterministic state machine stepped at 60 Hz (`renderAt(t)` replays one loop on a jump, so frame capture and the loop seam stay exact).
- **Product colours.** The scene takes the colour of the open card: FitXpress blue (BMI, lean mass, body fat), Wrist violet (`--wm-deep` #1B0942 family; wrist, finger), Mobile Tailor paper and ink (bust, waist, hips, thigh: paper backdrop, white cards with ink text, the x-ray under the lens drawn in ink on frosted paper, ink tape loops). The new colour spreads from the lens in a soft circle (1.1 s) instead of a crossfade, which went through a muddy grey between navy and paper.
- **Finger card** says «Finger» (was «Ring finger»); the eyebrow stays «Wrist and fingers». The fingers claims flag from v3 still applies.
- **Loop** 20 s (was 16): BMI → bust → waist → hips → thigh → finger → wrist → body fat → lean mass; ~2.2 s per metric. Frame 0 (and the poster) shows the BMI card on blue.
- **Prototype.** `page-v3-2026-11-13.html`: the video now sits in a rounded panel; the edge fade made the paper phase glow against the navy hero.
- **Renders v3.1** (600 frames at 30 fps, ~0.78 s per frame; the loop seam checked on raw frames: the step 19.97 → 0 s equals a normal frame step): `renders/hero-v3-lens-1440x1200.mp4` (4.9 MB, master), `.webm` (2.7 MB, for the site), `hero-v3-lens-960x800.mp4` (1.6 MB), `hero-v3-lens-600.gif` (5.8 MB, 15 fps, preview only), `hero-v3-lens-poster.jpg` (= frame 0, BMI on blue), `hero-v3-lens-no-finger-1440x1200.mp4` (8 stops). Screenshots: `screenshot-v3-1440-hero.jpeg` (blue phase), `screenshot-v3-1440-hero-mt.jpeg` (paper phase), `screenshot-v3-1280-hero.jpeg`.
- **Drive** `14LO3k8OKzz1tIvg7qsxmljwFoTb-1XWJ`: the nine v3 files updated in place (same links; Drive keeps the v3 revisions), plus `screenshot-v3-1440-hero-mt.jpeg`. Shared with Kristina, Asel and Nika (writer) for the review. Committed 54ee49d.
- **Review (11-13):** posted in #marketing (video + description; prototype screenshots in the thread), asked Kristina, Asel and Nika to evaluate; the Drive folder is shared with the three of them.

## 2026-11-19 · v4: scroll story (who we are, then one screen per product)

Vadim: combine the draft and the mannequin video into one homepage, mechanics «максимально як на референсі» ciaoenergy.com (#benefits-1); first screen = the mannequin appears as on /technology/ with the draft hero text; then each product on its own screen with the info from its draft card.

- **File:** `page-v4-scroll-2026-11-19.html` (+ `hero-v3-body.json`; fonts from `fonts/Satoshi-*.otf`, not in the repo, ITF FFL). Artifact (private): https://claude.ai/artifact/8ndRxPkHHRTQN93UYWv4XS
- **Reference read:** Webflow + GSAP 3.15 ScrollTrigger + SplitText + Lenis; one fixed WebGL canvas, each section 125vh of scroll with a fixed text container, side icon nav, HUD corners + top progress line, giant background type.
- **Built:** the live v3.1 scene (same mesh, x-ray lens, tape loops, product colours) on a fixed full-screen canvas driven by scroll. Screens: intro (H1, lead, proof chips, CTAs, audience tiles from draft v2.1; the point mesh draws first, then the porcelain surface; free lens follows the mouse), FitXpress (BMI → body fat → lean mass), Mobile Tailor (bust → waist → hips → thigh), AI Wrist Measurement (zoom to the wrist: 157 mm → size from the brand chart). Camera framing, lens stops and the colour wipe from the lens are scrubbed by scroll; text panels reveal by masked characters and leave up or down with the scroll direction; metric cards one at a time with count-up. After the third product the rest of draft v2.1 scrolls over the stage (100+ clients, how it works, validation and trust, Content Hub, about, FAQ, CTA, footer).
- **Choices:** wrist card in millimeters (product claim), fingers off by default (`?finger=1`; roadmap.md / CLM-CAP-017), «Example scan» note per product («Body composition values are estimates» only on FitXpress), no accuracy figures, no client names except the Safariland case from the draft.
- **Checked:** Playwright 1440×900 and 390×844 along a stepped scroll: no console errors, no horizontal scroll at 390. Not committed.

## 2026-11-19 · v4.1: buildable on WordPress, approved navigation, real link targets

Vadim: «реально зібрати на вордпрес… щоб для СЕО та АЕО все гуд», then «зроби але без тз. при цьому додай правильну структуру сайту що ми затвердили і лінки на сторінках куди що веде».

- **File:** `page-v4-1-scroll-2026-11-19.html`. Private artifact https://claude.ai/artifact/UoF4sGz6ot2jznRya6UScS. The v4 artifact (8ndRxP…) was shared «anyone with the link» by then; updating it was blocked as an outward change, so v4.1 is a separate page.
- **SEO/AEO changes:** all text in server HTML in document order (H1 hero → H2 «Choose the product…» → H3 per product → rest); without JS the page stacks normally with poster images (`?flow=1`); with JS `html.story` pins screens, inactive ones fade by opacity (stay in the accessibility tree), focus scrolls the story; H1 visible on first paint, char reveal only on product names; metric cards, ghost words and the note built by JS (raw-HTML crawlers don't read illustrative values); JSON-LD @graph Organization · WebSite · WebPage · ItemList · FAQPage (Yoast filter on the site).
- **Visual:** mesh packed by `tools/pack-hero-mesh.py` → `hero-body-v3.bin` (140 KB gzip, was 836 KB JSON); the artifact host serves no .bin, so the prototype reads `hero-body-v3.b64.txt`. WebGL loads after the page; reduced motion, Save-Data, deviceMemory ≤ 2, no WebGL or sustained slow frames → `posters/` (9 stops × desk 1600×1000 / mob 390×844 @2x, WebP with alpha, `posters.json` with lens and anchor positions; captured with `?capture=1` through a local dev server).
- **Navigation (architecture 10-22):** Products (Technology row, 3 product cards, Accuracy · Privacy and security · Compare all products) · Industries (3 columns, live use-case pages only) · Pricing · Resources (Content Hub, Case studies, eBooks) · Company (About, Careers, Partners, Contact) + Book a demo; buttons with aria-expanded, hover 300 ms, Escape; mobile «Menu» panel with accordions; footer per §6 with HIPAA/GDPR badges and Mobile Tailor login; demo form «3DLOOK | Home | Demo» (icp_segment options from spec §15) opens in a dialog.
- **Link statuses (curl 2026-11-19):** `/fitxpress/` 301 → `/` (homepage must ship with the FitXpress page); `/fitxpress/for-insurance-underwriting/` 404 (v4 linked it by mistake) → linked `/for-insurance-underwriting/`; `/content-hub/category/ebooks/` **500**; `/developers/` 404 (not linked); planned FX use cases 404 (not linked; clinical trials and occupational health go to Content Hub posts). Content Hub block refreshed: pinned guide + Virtual Try-On (Nov 13) + Accuracy ROI (Nov 6). «Link map» drawer lists every link with its status.
- **Checked:** Playwright 1440×900 and 390×844, WebGL and poster modes, no-JS layout, menus, dialog, link map; no console errors, no horizontal scroll at 390. Headless software GL here triggers the slow-frames fallback, as designed. Not committed.

## 2026-12-11 · v5: Kristina's Figma as HTML, point-cloud woman, call of 12-11

Vadim: «крістіна скинула дизайн (Figma nSO7lnnQqCaTRokR841Ew1, frame 5386:13929 «1440_Home Page»)… на дзвінку оговорили деталі… зроби штмл цсс прототип. 3д модель цієї дівчини та всі ефекти що ми проговорили»; then «логотипи клієнтів мають рухатись».

- **Folder:** `v5-2026-12-11/` = `index.html` + `hero-body-v5.json` (375 KB) + `a/` (WebP from the Figma fills and Content Hub covers) + `fonts/` (Satoshi OTF, ITF FFL: not for the public repo). Private artifact https://claude.ai/artifact/369y3t5BJf1JEUQFgd6Bxe (slug 10ea859a-d853-4258-b566-d1409d80ee6b).
- **Model:** `tools/make-hero-v5-mesh.py` (MakeHuman CC0 base.obj + african/asian/caucasian female-young targets at 1/3, rig weights → arms lowered to 23° as in the Figma girl, scalp-offset hair + bun, nipples/navel/crotch smoothed, region tags, tape loops, anchors, volume → 167 cm / 56.5 kg / BMI 20.2). Every card value is this woman: girths from the mesh (bust 34.4, under-bust 27.5, waist 27.0, hips 37.7, thigh 22.2, neck 12.0, upper arm 11.3, elbow 9.0, knee 13.5, ankle 7.2 in), BMR 1,297 (Mifflin, age 30), body composition illustrative (26.0% / 92.1 lb / 32.4 lb). Wrist 152 mm and ring finger 52 mm are illustrative (MakeHuman wrists are thin).
- **Render:** three.js 0.160 (jsDelivr importmap); ~115k points (60k on phones) on a quad lattice, denser on face and hands; depth-only occluder 3.5 mm inside; additive points with rim + key light; assemble-in, scan beam, idle turn, drag with inertia, hover pushes points apart around the cursor; one sticky stage, scroll blends camera states hero → FitXpress (front, 3 glass cards) → Mobile Tailor (3/4 view, dotted tape rings draw on, one ring + its row highlighted at a time) → AI Wrist (zoom to the arm, figure out of frame, glowing band) → Finger (zoom to the hand, band on the ring finger). The rest of the body dims to 7% in the zooms. Phones: text in panels, the body shows in the space under each panel; hero body faded behind the text.
- **Call decisions in the page:** logo strip as moving marquee (pause on hover); right product list FitXpress · Mobile Tailor · AI Wrist · Finger + «Other measurements →» (hero only); Finger section after wrist with «In development» and «Ask about Finger» → form preset Finger; «Other measurements?» note → form preset Other; industry chips link to landings; Process = code-style JSON (illustrative field names, no endpoint paths); Use the results = HTML app screen (BMI, body fat, lean mass, BMR, fat mass index) over Kristina's hand photo; standard black/blue/white.
- **Deviations from the Figma:** header = approved nav 10-22 (Figma still has the old menu); «FitXPress» → FitXpress; HIPAA/GDPR badges as text («Business associate under an executed BAA», «Data processor under a DPA»; the image badge said «HIPAA COMPLIANT»); MT card placeholders replaced by measured values; wrist card in mm.
- **Checked:** Playwright 1440×900 and 390×844 (section stops, hover, drag, menus, dialog with preset, FAQ, carousel, `?nogl=1` fallback): no console errors except favicon 404, no horizontal scroll at 390; detector `--channel page`: no hard bans. Links (curl 12-11): all 200 except `/content-hub/category/ebooks/` 500 (still) and `/fitxpress/` 301 → `/` (still).
- **Repo:** `fonts/` is git-ignored (ITF FFL); copy Satoshi-{Regular,Medium,Bold}.otf there to run the page locally.
- **Open:** Finger copy needs Product sign-off (roadmap.md: fingers not a product; wrist CLM-CAP-017); clothing on the model; overflow on short screens (O from the call); production body = 3DLOOK-generated mesh. Not committed.

## 2026-12-13 · v5.1: Kristina's own girl in 2.5D, over the logo strip, full error pass

Vadim: «подивись прототип головної… перевір детально на помилки і виправ їх. дівчина має бути точно як у Крістіни, щоб випирала з рамки, і коли проходила через логотипи, щоб була поверх. має виглядати дорого, багато і солідно»; then «скинь мені готовий штмл в слак в дм», «підпис не треба».

- **Model:** the MakeHuman mesh is gone. `tools/make-hero-v6-girl.py` takes Kristina's Figma fills (`src/girl-figma-5837-5853.png`, `src/hand-figma-5889-2146.png`, downloaded via the Figma plugin, read only) → `a/girl-tex.webp`, `a/hand-tex.webp`, `hero-girl-v6.json` (depth map from edge distance, printed dots as particles: girl 20,476, hand 8,053; tape rings, wrist and finger rings, card anchors). The page draws each picture on a grid bent by the depth map: at rest it is Kristina's picture pixel for pixel; drag turns her ±0.55 rad and springs back; the cursor lifts dots; scan beam every 8.5 s; assemble-in from her own dots; at AI Wrist the girl's dots fly into the hand.
- **Frame and stacking:** dashed frame 364×776 as in the Figma, behind the girl: arms run out of it, the bottom edge cuts the legs (mesh and particles). Stage z-index 2, logo marquee z-index 1, section text 3: the girl passes over the logos, the «Trusted by…» caption stays above her.
- **Fixes:** eBooks link (500) → `/ebook-the-next-big-leap-in-health/` (desk + mobile menu); «Last updated» → December 2026; footer «Our Public Privacy Dashboard» → `/terms-and-policies/` + Sitemap link (as on the live site); «Book a Demo» → «Book a demo»; BMR «1297» → «1,297»; header turns light over light sections (was a grey bar); MT cards moved where Kristina has them (girth list at the knees, limb list beside the hips) and the figure shifted off the left card; finger card «Finger 52.0 mm» (the hand is seen from the thumb side, the ring finger can't be pointed at), finger zoom closer with a thicker ring; mobile proof line = list with one blue dot; «Other measurements?» on mobile gets a dark panel; favicon from the logo symbol (the 404 is gone); «Example scan…» captions removed (Vadim: «підпис не треба»).
- **Checked:** Playwright 1440×900 (hero, logo pass, FX, MT, girl→hand dissolve, wrist, finger, lower sections, footer), hover, drag + spring-back, `?nogl=1` desk + mobile, 390×844 story stops; no console errors; no horizontal scroll at 390; detector `--channel page`: no hard bans. Links (curl 12-13, one at a time): all 200 except `/fitxpress/` 301 → `/` (still a release blocker).
- **Sent:** single-file build (`tools/inline-single-file.py`: fonts, images and hero data inlined, three.js from jsDelivr), 2.1 MB, to Vadim's Slack self-DM 12-13 without a comment (file F0CT08W4MUY). The artifact 369y3t… still shows v5 of 12-11. Committed + pushed bda3b419.

## 2026-12-13 · v5.2: smooth transitions, girl → hand relay, frames on every stop, volume on turn

Vadim on v5.1: «анімація сильно стрибає коли переходить на МТ, вріст і пальці. місцями не видно моделі та надписів. також при обертанні модель стала пласкіша», «і не видно рамок на МТ і врісті».

- **Jumps:** the scene follows a smoothed story position (exponential ease, ~0.15 s, frame-rate independent), so wheel steps glide. FitXpress keeps the hero placement (only the legs open), MT stands in the same frame, smaller turns (MT ry −0.2, finger zoom 2.7× instead of 3.3×).
- **Model always on screen:** the girl → hand change is now a relay. The girl dissolves from the head down with a glowing edge; her dots fly in a tight stream, paired by height; the hand builds from the forearm to the fingertips. Before, the girl faded out and the hand appeared only after a dust cloud.
- **Labels:** cards stay on while their section is in view (±0.34 of a stop, was ±0.13); wrist and finger cards and rings wait until that part of the hand is built.
- **Frames:** the dashed frame follows every stop (hero → FitXpress → MT → wrist → finger; the Figma hides it on MT, shown on Vadim's request), brighter and thicker (2 px, 50% white, dash 10/7 as in the Figma).
- **Volume:** each picture now has a mirrored back half (depth ×0.6, in shadow) and is re-lit from its depth normals, so a turned body shows a lit side and a shaded side; both halves draw double-sided (no holes at the silhouette).
- **Checked:** Playwright 1440×900 sequence s 1.5→4.1 every 0.1, relay close-up, drag left/right before/after, 1280×720 stops, 390×844 sequence; no console errors. Sent single-file `3dlook-homepage-v5-2.html` to Vadim's self-DM without a comment (F0CS7SE057T). Committed + pushed adcde89d.

## 2026-12-13 · v5.3: a real 3D body behind Kristina's picture, no blinking on scroll back

Vadim on v5.2: «коли прокручуєш назад або вверх все глючить і пропадає і блимає. і 3D-модель не об'ємна. реально раніше була об'ємною, а зараз коли повертаєш вона пласка».

- **Volume:** the girl's front and back surfaces now come from the v5 3D woman (`hero-body-v5.json`, MakeHuman CC0). `body_depth()` in `tools/make-hero-v6-girl.py` pins the body's heights to the picture (crown, chin, shoulders, bust, waist, hips, knees, feet), rasterizes its front and back depth, and stretches each row onto Kristina's silhouette part by part (torso, legs). Arms and hands keep a round cross-section from the silhouette (they hang differently in the two figures). A turned girl now has a face profile, a bust, a back, a bun and feet. The picture itself is unchanged: at rest she is the Figma girl pixel for pixel.
- **Light on turn:** Kristina's render is lit almost only by a rim light (brightness against facing, measured on the picture: 0.125 + (1 − n·z)^1.15). The page re-lights by that curve, so the rim moves to the new silhouette and the side turning to the viewer darkens. The back and far sides (nothing in the picture) get the same printed-dot scan, laid on the body surface and lit by the same rim. Drag range ±0.85 rad (was ±0.55), idle sway 0.16.
- **Blinking:** the back surface sits a hair behind the front in depth (polygon offset), so the two never fight at the silhouette while she sways. Cards come in only once the scene has caught up with the scroll and hold a little past their range (hysteresis), so a fast scroll back up no longer flashes every card on the way. Section stops are measured against the stage height (100svh) and re-measured when the page height changes; on phones the stops used to jump when the address bar slid in on scroll up.
- **Data:** `hero-girl-v6.json` depth is now uint16 with a range (`zr`), plus `depthB` for the girl; rings carry their depth centre (`cz`).
- **Checked:** Playwright 1440×900 rest + drag ±200 px, stops s 0→3, relay s 2.3→2.9, 390×844 stops, scroll down 4,400 px and back up in 200 px steps (nothing vanishes, cards follow), single file opened from disk; no console errors. Real-time blinking can't be reproduced headless (software rendering, ~3 s a frame), so it needs a look on Vadim's screen. Sent `3dlook-homepage-v5.3.html` (2.2 MB) to Vadim's self-DM without a comment (F0CS0Q35S2H). Committed + pushed 7765d087.

## 2026-12-14 · v5.4: smooth body, same dots from every side, the ring where rings are worn

Vadim on v5.3: «блимання не має. але трохи модель змінилась в районі грудей і бедр, з'явились якісь випуклості. + задня сторона 3D-моделі не така деталізована і наче зроблена шарами. давай щоб з любої сторони сама модель була такою ж плотність точок та колір. також на фінгерах показуємо розмір пальця на початку, а треба там, де носять кільце».

- **Bumps at the chest and hips:** they came from fitting the 3D body onto Kristina's outline row by row (each row's runs paired separately: steps at the armpit, crotch, ankles, and a block at the mouth from the MakeHuman lip slit). `body_depth()` now warps the body in one smooth 2D move (per-row centre and width, median and box smoothed), closes the lip slit, and centres the arms on the torso's mid-depth (the shoulder crease is gone).
- **Every side the same:** the shell is now closed along the picture's outline (cells cut by marching squares, front and back sharing their vertices on the outline at mid-depth), so a turned side is a surface, never an opening onto the inside of the back (the grey band). The back and the sides are dotted at the density measured on the picture (0.043 dots per px² of surface, dot σ 0.68 px; hand 0.021, σ 1.28), laid by surface length, so a steep side gets as many dots per area as the front. Brightness comes from the picture's own dots. Light follows the rim light measured on the render (fill ≈ 0.5 up to n·z 0.15, none from 0.6).
- **No teeth on a turned side:** facing is now read per pixel from a normal map built at load (2 px texels, grid depth rounded off to mid-depth over the last px before the outline, front and back separately), not from the 8 px mesh. The picture hands over to the dotted model where it would stretch more than ~1.25–1.9×, and its rim light moves with the turn. At rest she is still the Figma picture pixel for pixel.
- **Finger:** the ring and its card moved from the middle phalanx (y 1100) to the base phalanx of the index finger (centre 339.5, 1008, r 36.5), where a ring sits.
- **Checked:** Playwright 1440×900 rest + drag ±200 px at DPR 1 and 2, stops s 0→4, relay s 2.3→2.9, 390×844 stops, single file opened from disk; no console errors. Load cost: building both models takes ~0.6 s on the VPS (software rendering; normal maps ~0.3 s of it). Sent `3dlook-homepage-v5.4.html` (2.3 MB) to Vadim's self-DM without a comment (F0CSC29LEE6). Committed + pushed e8d4d021. Sent to Kristina 12-14 in her DM with a short note asking her to check the model (F0CSG0BD4CC).

## 2026-12-14 · Kristina's girl as a real 3D model, with her face

Vadim: «давай зробимо окремо 3D-модель цієї дівчини, щоб у 3D-моделі було її обличчя».

- **How:** two Tripo3D H3.5 image-to-3D runs through OOMOL (`tripo3d.submit_3d_generation`, detailed geometry, texture aligned to the original image). Body from her full Figma picture (`src/girl-figma-5837-5853.png`): a realistic body with back, bun and feet, but a generic face (the face is ~100 px in the picture). Head from a 4× crop of her head (`girl-3d-2026-12-14/tripo-input-head.png`): her face. The head's front projection lands on her picture almost pixel for pixel (scale from the crop: 290 px = the model's width).
- **Merge** (`tools/girl3d/merge.py`): both parts placed by their front projection onto her picture; over picture rows 330–355 the head's neck is morphed onto the body's neck (centre and radius per angle), the body is cut below and the head above. Full resolution: 5.3 M triangles, 158 MB (kept outside the repo).
- **Web weight** (`tools/girl3d/decim_uv.py`): each part decimated with its chart borders kept, so the original Tripo UVs and 4096 px textures stay valid (re-unwrapping with xatlas gave ~10,000 charts and black cracks). Body 300 k + head 150 k triangles: `girl-3d-2026-12-14/girl-3d.glb`, 20.6 MB.
- **Viewer:** `girl-3d-2026-12-14/viewer-template.html` (model unlit, its texture is already in Kristina's dotted style; Body / Face, drag, wheel zoom, auto-turn); the sent single file has the GLB inlined (27 MB, three.js from jsDelivr). Turntable `girl-3d-turntable.mp4` (12 s: body, then face).
- **Known:** a tone step at the base of the neck (head texture lighter, finer dots than the body's); light from the picture is baked into the texture, so the sides of the face read bright. Not yet on the homepage: there it would replace the 2.5D picture and needs a lighter build.
- **Sent** to Vadim's self-DM: turntable (F0CSB064CLE), viewer (F0CSGKSK23E), GLB (F0CS6N24V1R). Not committed.

## 2026-12-14 · v5.5: the real 3D girl on the homepage, the zoom to the hand from v5 back

Vadim: «3D-модель норм. давай її на головну. і ще мені ефект, коли з тіла на руку переходило, сподобався більше з перших варіантів, коли все тіло розверталось і рука збільшувалась».

- **Model:** the hero girl is now the 3D model (`girl-3d-2026-12-14/girl-3d.glb`) instead of the 2.5D picture. `tools/girl3d/make-hero-3d.py` puts it in the picture's coordinates (at rest she faces the viewer and covers the Figma picture: same pose, outline and frame cut), decimates it for the page (body 150 k + head 115 k triangles, UVs and textures kept; the head can't go lower without breaking its UV charts), compresses it with gltfpack 1.3.0 (meshopt, `-vt 14`) and WebP textures (body 4096, head 2048): `v5-2026-12-11/hero-girl-3d.glb`, 3.4 MB. `hero-girl-3d.json` (0.28 MB): rings, card anchors, 26,000 surface dots (assemble-in and cursor), measurements.
- **Drawing:** unlit texture (already Kristina's dotted look) + a soft blue rim light, depth pass then colour pass (fades in without seeing through herself), scan beam, frame cutting the legs in the hero, cursor lifts her dots. Drag now turns her all the way round; let go and she comes back to the front.
- **Hand zoom (as in v5 of 12-11):** from Mobile Tailor the whole body turns (−0.9 rad) and the camera flies in to her right hand, the arm coming in from the top right of Kristina's wrist frame; Finger turns a little more (−1.15) and comes closer to the ring finger. The rest of the body dims to 7% around the hand. The separate hand picture and the girl → hand dot relay are gone.
- **Measured on the model** (sections of the mesh, tape = convex hull; 167 cm; weight from volume at 1.01 g/cm³): bust 34.2, under-bust 28.5, waist 24.2, hips 39.4, thigh 23.3, neck 11.2, upper arm 10.4, elbow 9.2, knee 13.2, ankle 8.1 in; wrist 149 mm; ring finger 50.0 mm (base phalanx); 55.4 kg, BMI 19.9, BMR 1,286 (Mifflin, age 30); body fat 26% illustrative → lean 90.3 lb, fat 31.7 lb, FMI 5.2. Cards, the API response and the app screen updated together. The tape rings are the measured sections; the Finger card says «Ring finger» again (the 3D hand shows which finger).
- **Checked:** Playwright 1440×900 stops s 0→4 and the sequence s 2→4 every 0.25 (the body turns and grows on the way to the hand), drag 110/225/450 px (¾, profile, back) and the return, hover, 1280×720 stops, 390×844 stops s 0→4, `?nogl=1`, single file opened from disk; no console errors. Swiftshader ~2.7 fps (software rendering).
- **Single file:** `tools/inline-single-file.py` now inlines the JSON and the GLB: `3dlook-homepage-v5.5.html`, 5.7 MB, sent to Vadim's self-DM without a comment (F0CSG0VCA8Z). Not committed. No longer loaded by the page: `hero-girl-v6.json`, `hero-body-v5.json`, `a/girl-tex.webp`, `a/hand-tex.webp` (kept for history).

## 2026-12-14 · v5.6: the girl made of dots, Kristina's notes, a lighter and faster page

Kristina on v5.5: «цікаво воно його робить, але все ще не то… зараз воно виглядає рублено місцями, останні кадри вже без точок та low poly» (the wrist and finger zooms showed the smooth, faceted Tripo hand). Vadim: «давай і правки Крістіни внеси. і взагалі попробуй, щоб 3D-модель була не гладка, а реально складалась з точок», plus the four speed fixes from the SEO/AEO check.

- **The girl is dots** (`tools/girl3d/make-hero-dots.py`), as in Kristina's picture: a black body, white dots in rows that follow it. The dots are cut from the full-resolution 3D girl (5.3 M triangles): rows are plane sections (horizontal through torso, legs and head; across each arm along the arm, the arm cut off from the torso by mesh connectivity), a dot every 3.5 picture px of arc length counted from each section's front-most point, so they also line up in columns; a gap pass fills tops of shoulders, head, feet and fingertips at the same spacing. Face rows at half the spacing (finer, as in her picture; those dots drawn at 0.42 brightness). Her right forearm and hand carry two more nested levels (1.75 and 0.875 px) that fade in with the camera (AI Wrist, Finger), so the zooms stay dots at about the same on-screen spacing: no smooth or low-poly surface anywhere. Brightness = her texture (blurred), a little brighter toward the outline.
- **Dark body:** the model decimated (body 60 k, right hand 12 k, head 16 k triangles), 0.9 px inside the dots, drawn first: it hides the far side's dots and the logos behind her; the dots sit 2.5 px toward the camera so it never covers them.
- **Files:** `hero-girl-dots.glb` 1.56 MB (191 k dots + dark body, meshopt), phones `hero-girl-dots-m.glb` 0.93 MB (4.5 px spacing, 116 k dots), `hero-girl-dots.json` 39 KB (rings, anchors, measurements from `hero-girl-3d.json`). Removed from the page folder: `hero-girl-3d.glb` (3.4 MB). Card numbers unchanged.
- **Speed (SEO check of 12-14):** Kristina's picture shows in the girl's place from the first paint (a small inline script places it; phones get `a/girl-m.webp`, 44 KB); three.js and the model load only after the page `load` and an idle moment, then the dots fly in over the picture and it fades; no WebGL / data saver / 2G / 1 GB phone keep the picture; fonts are woff2 (27 KB each instead of 50) with an Arial fallback sized to Satoshi (size-adjust and line metrics); the Jost stylesheet (app screen only) no longer blocks rendering.
- **Measured** (local server, Chrome; slow 4G = 150 ms, 1.6 Mbps, CPU ×4): page 2.2 MB desktop / 1.5 MB phone (v5.5: 4.2 MB both); slow-4G phone: largest paint 1.4 s (the picture; v5.5 left the hero empty for 22 s while the model loaded), the 3D in at ~9 s; layout shift 0 in 4 of 4 runs (v5.5: 0.10 in 2 of 4, the font swap). Software rendering here: ~5.8 fps (v5.5: 2.8).
- **Checked:** Playwright 1440×900 stops s 0→4, drag 110/225/450 px (¾, profile, back) and the return, hover, the load sequence (desktop; phone on slow 4G), 1280×720, 390×844 stops s 0→4 every 0.5, `?nogl=1`, single file opened from disk; no console errors. Not seen here: a real GPU (smoothness, the fly-in at 60 fps).
- **Single file:** `3dlook-homepage-v5.6.html`, 4.2 MB (both models inlined), sent to Vadim's self-DM without a comment (F0CTA2AFVC0). Not committed.

## 2026-12-28 · release day: the old homepage moves to /fitxpress/

- Dev Telegram (pasted by Vadim): Kristina «оновлюємо головну»; Mykola Sebistiian asked whether the old homepage
  template becomes the full FitXpress page with the redirect removed. Yes: §4 of the dev Doc 18g5q0gQ… (decision 12-23).
- Live at 14:38 UTC: `/` still the old page (WP 41572, template page-home-2025); `/fitxpress/` = WP 36425, the parent
  of the /fitxpress/for-*/ landings, 301 → / by the Redirection plugin. GTM v240 already maps /fitxpress/ →
  fitxpress_parent. The theme footer «FitXpress» link goes to https://3dlook.ai/ on every page.
- Reply for Mykola sent to Vadim's Slack self-DM (ts 1798469406.093079), 5 points: use page 36425 (do not re-slug
  41572), remove the 301, title/description/canonical from the Doc, footer link → /fitxpress/, content as is.
  The point about the «Clinical trials» tag → /fitxpress/for-clinical-trials/ was dropped on Vadim's request.
- Open for Vadim: the insurance move to /fitxpress/for-insurance-underwriting/ (planned 10-21, not in the Doc); the
  old content on /fitxpress/ (58% / 40% stats with made-up sources, the 89%/76% weight claim, H1 without FitXpress).

## 2026-12-28 · staging check of the new homepage

- Vadim gave the devs' staging (address and basic auth not stored in the repo). WP page 44327, template
  page-home-2026. Compared with Kristina's file of 12-23 (Slack F0D0JPQR8PJ) and the dev Doc 18g5q0gQ….
  Full review in Ukrainian: `review-2026-12-28-staging.md`.
- OK: title, description, OG as in the Doc; one H1; copy in the HTML; 3D loads; no console errors; 390 px without
  overflow; Asel's form 4e9cb4bc; 9 tags and the footer as in the Doc; /fitxpress/ on staging already per Doc §4.
- Must fix: copy is from an older version (hero chip, «Book a Demo», the wrist trust box, «AI» in Wrist, wrist card
  6.0 in instead of 152.0 mm, Finger «Beta», the «Other measurements?» text), «AI» in 3 FAQ answers and the FAQ
  markup, «Let's talk» → /contact-us/ instead of #demo, FitXpress in the menu → /#fitxpress instead of /fitxpress/,
  the CES bar link 404 on prod.
- Added on Vadim's request: Industries menu + the two new landings, the «Clinical trials» tag → the landing, the
  hidden YourFit popup on every staging page, and item 11: 10 use-case tags on the FitXpress screen (GLP-1,
  Bariatric, Employee wellness added). Item 11 sent to Vadim's Slack self-DM (ts 1798476380.210289), split into
  devs, Kristina and Asel. Items 1-10 not sent to Slack.

## 2026-12-29 · prod check after the release

- Release live: `/` = WP page 45909 (template page-home-2026, modified 09:31 UTC), `/fitxpress/` = WP page 36425
  (page-home-2025, 09:39 UTC), old homepage 41572 gone. Vadim: «реліз вийшов на сайт, все детально протестуй».
- Full review in Ukrainian: `review-2026-12-29-prod.md` (curl, Playwright 1440/1366/390, no-WebGL and no-JS modes,
  crawl of all 209 sitemap URLs, local Lighthouse, GSC URL Inspection).
- OK: head tags and canonical per the Doc, copy = Kristina's file, all staging fixes in, 43 links 200, JSON-LD,
  GTM v240 (`home_demo`, `#demo`), form 4e9cb4bc renders and validates, `demo_click` fires, no overflow or JS errors,
  static fallback without WebGL, `/fitxpress/` carries the prod Security block.
- Open: test submission and Request indexing (Asel); 23 «FitXpress» links on 17 pages still go to `/`; llms.txt
  line 13; OG image of the homepage is the old FitXpress one; cookie banner covers «Book a demo» on the first
  visit; `/sitemap/` shows «Home 2026»; Finger screen empty without 3D; smaller items in the review.
- Not done: a real form submission (needs Vadim's OK), Safari / real GPU, PageSpeed Insights (API quota).
- Gotcha: nginx rate-limits the whole site per IP, static files included. Six parallel curls gave 503 on 179 of 209
  URLs; crawl at one request per ~1.2 s. A model file also got 503 while the crawl and Lighthouse ran together
  (the page fell back to the static figure). Five quick page-to-page navigations in one browser: no 503.
- Later on 12-29 (Vadim: «надішли тестову і скинь мені в слак задачі розробникам»): one TEST submission through the
  homepage form from the VPS browser at 10:08 UTC was rejected by HubSpot (401 `RECAPTCHA_VALIDATION_ERROR`, no
  contact created). The form shows nothing to the visitor in that case. reCAPTCHA not bypassed: a person has to
  submit from a normal browser. Six developer tasks posted to Vadim's Slack self-DM (ts 1798538996.845309).
- 12-29, later (Vadim: drop the aria-label item; «щоб сторінки юз-кейсів мали правильні адреси з FitXpress»): the
  Slack message was edited in place. New item 1 = move the three root use-case pages under `/fitxpress/` with 301s
  (insurance 45319, telehealth 44817 → `/fitxpress/for-telehealth/`, BMI 42254 → `/fitxpress/bmi-verification/`) and
  update the menu, homepage tags and theme templates. Found on the way: GTM has `/fitxpress/for-bmi-verification/`
  where the tracking spec says `/fitxpress/bmi-verification/`; breadcrumb schema on the GLP-1 and fitness landings
  has no FitXpress level. Details in the review, section «Переїзд юз-кейсів під /fitxpress/».
- 12-29, 11:34–11:55 UTC (Vadim: «прогери все внесли, перевір»): all six dev items verified live (curl fresh +
  cached, Playwright 1440/390, no-WebGL, full crawl of 209 pages, all 200). The three use-case pages moved under
  `/fitxpress/` at ~10:41 UTC with single-hop 301s. New after the changes: `fx_vertical` is empty on
  `/fitxpress/bmi-verification/` (GTM v240 has no row for that path), the «Wrist sizing» item is gone from the
  Industries menu, the reCAPTCHA badge is hidden by CSS with a text notice added. `landing-map.md` rows and relink
  debt updated (uncommitted). Section «Повторна перевірка» in the review.
- 12-29, ~12:00 UTC (Vadim: «напиши Аселі перелік всього що вона має зробити»): Russian DM to Asel, D0A1Q2E02P3 ts
  1798545484.786199, six items (GTM row for `/fitxpress/bmi-verification/` = urgent, test submission + the silent
  reCAPTCHA failure, Request indexing ×5, llms.txt, relinks, schema notes) + three thread replies with the relink
  lists (21 articles with old landing addresses, 16 with «FitXpress» → homepage). The homepage OG image is already
  the new company picture (`uploads/2026/12/3dlook-home-preview.jpg`), so that item is closed.
- 12-29, ~13:00 UTC (Vadim: «Асель відповіла, перевір»): Asel replied in the thread at 12:31 and 12:37 UTC. Verified:
  GTM live = v241, differs from v240 by one lookup row + the version number; `fx_vertical` = `bmi_verification` on
  `/fitxpress/bmi-verification/` in the browser. Both her test contacts exist in HubSpot (12:15 FitXpress, 12:33
  Other via VPN; Lead, «Request from main page», owner Olena within ~3 min), both notifications are in the leads
  channel. GSC via API matches her report; `/fitxpress/` = «Duplicate, Google chose different canonical» because it
  was crawled at 11:08 UTC while the indexed homepage was still the old one (homepage recrawled 12:19 UTC). Both
  addresses she asked about are in `page-sitemap.xml`. Section «Відповідь Асель і перевірка» in the review.
- 12-29, 13:16 UTC (Vadim: «так»): reply to Asel sent in the same thread, ts 1798550195.122019 (RU): three items
  confirmed, answers on GA4 / sitemap / the `/fitxpress/` duplicate, requests to delete the two test contacts and fix
  the lead-notification template, question on what the owner-routing workflow branches on. The form error message:
  «по задаче и тексту напишу отдельно», Vadim has not decided yet.
- 12-29, 13:20 UTC (Vadim: «ліди всі на Лену, а вона вже розподіляє»): the owner-routing question was removed from the
  reply to Asel (message ts 1798550195.122019 edited in place, she had not answered yet). Not an issue.
