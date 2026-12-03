# Pricing — FitXpress

## Recommended pricing (per request, tier-based)

| Requests / month | Subscription / month | Per-request rate | Per-request over limit |
|------------------|----------------------|------------------|------------------------|
| 500 | $1,000 | $2.00 | $2.00 |
| 1,000 | $1,500 | $1.50 | $1.50 |
| 2,500 | $3,125 | $1.25 | $1.25 |
| 5,000 | $5,000 | $1.00 | $1.00 |
| 10,000 | $7,500 | $0.75 | $0.75 |
| 20,000 | $10,000 | $0.50 | $0.50 |

Custom pricing available above 20K/mo.

**No integration fee** (Vadim, 2026-09-30). Public: say it on pages, in outbound and in posts. It is an
advantage over competitors. Page wording: "Plans start at $1,000 a month for 500 API requests, with no
integration fee." (unit corrected 2026-11-30 from the live `/pricing/`; it was "up to 500 scans")
**Wrist Measurement has no integration fee either** (Vadim, 2026-10-22), so the homepage chip «No integration fee» covers both API products; Mobile Tailor needs no integration at all (SaaS dashboard, scan link or widget).

## Two integration options: capture SDK only, or the full FitXpress solution

Vadim, 2026-12-03 («старт не тільки с сдк. можна або інтегрувати тільки сдк або повністю все рішення фітекспрес»). A customer chooses one of two:

1. **Capture SDK only.** For a customer that needs only the photos: the capture flow (Real-Time Pose Validation, anti-fraud live human validation) produces standardized photos, and the customer stores them in its own system. **Pricing is separate and agreed on the demo call**: no public number, the tier table above does not apply. Not a trial and not a mandatory first step.
2. **The full FitXpress solution** (measurements, body composition, Smart Scales weight estimate, 3D model, API): the tier table above.

Public wording: "Pharmacies can integrate the capture SDK on its own, when they need only the standardized photos, or the full FitXpress solution. Pricing for the SDK-only option is agreed on the demo call." First offered to online pharmacies. Data flow (Vadim, 2026-12-03): **the capture SDK sends no photos to 3DLOOK**; 3DLOOK only counts the number of photos (for billing). Page wording: "the photos are not sent to 3DLOOK, which counts only the number of photos."

**Admin Panel:** an option on every plan (Vadim, 2026-12-03), not a Starter-or-above feature.

## How a customer starts (no self-serve trial)

Vadim, 2026-10-14. There is no trial before the contract.

1. **Demo call.**
2. **Demo page access.** After the call, the prospect gets a demo page to walk through the flow and run
   scans themselves. Typically 2 weeks and 100 scans.
3. **First month free, after the contract is signed.** Up to 200 scans for integration and testing, with
   full SDK access (Android, iOS, React, API). There is no sandbox, so this month is where the customer
   tests against the production API.
4. **Paid plan.** Billing follows the plan and the monthly request volume (table above).

Open question: does the 200 in month one count only scans, or every billable request? Goal models and
progress comparisons draw from the same API limit as scans.

Never call any of this a "free trial". On site pages the action is "Book a demo" (Vadim, 2026-09-27).

**Public copy has no figures (Vadim, 2026-10-14).** Pages, posts and client-facing text may describe the
path (demo call → hands-on demo access → free first month after signing → plan) but never name the
2 weeks, the 100 scans or the 200 scans. Sales keeps these flexible per deal.

## How agents should use pricing in messaging

> **Written content, since 2026-11-30** (`terminology-guardrails.md` §1.12-1.13, Asselya's Doc): prices
> appear only on product and use-case landings and on `/pricing/`, in USD, copied from the live
> `/pricing/` on the day of writing. This file is **not** a price source for published text. Articles,
> posts, outbound, decks and one-pagers state no price and imply none ("affordable", "low-cost", a cost
> comparison with a named alternative). They link to `/pricing/` or take the question to the call.
> The range hint and the exact tier price that used to be listed here are for sales conversations only.

- **Don't lead with price** in cold outbound. Lead with outcome / business case.
- **Range hint, on a sales call only**, if budget is the conversation: "Pricing scales from ~$1K to ~$10K/month depending on volume."
- **Never offer a "free trial" in outbound** (message-sequencer rule 5; `outbound_pack.py` blocks the phrase).
  The ask is a demo call. Demo access and the free first month come after it, from sales.
- **If a prospect asks for a specific tier price:** in writing, link to `/pricing/`. On a call, sales gives the exact number from the table above.

## Mobile Tailor pricing

Mobile Tailor pricing is custom (enterprise contract). Reference internal customer ARRs for anchoring:
- Safariland: $256K ARR
- Burlington Medical: $309K ARR
- Generation Tux: $77K ARR (⛔ don't use as an anchor from 2026-11: account status changed, details in the private repo `board/2026-q3/`)
- Jim's Formal Wear: $51K ARR

In outbound, do NOT cite specific MT customer ARRs publicly. Use these only for sales conversations and pricing benchmarks.
