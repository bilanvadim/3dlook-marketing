# Guardrails and humanisation — the pass that runs after the draft

Phase 3, pass 3. It runs **after** the copy is drafted, as its own step, never as a mental note while
writing. Writing and editing pull in opposite directions; a drafter policing their own tells does
neither job well.

Why it exists: a page that reads as machine-written loses the buyer before the offer lands. The reader
rarely thinks "this is AI". They think "this is a template" and close the tab. On a vertical page that
costs a demo request. And on 3DLOOK pages there is a second cost — a diligence reader who catches an
unsourced number stops evaluating the product and starts evaluating whether anything on the page is
true.

A detector pass, then four layers, in this order. Do not fix while sweeping; mark first, then rewrite.

---

## Layer 0 — run the detector first

```bash
python3 brand-assets/style-guides/scripts/detect-ai-tells.py workspace/pages/{slug}/draft.md --channel page --summary
```

Mechanical hits in a second, so the four manual layers below start from what is left rather than
from scratch. Read `hard_fails` (fix every entry; line numbers point at the original file),
`house_rule_violations` (Title Case, bold-headed lists, monotone rhythm, list-to-prose ratio) and
`verdict`. Density budget for a page is 6 markers per 1,000 words; `REWRITE` means redraft the
section, not patch the line.

Three register checks run on the `page` channel only (Asselya's pass on the insurance landing,
2026-10-02) and land in `house_rule_violations`: **direct address** above 12.5 "you / your" per 1,000
words, **acronyms not expanded at first use** (with the line of the first bare use), and **"vs" in a
heading**. Fix all three before Layer 1.

The detector is a floor. It cannot see elegant variation, an argument that never commits, or an
ending that resolves too neatly, and it reports zero on plenty of copy that still reads generated.
Run it, then read.

The cross-channel catalogue is `brand-assets/style-guides/ai-tells-sweep.md` — same source skill,
same tell list, with the article / social / DM profiles alongside this page-shaped one. This file
stays the authority for pages, because layers 1 and 2 (editorial guardrails, terminology) are
page-specific and the catalogue does not restate them.

---

## Layer 1 — Editorial guardrails audit (`brand-assets/style-guides/editorial-guardrails.md`)

Run the 11 principles as an explicit checklist. The five that break pages most often:

- **#1 Substantiation.** A claim with no internal figure or citable source is removed or converted to a
  qualitative dependency statement. Marketing-confident verbs get hedged: **supports**, **may reduce**,
  **can help** rather than **faster**, **reduces**, **eliminates**.
- **#2 One number, everywhere the same.** Every figure byte-identical across hero, body, FAQ and
  disclaimer. Two conflicting figures are never averaged: keep the defensible one or go qualitative.
- **#3 Reserved words.** "independent", "validated", "third-party" only with a named external party and
  a citable output. Defaults: **internal validation**, **benchmark participation**, **dataset
  enrichment**. State the negatives plainly: not peer-reviewed, not third-party validated, not
  clinically certified.
- **#4 No bare headline percentages.** ">95%" invites "of what, measured how, over how many sessions?"
  Replace with a qualitative claim plus one concrete sub-figure plus "detailed methodology available
  under NDA".
- **#6 Medical framing.** "FitXpress is not a medical device." State the boundary directly:
  "positioned as" is banned for product, intended-use and regulatory statements (terminology guardrail
  §2.10). For intended use: "FitXpress does not diagnose conditions, make clinical decisions, or
  determine treatment eligibility." Never assert that a framework "does not apply". Compliance is
  framed on data-privacy frameworks instead of medical-device ones.

Then the mechanical rules:

- **M1 — expand every acronym at first use.** Universal, including the authorities (FDA, ICH, GCP).
  The commonly known ones stay bare: AI, WWW, iOS, BMI, CEO, UK, US, EU. Run a first-use scan over the
  finished page, not from memory.
- **M2 — no stacked negation.** One clear boundary sentence. No chained negatives, no parenthetical
  "is — and is not —", no "necessary but not sufficient".

Anything bent goes to the **Open items** block for Asselya, per principle #11. No silent editorial
decisions.

---

## Layer 2 — Terminology (`brand-assets/content-strategy/terminology-guardrails.md`)

Asselya's word-level rules. Grep the page for each of these:

| Banned | Use instead |
|---|---|
| em dash (—) | comma, full stop, or brackets. Banned in all contexts, no exceptions |
| "objective" (about our output) | standardized, timestamped, structured, repeatable |
| "reader", "audience", "the following sections", "below" | describe the business reality, never the reading experience |
| "this article", "this guide", "our content" | cut, or define scope in a scope note |
| "by hand" | manually |
| "plus" (stacking capabilities) | including, such as, along with, as well as |
| "let" | allow |
| "so" (introducing a benefit) | reducing…, helping to reduce…, which can reduce… |
| "positioned as" (product, intended use, regulatory status) | state the boundary directly: "FitXpress is not a medical device" |
| "what trips people up", "the mistake buyers make", "what most teams misunderstand" | name the components of the issue |
| "do the heavy lifting" and other behavior attributed to concepts | "matter", "apply", "determine" |
| corrective negation "X, not Y" | lead with the recommended approach and its purpose |
| corrective "rather than" ("a report rather than a live feed") | state the characteristic, then the limitation in its own sentence |
| "Body Mass Index (BMI)" | "BMI" — commonly known, never expanded |
| "IEEE-certified", "recognized / validated / backed by IEEE", "IEEE Grand Challenge", "member of IEEE standards", a standalone IEEE logo in a trust strip | the two approved sentences in `proof-points.md`, verbatim (§2.11) |
| "80+ body metrics"; BMI, BMR or body composition called body measurements | "80+ body measurements"; BMI and BMR are calculated metrics; body composition is an estimate (§2.13) |
| generic "organization" where the actor is known, or as a formal swap for "company" / "customer" in product, sales or implementation copy | the specific actor: company, customer, provider, clinic, pharmacy, employer, program, operator, care team, research sponsor, public institution. "Organization" only for a mixed or unknown entity type, or institution-level governance, policy or legal responsibility (§2.14) |
| British spelling, whatever the page's market: organisation, authorisation, anonymised, programme, centre, labelled | US spelling (§1.11, synced 2026-11-30). Quotations inside quotation marks and proper names keep the source's |
| a price in pounds, euros or any converted figure; a price that differs from the live `/pricing/` | USD, copied from `/pricing/` on the day of writing, in its wording: "$1,000 a month for 500 API requests" (§1.12). A new figure needs Vadim |
| "hub", "cluster", "pillar", "bridge", "supporting content" as a page-role label in a heading, anchor or sentence | the concrete topic, question, workflow or decision; "Content Hub" as the visible site section stays (§1.10) |

Five construction rules on the same page, from Part 1 of the guardrails:

- **No content-plan labels.** A heading names the visitor's question ("How does prior GLP-1 treatment
  affect BMI documentation at bariatric intake?"), never the page's role in our architecture ("The
  GLP-1 bridge: …"). The detector reports these as the soft category `cluster_labels`.

- **Write relationships explicitly.** "depends on", "varies by", "is determined by" instead of
  compressed phrasing the reader has to decode. Avoid *"the historical records the feature needs scale
  to what is being compared"*; prefer *"the historical records required depend on the type of
  comparison"*.
- **No presumed audience reaction.** Define the issue and name its components.
- **No behavior attributed to concepts.** Two properties *matter*; they do not *do the heavy lifting*.
- **Anchor every citation.** Links go on the meaningful phrase, and third-party sources are
  high-quality neutral sites. No vendor blogs, ours or a competitor's.

Two judgement calls instead of bans: **we / our** — only where ownership matters, otherwise reframe
around the buyer's workflow; **you** — acceptable on a vertical page's conversion sections and
practical guidance, avoided in the educational blocks, which stay authoritative. On a vertical page the
judgement has a number since 2026-10-02: at most 12.5 per 1,000 words. Explanatory sentences name the
actor (the carrier, the platform, the clinic); "your" stays for ownership and control (your threshold,
your systems) and the calls to action. Asselya's read of the insurance v2 at 23.7 per 1,000: "too much
for enterprise."

### Layer 2b — deduplication and explicit construction (Asselya, 2026-10-02)

Read the finished page once more, block by block, for these five. Each was an edit on the final
insurance page (`workspace/pages/for-insurance-underwriting/comments-asselya-2026-10-02.md`).

- **Said once.** The problem sentence does not restate the hero; the FAQ does not repeat a block above
  (the shadow-evaluation and internal-only questions were cut for this). Mark each repeat and keep the
  better-placed one.
- **A subject in every sentence.** No fragments in data lines ("Tied to anonymized IDs" became "Scan
  records use anonymized, randomly generated identifiers"), no "it" without a clear antecedent, and no
  action attributed to a thing that cannot act.
- **The relationship spelled out.** "determines whether", "can be delivered to", "when enabled for the
  deployment". Compressed phrasing ("a gap above your threshold comes back flagged") is rewritten.
- **Formal headings.** Question H2s where the section answers one ("How accurate is FitXpress, and how
  is underwriting data handled?"); "compared with" in place of "vs"; no "Prove it", no figurative
  phrases ("kept its weight", "where it leaks"), no time words that need decoding ("before day one").
- **No corrective negation as an opener.** State what the product does and where the result goes; the
  one licensed negation stays the product boundary.

The one licensed negation: a product, clinical, legal or regulatory boundary. *"FitXpress supports
clinician review; it is not a diagnostic tool."* That is the exception, and it is used once. The same
licence covers corrective "rather than" when the contrast states a real boundary.

---

## Layer 3 — Tone and AI signatures (`CLAUDE.md` §6, `about-me.md`)

Banned words: **leverage, utilize, harness, robust, seamless, comprehensive, revolutionize,
cutting-edge, game-changer, disrupt, delve, navigate** (figurative), **tapestry, realm**.

Banned phrasings: "In today's fast-paced world…", "Unlock the power of…", "Are you struggling
with…?", "It's no secret that…", "AI-powered" as a standalone value claim, "Furthermore / Moreover /
Additionally" opening sentences.

Banned constructions: **"not just X — it's Y"** and any negative-parallelism variant. **Rule-of-three
punch triads** ("fast, reliable, scalable"). Both are the most reliable AI signature in English
marketing copy and both are hard fails at the judge.

Anti-positioning: never lead with "most accurate", "best-in-class" or "industry-leading". 3DLOOK sells
a trusted workflow layer, and accuracy is scoped, not claimed. Never position the product as "just an
API" either.

---

## Layer 4 — AI tells sweep

### Content

- **Inflated significance** — "a key milestone", "a new era". Say what it does.
- **Borrowed authority** — "experts agree", "studies suggest" with no study named. Name the source or
  cut the claim. On this site that is also guardrail #1 and #3.
- **Empty participial tails** — "…, underscoring our commitment", "…, highlighting the importance of".
  No information. Delete the whole clause; the sentence is finished without it.
- **Brochure adjectives** — "vibrant", "state-of-the-art", "bespoke". Replace with the specific fact
  that made you reach for the adjective, or cut.
- **The challenges-and-opportunities template** — "While challenges remain, the outlook is promising."

### Language

- **Avoiding the plain verb** — "serves as", "represents", "constitutes" where "is" would do.
- **False ranges** — "from strategy to execution", "from startups to enterprises". Poles chosen for
  rhythm, not meaning.
- **Elegant variation** — calling the same thing "the platform", "the solution", "the system" across
  four paragraphs. Repeat the word.
- **Latinate padding** — "in order to" for to, "prior to" for before, "facilitate" for help.

### Structure and formatting

- **Bold-headed vertical lists** where prose would carry the argument. A list is for genuinely parallel
  items, not for making three sentences look organised.
- **Title Case In Every Heading.** Sentence case reads as written by a person.
- **Emoji** in headings or bullets on a B2B page.
- **Uniform paragraph length.** Three-sentence blocks all the way down is the clearest structural tell
  there is. Vary deliberately: a one-line paragraph, then a long one that takes its time.

### Voice

- **Assistant residue** — "Let's dive in", "In this article, we will explore", "Here's everything you
  need to know".
- **Hedging stacks** — "It could potentially be argued that in some cases…". Commit or cut. This is
  distinct from guardrail #1 hedging, which is one deliberate verb ("may reduce"), not a pile of them.
- **Slogan endings** — a closing line that resolves everything neatly. Real pages end on the next
  action.
- **No opinion anywhere.** A page that only states and never judges reads as compiled rather than
  written. Somewhere 3DLOOK should say plainly what the right way to run this workflow is, and be
  willing to be disagreed with.

---

## Positive checks — copy with a person behind it

Stripping tells produces sterile copy, which is its own tell. The pass finishes only when these are
also true:

- [ ] **Specific over abstract.** "15,500 scans a year across a distributed uniform program" beats
      "significant deployment experience".
- [ ] **Varied rhythm.** Short sentences next to long ones, on purpose.
- [ ] **The buyer's own words**, from the use-case file, `audience.md` and real calls — not internal
      vocabulary.
- [ ] **Complexity admitted.** "Repeatability holds under a controlled capture protocol; it degrades
      with loose clothing" is more credible than a page where everything is a fit.
- [ ] **A boundary stated.** What the product does not cover, said once, plainly. Nothing reads more
      human than a limit — and on this site it is also guardrail #6.
- [ ] **Numbers that are real**, traced to `proof-points.md`, and flagged as pending where they are
      not.

---

## Closing question

Ask once, honestly: **"what here still reads as machine-written?"** Give 2–4 answers and fix those.
That second round is what separates technically clean copy from copy with a person behind it.

## Related agents

`mvb-core:brand-checker` is the deep check — it verifies numbers against `proof-points.md`, tokens
against `DESIGN.md`, and the M1/M2 rules. Use it on the finished page before the blind judge if the
page carries a lot of figures. Do not use `mvb-social:post-brand-checker` — that is a 10-point social
post check, not a page check. Neither replaces this pass, and neither replaces the blind judge.

## Scoring the axis

**Human copy** is worth 10 points on the scorecard. Rubric in `gates-and-scorecard.md`. Score before
fixing, not after: across many pages, the first number tells you whether the problem is one draft or
the drafting prompt.
