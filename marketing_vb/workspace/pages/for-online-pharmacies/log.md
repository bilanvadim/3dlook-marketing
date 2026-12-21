# Log: online pharmacies landing

## 2026-11-09: decision and gates

- Origin: BMI verification review (`workspace/pages/bmi-verification/log.md`). Vadim: the BMI page "describes product
  features and routes to the use-case landings"; asked whether to rework it for pharmacies or build a separate UK
  pharmacy landing. Recommendation: keep the BMI page as the feature description, build a separate landing. Vadim: «ок».
- Map and inventory updated, commit 6988db2.
- Ahrefs (~1,000 units): no measured buyer demand for pharmacy phrases in GB or US (see `gate-reports.md`).
- Phase 0 intake, G-I (pass: standing FX waiver, demand note) and G-A written in `gate-reports.md`. Stopped at the G-A
  checkpoint: URL, angle, H1 and who drafts are Vadim's call.
- 2026-11-09, Vadim's reply to the checkpoint: «ок, коміт та пуш» (typed in the Latin layout). Read as OK on the URL
  (`/for-online-pharmacies/` → 301 `/fitxpress/for-online-pharmacies/`) and the angle. Still open: H1 (A or B) and
  who drafts (Nika or page-builder).

## 2026-11-23: Phase 3 build and builder's G-T (page-builder subagent)

- Brief from the coordinator: Vadim 2026-11-23 «build the whole page», with two hard requirements: no competition
  with the articles, the BMI feature page or the GLP-1 landing; structure as close as possible to the live fitness
  landing. H1 = option B (Vadim confirms at the final checkpoint).
- Read: CLAUDE.md, page-builder skill and references, gate-reports/log here, fitness final (md + html) and the live
  fitness HTML captured 2026-11-23 (block order, `#form` anchor, shared form embed, logo strip), insurance final
  (register), BMI v7 + its log, GLP-1 v4, the compliance guide (FINAL-PUBLISHED + live text), use-case file,
  uk-meds.md, proof-points, accuracy-formulations, tech-spec, compliance, roadmap, landing-map, schema-entities,
  live /pricing/ (2026-11-23).
- GPhC review PDF (April 2026) downloaded and read: 1,307 concerns, 11% third most reported, "photographs that could
  be easily manipulated", questionnaire-only verification not enough. The GPhC website itself returns 403 to curl.
- Built `page.md` (copy, Yoast fields, markers, JSON-LD) and `page.html` (fitness final CSS namespaced `.fx-op-*`,
  live section order). JSON-LD FAQ answers and the meta description are generated from / checked against page.md by
  script.
- Sales pass and blog test, cuts: duplicate GPhC source label (one shared line), the step-3 routing sentence (repeated
  the mismatch tile), the response-fields sentence in the API FAQ (repeated the tiles), the SDK list in the price
  block, the trust-FAQ sentence's retention clause (FAQ 5 carries it), "through the pharmacy's alternative route" in
  the comparison close (the accuracy block carries it). The accuracy intro's second sentence was replaced with a
  conclusion ("The pharmacy sets its mismatch threshold with that error in mind"). 1,672 → 1,595 visible words.
- Humanisation pass: detector CLEAN on the first run (no hard bans). "What still reads as machine-written?" answers
  and fixes: (1) value intro and card 1 said the same thing, rewritten; (2) two blocks opened "For an online pharmacy",
  one changed; (3) tile sentences all had the "X does Y, giving the prescriber Z" shape, varied; (4) the Admin Panel
  tile was a fragment with no verb, rewritten with a subject; (5) "Smart Scales" appeared without FitXpress at first
  mention, fixed. Meta description was 160 characters in the first draft, now 152.
- Render check in Chromium (Playwright, local server): first pass failed the hero (six-line H1 pushed the button below
  the fold at 1280×800; a hero grid override beat the mobile media query and squeezed the 375 layout). Fixed with a
  smaller H1 size scoped to this page and a desktop-only grid rule. Final: no horizontal scroll at 375 / 768 / 1280;
  hero complete at 1280×800; H1 and button above the fold at 375×667. Template caption contrast 3.95:1 raised to
  5.74:1. Screenshots saved: `screenshot-1280.png`, `screenshot-375.png`.
- Overlap check (6-gram shingles): BMI v7 6.4% (logo caption and data lines only; 94% of words unique), compliance
  guide 0.2%, GLP-1 v4 5.9% (data lines), fitness final 16.4% (template lines).
- Written: `fact-sheet.md`, `open-items.md` (27 items; #1 blocking: weight-accuracy figure vs roadmap), Phase 3 section
  in `gate-reports.md`. Not done here: blind judge (coordinator spawns it), handoff package, git, Slack.
- Inspo MCP not used.

## 2026-11-23: G-J round 1 (73/100) and round-2 fix pass

- Coordinator relayed blind judge round 1: 73/100, no hard fails, lowest Sales argument (9/15). Saved verbatim as
  `judge-round-1.json`.
- Coordinator rulings applied to page.md and page.html (kept in sync, checked word for word):
  1. one_fix declined (Vadim's live block order); fixed in place with a "See the patient flow in the demo" button after
     the patient cards, a "See a sample record in the demo" button after How it works, the record CTA as a "Book a
     demo" button, and a benefit on every record tile and on the RTPV step (no "fewer retakes": capture claims stay at
     the confirmed level).
  2. H1 → "FitXpress for online pharmacies: a live weight check before weight-loss prescribing".
  3. Lede and H2s with a named subject; no imperative openings.
  4. Patient cards rewritten as four patient benefits, hedged.
  5. Live capture made explicit: comparison row "Where the photos come from" plus one problem-block sentence.
  6. Manual forms named in one line under the comparison.
  7. Logo caption singular; GPhC February 2025 guidance PDF found through the review's own links, downloaded, read and
     linked; UK GDPR expanded and the data line made UK-specific; photos "within 30 days"; "internal study".
  8. Consultation questionnaire, GLP-1 (expanded), clinical team, compliance team, superintendent pharmacist; "pharmacy"
     29 → 20 in the visible copy; two-item lists in place of the three-item cadences.
  9. FAQ Q4 replaced (video consultations); Q1 rephrased around the pharmacy's own process.
  10. "Related pages" line after the FAQ (BMI feature page, telehealth); insurance and fitness not added.
  11. US spelling kept; question for Asel.
- Cuts to stay in budget: 1,719 → 1,593 visible words (comparison cells shortened, duplicated transfer sentence in FAQ
  5, the disability sentence's follow-on line, `/technology/` link, shorter hero micro-copy, FAQ answers tightened).
- Detector CLEAN on page.md and the visible copy; direct address 0; sentence mean 17.6.
- Re-rendered in Chromium: no horizontal scroll at 375 and 1280; hero button above the fold at both. Screenshots
  replaced.
- Updated: fact-sheet.md (guidance source, changed wording, CTA gaps), gate-reports.md (round-1 response),
  open-items.md (H1, spelling, method wording, roles, the guidance's own verification examples).

## 2026-11-23: G-J round 2 (71/100) and round-3 fix pass

- Coordinator relayed blind judge round 2 (a new judge): 71/100, no hard fails, lowest Conversion (6/10). Saved
  verbatim as `judge-round-2.json`. Last fix pass before the final round.
- Applied: the judge's one_fix (button "See the order flow in the demo" after the comparison); one anchor, `#demo` on
  the form section with a `#form` alias, every button pointing to it; comparison manual column rewritten so each form
  is described correctly; "body metrics" replaced; Smart Scales inputs stated (two live photos and the entered height)
  and the "route other than the patient's own answers" wording dropped; lede now leads with the pharmacy's outcome;
  pricing conclusion added; PMR, prescriber dashboard and order management named in step 3; "declared weight" used
  throughout; "BMI verification" once in FAQ 1 body copy; tile and step endings varied; FAQ: integration question with
  the API documentation link and an ownership question replaced the video-consultation and completion questions.
- Kept as conscious decisions: block order, no MHRA or CQC, USD prices, US spelling (open items).
- Cuts: the physical-disabilities limitation sentence (open item 16-r3), the line under the comparison, shorter tiles
  and steps. 1,689 → 1,594 visible words.
- Detector CLEAN on page.md and the visible copy; direct address 0. page.md and page.html in sync (scripted word diff).
  Re-rendered at 375 and 1280: no horizontal scroll, hero button above the fold at both; screenshots replaced.
- Updated fact-sheet.md, gate-reports.md, open-items.md (7a height dependence, 16-r3, 18b MHRA/CQC, 24a USD).

## 2026-11-23: correction before round 3

- Coordinator: restore the approved physical-disabilities limitation (a boundary sentence; Claims discipline deducts
  when a page drops one, length is deducted only past 1,700). Restored in page.md and page.html: the first sentence of
  `accuracy-formulations.md` §5 verbatim (checked by script against the canon file) plus "Those patients follow the
  pharmacy's alternative route." Nothing else cut.
- Visible copy 1,624 words. Detector CLEAN on page.md and the visible copy (no hard bans, no house-rule hits, no
  unexpanded acronyms, direct address 0). md/html sync check: no content differences (1,624 / 1,623, list numbering).
- fact-sheet.md source row added; open-items 16-r3 closed.

## 2026-11-23: G-J round 3 (75/100), gate not taken; post-round-3 correctness pass; Phase 6 handoff

- Coordinator relayed blind judge round 3 (a new judge): 75/100, no hard fails, lowest Sales argument. Saved verbatim
  as `judge-round-3.json`. Three rounds done (73 → 71 → 75): **gate not taken**, judging stops; publishing needs
  Vadim's explicit decision. page.md status `gate-not-taken-75`.
- Correctness pass (unscored), per the coordinator:
  - GPhC sentence now quotes the February 2025 guidance verbatim in two places ("the person's weight, height and/or body
    mass index"; "a different way to verify the information provided to them by the person"), cost right after,
    repeated closing sentence removed. The word "independently" itself hard-fails the detector's reserved-word check
    even in a quotation, so the guidance's own definition carries the qualifier (open item 17a).
  - Scope stated honestly: FitXpress adds one input (a weight estimate from live photos, calculated with the entered
    height); the pharmacy decides whether it meets its process; FAQ 2 keeps "height is not verified".
  - "Speaks to that last concern more directly" removed; "Results kept private" reworded as the pharmacy's choice of
    patient view; "weight management medicines" where the GPhC is cited; lede no longer keyword-stuffed.
  - Repetition cut (four "with no …" tails, value intro, pilot intro, the redundant comparison row, a clause in FAQ 1):
    1,624 → 1,589 visible words. No boundary sentence cut.
  - Schema: the five `mentions` @ids are not defined on their own URLs (checked live); the page now defines them as
    DefinedTerm nodes in the 3DLOOK Entity Inventory set, as the live insurance and fitness landings do.
- Detector CLEAN on page.md and the visible copy; md/html sync clean (1,589 / 1,588). Re-rendered at 375 and 1280, no
  horizontal scroll; screenshots replaced.
- Phase 6: `README.md`, `TODO.md`, `wordpress-notes.md` written (gate status first; blockers a-f; inbound links;
  template issues; nice-to-haves). fact-sheet.md, gate-reports.md and open-items.md updated.

## 2026-11-23: two post-round-3 changes at Vadim's request (unscored)

- Reorder: the scan-record block now sits right after the problem block, before How it works (value before mechanics;
  matches round 1's one_fix). Seams: weight tile shortened (the problem block already states photos plus entered height);
  band colours swapped; record block button "See a sample record in the demo", How it works button "Book a demo".
  Gaps at 1280×800: about 1,110 / 1,910 / 950 / 1,000 / 2,500 / 1,410 px; no two buttons within one screen.
- Online consultation option: step 1 now names checkout, a re-order, or during or straight after an online
  consultation; comparison closing says the scan and a video consultation can run together; new FAQ "Can the scan run
  during an online consultation?" replaced "How does FitXpress fit into the pharmacy's own verification process?"
  (answered by the problem block); FAQPage JSON-LD synced (four questions). Open item 6a for product (camera in use by
  the call app on the same phone).
- Pricing conclusion shortened to "Each scan is one API request, which means the plan follows the number of checks
  run."; comparison line tightened. Visible copy 1,596 words; detector CLEAN; md/html in sync; screenshots replaced.
- Updated README.md, TODO.md, wordpress-notes.md, fact-sheet.md, open-items.md, gate-reports.md.

## 2026-12-03 — Vadim's decisions applied, judge round 4

- Vadim: (1) «давай без цифр точності поки»; (2) H1 and title confirmed; (3) apply Asel's 11-24 review; (4) add
  anti-fraud live human validation (roadmap row 17 Live 2026-12-03).
- Accuracy block: 3.5% tile, figure sentence and internal-study/NDA sentence removed; H2 "How should the prescriber
  read the weight estimate, and how is patient data handled?"; replacement text from open item [1].
- Asel's review: GPhC quote verbatim with "independently" + definition (re-read in the Feb 2025 PDF); "regulates
  pharmacies in Great Britain"; third-party prescribing assurance sentence in the record block (GPhC review finding,
  CQC not named); comparison reframed as complements (video consultation or clinical records), "during or straight
  after a video consultation" moved into the intro, two repeating rows cut; re-order card "adds fresh evidence at each
  re-order without a separate request"; no-camera-roll sentence under the 11% figure. Clothing left for Whitney.
- Anti-fraud live human validation in the problem block and step 2, iOS/Android SDKs only, "does not confirm the
  patient's identity". Product item 8a: web SDK.
- Length trims: value card 3, pilot step 2 ("assigned randomly" cut), problem bridge. Extractor count 1,854 → 1,847.
- Detector: one accepted hit (verbatim GPhC quotation); SDK expanded at first use. FAQ JSON-LD unchanged and identical;
  md/html word diff clean. Re-rendered at 1280 and 375 (Playwright MCP), no horizontal scroll, screenshots replaced.
- Judge round 4: 70/85, no hard fails, lowest Sales argument; one_fix (restore the figure) declined.
- Updated README.md, TODO.md, fact-sheet.md, open-items.md, gate-reports.md, wordpress-notes.md (status).

## 2026-12-03 — round 5: Vadim's second set of decisions

- Vadim: two arguments for pharmacies (standardized photos via RTPV + anti-fraud → faster prescriber review; the
  weight estimate as a check on the declared weight); weight figure back; Admin Panel optional on every plan; two
  integration options, either one (capture SDK only, price on the demo call; or the full FitXpress solution on the
  USD tiers), corrected from a "start with the SDK" framing before anything was written. Canon updated by the
  coordinator (use-case file, pricing.md, roadmap.md, tech-spec.md); read before editing.
- Copy: lede, meta description (143), strip, problem takeaway + bridge, record block rebuilt (H2, RTPV spelled out
  per tech-spec, six tiles with "Standardized photos" first, Admin Panel on every plan), step 2/3, comparison
  rebuilt (capture vs photos the patient uploads), accuracy block restored (3.5% tile, "internal validation" method
  sentence) plus a methodology button, pricing block with the two options, FAQ 2 conditional, FAQ 3 per option,
  form intro without "We". Disclaimers down to two. Service JSON-LD description and FAQ answers synced; md and html
  JSON-LD identical.
- Cuts for length: patient card 3, comparison row 4, recommended-setup line, anti-fraud clause in step 2. Visible
  copy about 1,680 (comparison once).
- Detector: one accepted hit (verbatim GPhC quotation). md/html word diff clean. Rendered at 1280 and 375: no
  horizontal scroll, hero button above the fold (591 / 527 px); screenshots replaced.
- Docs: fact-sheet.md, open-items.md (§0b; 7 and 16b closed; new 4b, 4c, 2a), TODO.md, README.md, gate-reports.md,
  wordpress-notes.md.
- Judge round 5: 71/85, no hard fails, lowest Search and AI visibility; one_fix (new GEO FAQ instead of the
  consultation FAQ) not applied. After scoring: three time-saving lines hedged (claims discipline); meta now
  "... to each order for the prescriber to review." (142). Screenshots re-rendered.

## 2026-12-03, after round 5: Vadim's product answers (main session, unscored)

Vadim: «сдк нічого не відправляє. ми тільки рахуємо кількість фото. веб сдк не знаю. поріг наче не задається… ми по АПІ передаємо значення. фітекспрес рахує кожен реквест. думаю можна знімати… не знаю про зріст. але думаю що залежить».
- Threshold moved to the pharmacy side everywhere: hero timeline row «Estimate compared with declared weight, order flagged (pharmacy rule)»; record tile «Mismatch check» (FitXpress returns the estimate through the API, the pharmacy's system compares it with the declared weight against its own threshold); accuracy intro; Service schema description and offer item.
- Step 3, SDK-only: «the photos are not sent to 3DLOOK, which counts only the number of photos.»
- Unchanged on purpose: anti-fraud scoped to iOS/Android (web unknown); «during or straight after» a consultation; the entered-height sentence.
- Detector `--channel page`: only the accepted «independently verif» hit inside the verbatim GPhC quote. Backups: scratchpad gphc/page.{md,html}.r5.
- Closed open items: 4b (SDK-only data flow), 5 (threshold), 6 (re-order = one request). Still open: 8a web SDK, 6a same-phone video call, 7a height dependence.
- Screenshots re-rendered after the product-answer edits (headless Chrome, full page trimmed): 1280×10306, 375×15564.

## 2026-12-03, Vadim's «1. так 2. так 3. так» (main session, unscored)

- H1 → «FitXpress for online pharmacies: standardized photos and a weight check before weight-loss prescribing» (both arguments; judge round 5 item 2a).
- SEO title → «Standardized Weight Checks for Online Pharmacies | FitXpress» (60/60; drops «Order-Flow», which the round-5 judge read as e-commerce); keyphrase unchanged and still inside the title. WebPage schema name synced.
- FAQ «Can the scan run during an online consultation?» replaced by «How can online pharmacies check weight before prescribing GLP-1 treatments?» (GPhC, Great Britain, guidance examples, FitXpress alongside them, during or straight after a consultation). Step 1 keeps the consultation placement. FAQPage JSON-LD = visible text (4/4 checked).
- Detector `--channel page`: only the accepted «independently verif» hit. Screenshots re-rendered (1280×10306, 375×15619); hero button above the fold at 375.
- Vadim closed the Whitney items: GPhC framing stays as is (never claim the scan counts as GPhC verification; «регулятор дає розмиті вимоги»), clothing not on the page. Checked page.md: no counts-as / meets-GPhC claim; line 105 leaves the judgement to the pharmacy.
- 2026-12-03 16:22 sent to Asel (DM top-level ts 1796314889.130789 + 3 files in thread), read back OK.

## 2026-12-08, Asel's review of 2026-12-04, items 1, 2, 4, 5, 6, 7 (round 6a)

Source: Slack DM thread reply ts 1796377304.056709 under 1796314889.130789 (her Claude's text plus her own read-through,
7 items). Item 3 (ten blocks to eight, "Vadim to approve") is a separate commit after this one, so it can be reverted alone.
Canon read first: `pricing.md` «Two integration options», `tech-spec.md` (Vadim's 2026-12-03 answers, RTPV wording,
Admin Panel), `roadmap.md` row 17, `terminology-guardrails.md` via the detector.

- **1, SDK-only scope.** Options box in the pricing block (table at 961 px and up, one card per option below; rows: what
  the pharmacy receives, where the photos go, weight estimate and BMI, Admin Panel, pricing). Step 3 now says photos
  stay in the pharmacy's system and no weight estimate is returned, then points to the options; "so" from her
  wording replaced by "and" (terminology §1, "so" before a result). Record block: "The weight estimate, BMI,
  timestamps and Admin Panel come with the full FitXpress solution." Data block: the full-solution scope sentence
  before the five data lines. Her product question (do RTPV and live human validation run with the SDK only?)
  answered from canon: yes, `pricing.md` line 25 lists both as the capture SDK's flow; anti-fraud stays iOS/Android.
- **2, platform.** Comparison cell: "Anti-fraud live human validation in the iOS and Android SDKs; web capture relies
  on RTPV and live capture" (her wording; it claims nothing for web, open item 8a). Roadmap row 17 already says Live
  2026-12-03: nothing to change.
- **4, repetition.** Record intro cut to "Each order arrives with the same evidence, captured to one standard." plus
  the review-time sentence (item 6c needs it). RTPV now spelled out and explained once, in How it works step 2 (its
  first use); anti-fraud named once, in the comparison row; "same pose, framing and distance" kept in full only in the
  first record tile and the comparison row (strip now "taken live, checked before each shot"). The record intro's
  "it does not confirm identity" went with the anti-fraud sentence: no canon line requires it (`roadmap.md` row 17).
- **5, buttons.** Patient-flow and order-flow buttons removed: five in-page buttons (hero, record, How it works,
  methodology, pilot) plus the form. She listed "hero, record, methodology, pilot and form"; the arithmetic (seven to
  five, drop two) keeps the How it works "Book a demo".
- **6, copy.** "a weight estimate to compare with the declared weight" (problem bridge, also the hero lede);
  "Where a third-party service prescribes"; "The pilot measures time from order to prescriber decision." after the
  review-time claim; comparison closing line in her wording.
- **7, Yoast and schema.** Title measured: 562 px of Yoast's 600 at Arial 20 px (Liberation Sans metrics), no
  truncation, title unchanged (Vadim confirmed it 2026-12-03). Keyphrase now in the lede's first sentence ("Weight
  checks for online pharmacies start with the weight the patient declares."), so the Yoast note is true. Schema:
  serviceType "Standardized photo capture and weight estimate for online pharmacy order flows", serviceOutput starts
  with "Two standardized live photos". HTML header comment: status and block order brought up to date.
- **Also fixed (detector, pre-existing in round 5):** API spelled out at first use (record tile "Mismatch check"; step
  3 now "FitXpress API"); "general practitioner (GP)" in FAQ 2 and its JSON-LD. Hero mock source label casing.
- **Checks.** Detector `--channel page` on page.md and the visible HTML copy: only the accepted "independently verif"
  hit inside the GPhC quote; acronyms clean. md/html word diff: structural differences only. JSON-LD in md and html
  parse to the same graph; FAQ questions and answers text-identical to the page. Render (headless Chrome; 375 through
  a 375 px iframe because headless windows stop at 500 px): no horizontal scroll at 375, 768, 1280; hero button above
  the fold at 375 (top 535 px of 667). Visible copy is about 120 words longer than round 5 (the options box).

## 2026-12-08, Asel's item 3: ten blocks to eight (round 6b, commit 20f81f68, waiting for Vadim)

Separate commit touching only page.md, page.html and the screenshots, so `git revert 20f81f68` brings back the
ten-block order of ed902559 without touching anything else.

- New order: hero and logos · problem, with the comparison table as the contrast · what the prescriber receives ·
  How it works, with the patient points as a short row · proof and data handling · integration options, pilot and
  pricing · FAQ · form. The record block stays before How it works (Vadim 2026-11-23).
- Problem block: takeaway → bridge (SDK spelled out) → comparison table (RTPV spelled out at its new first use) →
  "The scan can run alongside a video consultation or the person's clinical records, which the guidance names as
  examples of a different way to verify. Whether the scan meets the pharmacy's process is the pharmacy's decision." →
  compliance-guide link. The old comparison intro's cleft ("What it changes is ...") is gone with it.
- The comparison's closing line ("Photos taken to one standard can be quicker to review, which the pilot measures,
  ...") is dropped: once folded, it sat right above the record intro that says the same thing (her item 6c sentence
  lives there).
- How it works: step 2 heading back to "RTPV guides the capture." (spelled out earlier now); after the steps, a
  "For the patient" row of three short points (no cards) and the BMI feature link, then "Book a demo".
- Same five in-page buttons. Gap from the hero button to the record button is now about 3,150 px at 1280 (the patient
  button used to sit in between).
- Checks: detector (only the accepted GPhC-quote hit), md/html word diff (structural only), JSON-LD unchanged and
  identical, FAQ text-identical. Render: no horizontal scroll at 375 / 768 / 1280; hero button above the fold.
  Visible copy about 1,750 words (A: about 1,810; round 5: about 1,680, same counting).

## 2026-12-08, judge round 6

67/85, no hard fails, lowest Sales argument 7/15 (`judge-round-6.json`, details in `gate-reports.md`). one_fix (new
outcome H1) not applied: reverses Vadim's H1. After scoring, unscored: lede back to the round-5 wording, Yoast note
fixed instead (item 7 alternative, see the correction below). 

**Correction to round 6a, item 7:** the keyphrase opener written into the lede in ed902559 ("Weight checks for online
pharmacies start with the weight the patient declares.") is gone; the lede is the round-5 text again and the Yoast
note in page.md says title and meta description. Reason: round 3 removed the keyphrase from the lede as
keyword-stuffed, and the round-6 judge marked the opener the same way (Sales argument and Human copy). Screenshots
re-rendered (375 / 768 / 1280). A `git revert 20f81f68` now conflicts only on the three screenshots: take either side
and re-render. Fact sheet corrected where the judge found it stale.

## 2026-12-08, round 7: nine blocks (Vadim's middle option on Asel's item 3)

Built on top of d1a49be8 as a new commit (20f81f68 is not reverted, it is replaced).
- Order: hero and logos · problem (one job: why declared weight is a risk, GPhC context; back to the ten-block text) ·
  what the prescriber receives · How it works with the "For the patient" row (Asel's move stays) · comparison as its
  own block, with Asel's closing line from item 6 and no button · accuracy and data handling · integration options,
  pilot and pricing · FAQ · form. Everything else from round 6 (items 1, 2, 4-7) kept.
- RTPV spelled out again in How it works step 2 (its first use in this order); the comparison cell says "RTPV".
  Comparison intro: the cleft "What it changes is ..." became "The scan changes the photo evidence patients send
  themselves."
- Judge-flagged fixes, checked against canon:
  1. "during or straight after an online consultation" (step 1, FAQ 2 and its JSON-LD) → "straight after an online
     consultation". Same-phone capture during a call is unconfirmed (`tech-spec.md`, Vadim «думаю можна»); "during"
     comes back when product confirms it (open item 6a). The 11-23 consultation option stays as "straight after".
  2. 3.5% reference: not added. `proof-points.md` gives "FitXpress deck, real-world conditions" and the page wording;
     `accuracy-formulations.md` and `tech-spec.md` say nothing about what the weight estimate is compared with.
     Question for Vadim (open item 1b).
  3. "body mass index (BMI)" at first use: not applied. `terminology-guardrails.md` §1 (Asel's Doc, amended
     2026-08-25) and CLAUDE.md: BMI, CEO, UK, US, EU are commonly known and not expanded; the GPhC quote spells out
     "body mass index" before the first BMI anyway. The judge prompt now states this house rule next to the spelling
     and currency ones.
- H1 unchanged (Vadim 2026-12-03).
- Judge round 7: 70/85, no hard fails, lowest Sales argument 9/15 (`judge-round-7.json`). After scoring, unscored:
  the 11% label now reads "inadequate or inappropriate BMI verification", the GPhC review's wording, and the record
  block's scope line calls the Admin Panel optional ("... timestamps and the optional Admin Panel come with the full
  FitXpress solution"), both claims-discipline points from the judge. one_fix (replace the options table with two
  lines) not applied: the table is Asel's item 1, approved; listed for Vadim.
- Checks: detector (only the accepted GPhC-quote hit), md/html word diff structural only, JSON-LD identical in md and
  html, FAQ text-identical; renders at 375 / 768 / 1280 with no horizontal scroll, hero button above the fold.
  Visible copy about 1,780 words.


## 2026-12-17, business case block

Asel's prototype (Slack F0CTFH8E24V) judged: round 8, 64/85, hard fail on the assumed inputs (`judge-round-8.json`). Vadim: keep
it as an example, end with the pilot. Applied on top of her file, unscored: GPhC action plan 9012878 citation removed (it is about
"real time photographs"), GP cost £171 → £128 (same basis as band 8a), results recalculated, two assumption notes cut to one.


## 2026-12-18, short version

Asel's 12-18 prototype (Slack F0CTZG7Q8BW, about 2,640 words, her judge run 66/85). Vadim: too much text, the hero needs a real
product image. `page.html` is now the short version built on her file, about 1,700 words:
- Hero: product capture image (`fitxpress/capture-person-and-phone.webp`, live URL fit-works-two.webp) in place of the order timeline.
- H1 (Vadim 12-18, the round-12 judge's wording): "FitXpress for online pharmacies: weight-loss prescribing decisions backed by
  live photos and a weight check". It must name both things a pharmacy can buy. "Fraud prevention" stays out of the H1.
- Eyebrow "Weight checks for online pharmacies" (focus keyphrase in visible copy).
- Comparison block: ITV sentence moved to the problem block (primary itv.com link), action-plan sentence and the GP £128 row
  removed, one cost row left (pharmacist prescriber, £82), saving stated as about £4.10 per order next to $1.50-$2.00 per scan.
- Product facts from Vadim 12-18: photos are stored by the pharmacy in both options, and with the full solution FitXpress deletes
  its copy immediately or within 30 days after processing; the scan replaces the photo upload patients already do, it is not an
  extra step.
- Not applied: "FitXpress flags mismatches" (tech-spec gives the threshold to the pharmacy's system); any gloss on the 3.5% figure.
- Judge rounds 9-13: 72, 70, 72, 72, 79 of 85, no hard fails (`judge-round-9.json` ... `judge-round-13.json`). Unscored after
  round 13: the paragraph under the comparison table (judge's one_fix) and the two "replaces the photo upload" lines.
- Renders at 375 / 768 / 1280 / 1440 with no horizontal scroll; screenshots refreshed. JSON-LD parses, FAQ text matches the schema.
- NOT synced yet: `page.md` and `fact-sheet.md` still describe the 12-17 version (Asel asked to sync). Sent to Asel 12-18.

## 2026-12-21, sync and two copy fixes (Asel)

- `page.md` synced to the short `page.html` (copy, H1, eyebrow, Yoast note, builder notes, JSON-LD). Word check against the HTML:
  only labels differ.
- Copy fixes in both files: pilot step 2 "Every order keeps its existing verification." → "Every order keeps the pharmacy's other
  checks." (the scan replaces the upload, so the old line contradicted it); ITV sentence "three online pharmacies" → "three online
  sellers" (the article says "three different companies").
- Not changed: the formula stays out (Vadim's short version).
- `fact-sheet.md` synced: hero image, H1, eyebrow, buttons, viewports, visible copy, ITV row, £82 row with the Table 8.2.1
  arithmetic, the example arithmetic and the $1.50-$2.00 per scan row; GP £128, action plan 9012397, JAMA and the third-party
  prescribing rows removed with the copy they backed.
- Not re-judged after these edits.
