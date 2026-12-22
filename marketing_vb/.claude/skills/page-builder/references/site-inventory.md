# 3dlook.ai — site inventory and architecture rules

The Site Blueprint this skill treats as an input. The page list was **re-checked on 2026-12-22** (the findings below keep their own dates, mostly 2026-08-23) against
`https://3dlook.ai/page-sitemap.xml` plus a live read of two use-case pages. Re-pull the sitemap
before trusting it for a placement decision:

```bash
curl -s -A "Mozilla/5.0" https://3dlook.ai/page-sitemap.xml | grep -oE '<loc>[^<]+' | sed 's|<loc>https://3dlook.ai/||' | sort
```

Blog articles are **not** in this file. They live in
`brand-assets/content-strategy/published-articles-inventory.md` (167 articles on 2026-12-22, mapped to hubs) and
are governed by `content-plan.md`. Marketing pages and articles are two different inventories; do
not mix them when checking cannibalisation — check both.

---

## Current pages: 35 in the sitemap on 2026-12-22, grouped by job

### Product and use-case pages

| URL | Product | Job | State |
|---|---|---|---|
| `/` | both | Homepage; **becomes the general 3DLOOK products page** (decision 2026-09-27) | today still FX-led |
| `/fitxpress/` | FX | **FitXpress product parent** (decision 2026-09-27) | today 301s to `/`; the 301 comes off when the page ships |
| `/technology/` | both | How the tech works, cross-product | — |
| `/mobile-tailor/` | MT | Product parent | has 3 children |
| `/mobile-tailor/for-made-to-measure/` | MT | Use-case page | child of MT |
| `/mobile-tailor/for-on-demand-manufacturing/` | MT | Use-case page | child of MT |
| `/mobile-tailor/for-uniforms/` | MT | Use-case page | child of MT |
| `/fitxpress/for-connected-and-digital-fitness/` | FX | Use-case page | already on the target pattern; final copy approved 2026-10-07 (`workspace/pages/for-connected-and-digital-fitness/page-final-2026-10-07.html`), redesign **live** (seen 2026-12-22: H1 "A mobile gym body scanner alternative for fitness apps", FAQPage schema) |
| `/fitxpress/for-glp-1-programs/` | FX | Use-case page | **live** (WP 45733, at this URL since 2026-12-11; `/glp-1-programs/` 301s here), FAQPage schema, form `#form` |
| `/fitxpress/for-bariatric-programs/` | FX | Use-case page | **live** (WP 45766, December 2026), FAQPage schema, form `#form` |
| `/wrist-measurement/` | Wrist | Product page | **live**, FAQPage schema |
| `/meet-us/` | both | CES 2027 event page | **live**, `noindex` but listed in the sitemap |
| `/for-bmi-verification/` | FX | Feature page (BMI verification) | at root; moves to `/fitxpress/bmi-verification/` (301) when rebuilt. URL per `landing-map.md` (2026-09-29, a feature page, so no `for-`); **role (Vadim, 2026-11-09):** explains the feature, routes to the use-case landings that sell, and holds keywords ("bmi verification", pos ~6; since 2026-08 also the brand query "fitxpress", while `/fitxpress/` 301s to `/`). It is not a selling landing. Rebuild from Asselya's mockup v3, review `workspace/pages/bmi-verification/review-2026-11-09-asselya-ru.md`. **The rebuild is not live on 2026-12-22:** the page still serves the old version (modified 2026-02-04, ~500 words, no FAQ) |
| `/for-online-pharmacies/` | FX | Use-case page (online pharmacies, UK-led) | **planned, Vadim 2026-11-09.** Reverses the 2026-10-22 note that the BMI page supersedes a pharmacy page: the BMI page now explains and routes, so pharmacies need their own selling landing. At the root until `/fitxpress/` ships, then `/fitxpress/for-online-pharmacies/` (301), as with insurance. Work in `workspace/pages/for-online-pharmacies/` |
| `/structured-body-data-for-telehealth-digital-health-programs/` | FX | Use-case page | at root; moves under `/fitxpress/for-…/` (301) only when rebuilt; best-built page on the site — finding 6 |
| `/for-insurance-underwriting/` | FX | Use-case page | **live 2026-10-21, temporarily at the root.** It is the first new FX vertical page since the hierarchy decision. It stays at the root until `/fitxpress/` ships, because a child of a missing parent would carry a breadcrumb to a 404 (Asselya, 2026-10-21). Then it moves to `/fitxpress/for-insurance-underwriting/` with a 301 (Vadim, 2026-10-21). Shared form `FX \| LP \| Demo` (`11acb23a`), anchor `#form`; `Service` + `FAQPage` (4 questions) schema; indexed the same day. Copy: `workspace/pages/for-insurance-underwriting/page-final-2026-10-02.md`, live snapshot `published-live-2026-10-21.md` |
| `/pricing/` | both | Public pricing, FX and MT tabs | live figures |

### Proof, resources, conversion

`/case-studies/` (index only — **no individual case-study pages exist**) · `/content-hub/` (blog hub)
· `/content-hub/harnessing-ai-and-3d-tech-to-accelerate-mtm/` · `/content-hub/webinar-2023-ecommerce-trends/`
· `/ebook-the-next-big-leap-in-health/` (gated asset) · `/contact-us/` · `/partners/`

### Company and legal

`/about-us/` · `/careers/` · `/sitemap/` · plus 11 policy and terms pages
(`/privacy-policy/`, `/cookie-policy/`, `/refund-policy/`, `/terms-and-conditions/`,
`/terms-and-policies/`, `/fitxpress-privacy-policy/`, `/fitxpress-customer-terms-conditions/`,
`/mt-customer-terms-conditions/`, `/privacy-notice-for-european-residents/`,
`/privacy-notice-for-california-residents/`).

---

## The architecture gaps — read before placing any page

**1. FitXpress gets its own parent: `/fitxpress/` (Vadim, 2026-09-27).** This replaces the 2026-08-23
rule "the homepage is the FitXpress parent". Why: three products (FitXpress, Mobile Tailor, wrist
measurement) cannot share one homepage as a product page. The pre-March `/fitxpress/` ranked 3.1 for
"ai body scanner" against 5.6 for the homepage today, and the brand query "fitxpress" is split across
4–8 URLs. The plan and its risks are in `workspace/research/seo-fitxpress-2026-09/2026-09-25-fitxpress-seo-plan.md` §9.0.

Both products now have the same shape:

| Product | Parent | Children |
|---|---|---|
| FitXpress | `/fitxpress/` | `/fitxpress/for-{vertical}/` |
| Mobile Tailor | `/mobile-tailor/` | `/mobile-tailor/for-{vertical}/` |
| (general) | `/` | links down to each product parent |

**Migration rules:**
- `/fitxpress/` ships first and the `/fitxpress/` → `/` 301 comes off.
- Root-level FX pages move with a 301 **only at the moment they are rebuilt** in the use-case release. Never a separate redirect wave.
- `/fitxpress/for-connected-and-digital-fitness/` already has the target URL; only its breadcrumb (`?page_id=36425`, 404) needs fixing.
- `/fitxpress` without the trailing slash must 301 to `/fitxpress/`. Today it goes to `/content-hub/fitxpress-admin-panel-launch/`.
- Save a Search Console baseline before every move.
- The homepage keeps a strong FitXpress block linking to `/fitxpress/`, because today it holds "ai body scanner" and most external links.


**What FitXpress verticals genuinely lack** is an in-body link down from their parent — see the
linking finding below. And the homepage itself carries the same problems the vertical pages do: H2
"Leveraging accurate 3D body data" uses a banned word, and its meta description still sells "a diverse
set of industries" while the H1 sells health and fitness only. Homepage positioning is out of this
skill's scope; the mismatch is recorded here so nobody treats the homepage as a style model.

**2. No individual case-study pages.** `/case-studies/` is an index with nothing under it, while
`brand-assets/product-info/case-studies/` holds six real cases with metrics (Safariland 15.5K
scans/year, Burlington Medical 11.5K, Yazen 34K, UK Meds 7.5K, Jim's Formal Wear 3.2K, Generation
Tux). Every vertical page's proof slot therefore has nowhere to link. Until case-study pages exist,
case cards link to the index and the case detail lives on the vertical page itself — and that
limitation is stated in the handover.

**3. One page carries real schema; the other five do not.** Checked 2026-08-23 across all six
vertical pages plus home, `/technology/`, `/pricing/`, `/mobile-tailor/` and `/case-studies/`:

| Page | Words | FAQPage | Service |
|---|---|---|---|
| `/structured-body-data-for-telehealth-digital-health-programs/` | ~1,613 | **yes, 13 questions** | **yes**, with `audienceType` and `areaServed` |
| `/fitxpress/for-connected-and-digital-fitness/` | ~1,352 | no | no |
| `/for-bmi-verification/` | ~659 | no | no |
| `/for-insurance-underwriting/`, moving to `/fitxpress/for-insurance-underwriting/` (added 2026-10-21, live read) | ~1,180 | **yes, 4 questions** | **yes** |
| `/mobile-tailor/for-uniforms/` | ~1,224 | no — despite 11 visible FAQ questions | no |
| `/mobile-tailor/for-made-to-measure/` | ~1,201 | no | no |
| `/mobile-tailor/for-on-demand-manufacturing/` | ~1,163 | no | no |
| home, technology, pricing, mobile-tailor, case-studies | — | no | no |

Everything except the telehealth page runs Yoast's default `WebPage` / `Organization` /
`BreadcrumbList` graph only. Two consequences: `/mobile-tailor/for-uniforms/` has eleven answers that
are invisible to AI search, and there is already a **working in-house template** to copy from — the
telehealth page. Every page this skill builds ships FAQPage plus Service schema, modelled on it.

**4. The live pages break the current guardrails.** Observed 2026-08-23:
`/for-bmi-verification/` runs H2 "Leveraging accurate 3D body data" and "Get the best-in-class tech"
— `leverage` is banned by CLAUDE.md §6 and "best-in-class" is an anti-positioning violation.
`/mobile-tailor/for-uniforms/` runs H2 "Revolutionize Your Uniform Fitting Process" — `revolutionize`
is banned. Both pages predate the guardrails. Treat them as rewrite candidates, not as style models,
and never copy their phrasing into a new page.

**5. `/for-bmi-verification/` is the outlier.** ~659 words, no FAQ, no case cards, no customer
quote — roughly half of every other vertical page on the site. It is the first rewrite candidate, for
the missing FAQ and schema: its length is close to the 1,100-1,300-word budget set on 2026-09-30.

**6. The benchmark to build against is already on the site.**
`/structured-body-data-for-telehealth-digital-health-programs/` (published 2026-07-16, modified
2026-07-24) is the one vertical page written to the current standard: a scoped-accuracy H2
("repeatability over a single number"), a three-way comparison block ("FitXpress vs. in-clinic scans
vs. consumer photo apps"), a 13-question FAQ with FAQPage schema, Service schema carrying
`audienceType` and `areaServed`, and no banned words in its headings. Read it before drafting, for its
schema and claims discipline: its length is no longer the target (2026-09-30). Its one
flaw is the slug: it sits at root with a non-pattern address. It moves under `/fitxpress/for-…/` with a 301 when rebuilt.

---

## URL rules

- FitXpress use-case page: `/fitxpress/for-{vertical}/` (decision 2026-09-27).
- Mobile Tailor use-case page: `/mobile-tailor/for-{vertical}/`.
- Do not create new FitXpress pages at root. Existing root-level ones move with a 301 when rebuilt.
- One vertical, one address. A campaign duplicate is a landing page at its own URL, never a copy of
  the use-case page.
- Latin slug, no dates, no numbers, no parameters. Canonical to self — never to the parent.
- A URL change means 301s plus a Search Console baseline saved first. Never rename silently.

## Internal linking — four directions, all mandatory

Per `brand-assets/content-strategy/content-strategy-guidelines.md`:

1. **Up** — to the parent: `/` for FitXpress, `/mobile-tailor/` for Mobile Tailor.
2. **Sideways** — to two sibling verticals of the same product.
3. **To the hub article** for this vertical in the content hub (from
   `published-articles-inventory.md`), plus one supporting article.
4. **Down / across to conversion** — `/pricing/`, `/case-studies/`, and the relevant gated asset.

And the reverse: the parent must link **down** to every vertical page it owns.

**Known gap:** neither parent does this in the body today. The homepage links its three FitXpress
verticals only through the header's "Use Cases" dropdown — zero in-body links — and `/mobile-tailor/`
links its three children the same way. Site-wide navigation is a real link, so this is not a G-A
failure, but a vertical block on the parent is the missing piece, and it is worth requesting in the
handover for every new page: one card, in the body, on the parent.

## Pricing — what may appear on a page

`/pricing/` is public and is **the only source for a price on a page** (terminology guardrails §1.12,
synced 2026-11-30). USD only, copied on the day of writing, in its wording. The table is what it carried
on 2026-11-30, for orientation and not for copying:

| Product | Tiers as published |
|---|---|
| FitXpress | Starter $1,000/mo, 500 API requests (additional $2.00 each) · Pro $1,500/mo, 1,000 API requests (additional $1.50 each) · Personalized custom, above 1,000 requests · no integration fee |
| Mobile Tailor | Basic $499/mo (up to 100 scans) · Premium $999/mo (up to 500 scans) · Enterprise custom |

Rules:

- A vertical page names the entry tier and links to `/pricing/`. Silence about money reads as
  "expensive and evasive" and loses the buyer before the form.
- **Never** publish a rate from `brand-assets/product-info/pricing.md` that the live page does not
  carry. The additional-request rates of Starter and Pro are public since the 2026-11 `/pricing/`; the
  2,500 to 20,000 tiers are not.
- **Prices stay on landings and `/pricing/`** (§1.13). A deck, one-pager, article, post or outbound
  message made from a landing drops the plan block and links to `/pricing/`.
- **Never** publish Mobile Tailor customer ARRs. They are sales-anchoring figures, full stop.
- **Known conflict:** `pricing.md` states Mobile Tailor pricing is "custom (enterprise contract)"
  while `/pricing/` publishes $499 and $999 MT tiers, and its FitXpress volume table does not match
  the published tiers either. Per guardrail #2 this conflict is never averaged and never silently
  resolved — take the figure from the live page, and put the discrepancy in Open items so `pricing.md`
  gets re-synced.

## Platform facts

WordPress with Yoast SEO (`post-sitemap.xml`, `page-sitemap.xml`, `job-sitemap.xml`). Yoast owns the
meta title, description, canonical and the base schema graph. Titles ≤ 60 characters, descriptions
≤ 155. Publishing happens outside this pipeline — see `handoff-kit.md`.
