---
product: fitxpress
type: handoff-todo
vertical: online-pharmacies
status: gate-not-taken-71-r5
date: 2026-12-03
---

# TODO: FitXpress for online pharmacies

> **Gate not taken: 71/85 in round 5 (2026-12-03; earlier 73, 71, 75, 70), weakest axis Search and AI visibility, no
> hard fails. Publishing requires Vadim's explicit decision.** Details for every item: `open-items.md` (numbers in
> brackets; 2026-12-03 decisions in §0 and §0b there).
> Block order: value first (the scan record before How it works), applied after round 3 at Vadim's request
> 2026-11-23; matches round 1's one_fix; not re-scored.

## 1. Blocking

**(a) DONE 2026-12-03 — weight figure [1]:** removed in round 4, restored in round 5 in the `proof-points.md` page
wording with the "internal validation" method sentence (Vadim: «давай точність предікта повернемо»).

**(b) H1 and title [2, 3, 2a].** Confirmed by Vadim 2026-12-03 before the two-arguments decision. The H1 carries
argument 2 only; alternative for his call: "FitXpress for online pharmacies: standardized photos and a weight check
before weight-loss prescribing".

**(c) Product confirmations [4, 4b, 4c, 5, 6, 6a, 7a, 8a].**
- What an SDK-only integration sends to 3DLOOK, if anything (privacy wording depends on it) [4b].
- How the prescriber sees the photos in the full solution (pharmacy app keeps them from the SDK, or the API returns
  them) [4c].
- Live capture without a camera roll picker in every SDK, web included [4].
- Anti-fraud live human validation in the web SDK; if yes, drop "In the iOS and Android SDKs" [8a].
- How much the Smart Scales estimate depends on the height the patient enters [7a].
- Where the mismatch threshold lives: configured in FitXpress or applied by the pharmacy's system [5].
- A re-order scan counts as one API request [6].
- Whether the SDK capture can run on the same phone while the patient is on a video call [6a]; FAQ 2 now answers
  conditionally either way.
- ~~Admin Panel on Starter [7]~~: closed, an option on every plan.

**(d) Whitney and Asel: regulatory framing [17, 18, 18a, 18b, §0].**
- The GPhC paragraph quotes "independently verifies…" verbatim plus the definition (Asel 11-24); Whitney to confirm.
- The comparison contrasts FitXpress capture with photos the patient uploads; the regulator's own examples (video
  consultation, clinical records) are named as what the scan runs alongside [18a].
- Third-party prescribing assurance sentence (Asel's CQC angle, on the GPhC review's finding): name the CQC as well,
  or not [18b, §0].
- Clothing (form-fitting) instruction for the capture: Whitney (Clothing Detector not Live; nothing on the page).

**(g) Round-4 judge points:** applied in round 5 (takeaway line, incumbent contrast in the comparison, disclaimers
down to two, conditional FAQ 2, a button in the accuracy block, "We" in the form block). Not applied: "BMI
verification" stays out of headings (non-competition with `/for-bmi-verification/`); the keyphrase stays.

**(h) Round-5 judge points to weigh (not applied; one round only):**
- one_fix: replace FAQ 2 (consultation, already in step 1 and the comparison intro) with a GEO question on the
  GPhC weight rule, e.g. "How can online pharmacies check weight before prescribing GLP-1 treatments?", answered with
  the two photos + the Smart Scales estimate, ending on "the pharmacy's decision"; mirror in FAQPage. Conflicts
  with the coordinator's round-5 brief to keep the consultation FAQ; Vadim's call.
- No vertical figure (no anonymised online-pharmacy volume or KPI in `proof-points.md`); accuracy block has one figure.
- "Checkout" / "order" / "Order-Flow" read as e-commerce to a superintendent pharmacist; the regulator says "weight
  management". Affects the title and keyphrase Vadim confirmed.
- H1 names a mechanism; the record block opens on RTPV mechanics; tiles 1 and 6 carry no benefit line.
- About 1,690 words against the 1,600 budget; "same pose, framing and distance" three times, "order flow" about eight.
- CQC not named (open 18b); no up-link to `/fitxpress/` (not live).
- Applied after scoring (unscored): the three time-saving lines hedged.
- Not applied: BMI unexpanded in the patient-block link (BMI stays bare by the house acronym list).

**(e) Asel: spelling and pricing [16a, 24a].** US house spelling on a UK-led page; USD prices (the live `/pricing/` is
USD only).

**(f) Katerina: sign-off roles [16c].** Superintendent pharmacist and compliance lead as the people who agree pilot
criteria and judge GPhC fit.

## 2. Before publishing (technical)

- [ ] Build in the theme from `page.html`; delete the two `data-prototype-chrome` blocks (header, footer)
- [ ] Replace the form mock with the shared HubSpot embed, as on the live fitness page; section `id="demo"`, alias `id="form"` (`wordpress-notes.md`)
- [ ] Add the page path to the GTM `fx_vertical` lookup (`online-pharmacies`), now and again after the 301
- [ ] Add the Service, FAQPage and DefinedTerm JSON-LD; check Yoast's WebPage and BreadcrumbList match; validate in validator.schema.org
- [ ] Check the client logo strip with design (UK Meds first; the rest = the shared strip of the live use-case pages)
- [ ] Measure performance; check 1440 px; tab through the page with a keyboard
- [ ] After publish: a test submission shows `generate_lead` (`form_name = fx_lp_demo`, `fx_vertical = online-pharmacies`) in GA4 DebugView and the same `fx_vertical` on the HubSpot contact; `demo_click` fires on each button

## 3. Inbound links when it ships

- [ ] BMI verification feature page: the pharmacy card links down here (both the live `/for-bmi-verification/` and Asel's v7 rebuild)
- [ ] Compliance guide (`/content-hub/online-pharmacy-bmi-verification-a-2026-compliance-guide/`): its down link and demo button point to `/for-bmi-verification/` today; relink to this page and `#demo`
- [ ] `brand-assets/content-strategy/landing-map.md`: flip the online-pharmacies row to `live`, "Link now" = this URL, "Demo button now" = `{URL}#demo`, anchors = weight checks for online pharmacies · FitXpress for online pharmacies · weight check before weight-loss prescribing
- [ ] Grep the published pharmacy and BMI articles that still link the stand-in and relink them
- [ ] When `/fitxpress/` ships: 301 to `/fitxpress/for-online-pharmacies/`, Search Console baseline first, update canonical, breadcrumb (three levels), schema URLs and the GTM row

## 4. Template and site issues found while building (not this page's files)

- [ ] Live fitness landing: consider the same value-first order (scan record before How it works) Vadim chose here
- [ ] Live fitness landing has no `#demo` anchor (its form is the footer at `#form`), while `landing-map.md` rule 4 and Kit slot 15 send article buttons to `{landing}#demo` [21]
- [ ] Fitness prototype 12 px captions (`#808080` on white) measure 3.95:1, under 4.5:1; check the live page [22]
- [ ] Live fitness hero says "results in under 45 seconds after capture"; the one public wording is "under 45 seconds from the photos to structured results" [23]
- [ ] `site-inventory.md` still lists "Starter $1,000/mo (up to 500 scans)"; live `/pricing/` reads "500 API requests included per month" [24]
- [ ] Live insurance graph defines Smart Scales as "scale-weight data"; the entity inventory says "estimated weight data" (this page uses the inventory)

## 5. Nice to have (round-3 judge points without a ruling)

- An H1 or lede that names the paid-for outcome more directly (defensible prescribing without losing orders)
- FAQ headings in search phrasing rather than brand phrasing
- One line in the form block on what happens after submission (HubSpot Meetings opens)
- A button or soft link inside the accuracy block (about 2,500 px without one at 1280×800)
- Sibling links as cards instead of a text line
- A vertical figure in the hero once a client approves one
