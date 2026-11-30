# Editorial Guardrails for 3DLOOK Materials

> **Append this block (or a link to this file) to the brief of any future 3DLOOK content/agent run** — blog, SEO, outbound, social, whitepaper, demo deck. These encode how the editorial team (Asselya, Whitney, Vadim) reviews 3DLOOK claims at publish time. Applying them up-front in the brief prevents rework.
>
> Established: 2026-06-09, from the FAQ-article review cycle (v2-asselya rewrite + Whitney/Asselya editorial pass).

---

## 1. Claim substantiation — cut what you can't back

If a statement ("this error is fine for X", "best in class", "lower end of the range") is not directly supported by an internal figure or a citable source, remove it or convert it to a qualitative dependency statement. Marketing-confident benefit claims get hedged: prefer **supports** / **may reduce** / **can help** over **faster** / **reduces** / **eliminates**.

## 2. One number, everywhere the same

Every quantitative claim must be byte-identical in all sections (body, question lists, FAQ, disclaimer). If two figures conflict, never average them — keep the single defensible one or replace both with a qualitative statement. Conflicting numbers are the first thing a diligence reader catches.

## 3. "Independent" / "validated" / "third-party" are reserved words

Never use them unless independence is provable with a named external party and a citable output. Default framings: **internal validation**, **benchmark participation**, **dataset enrichment**. State the negatives plainly and consistently: *not peer-reviewed, not third-party validated, not clinically certified*.

> **IEEE, by name (2026-09-14, `terminology-guardrails.md` §2.11).** The same discipline now has a named case, because IEEE has raised an issue with incorrect claims 3DLOOK was making. Two sentences are approved and are used verbatim: *"Winner, 2019 Retail Digital Transformation Grand Challenge, run by the 3D Retail Coalition with Kalypso and IEEE."* and *"Participant in the IEEE 3D Body Processing working group, which is developing standards for mobile body scanning."* Never "IEEE-certified", "certified by IEEE", "IEEE-recognized", "recognized or acknowledged by IEEE", "IEEE-validated", "IEEE Grand Challenge", "member of IEEE standards", or IEEE-backed accuracy, ISO compliance or clinical-grade performance, and never a standalone IEEE logo in an award, certification, validation or recognition strip. `proof-points.md` carried two of the banned forms until this date and was corrected. `detect-ai-tells.py` fails the text forms (`ieee_claims`); the logo is the judge's call.

## 4. Drop hard headline percentages you can't precisely define

A bare ">95%" invites "of what, measured how, over how many sessions?" Replace with a qualitative claim + one concrete sub-figure + "detailed methodology available under NDA."

## 5. Honest caveats beat clean overclaims

Whenever you describe a control or safeguard, state its limit: controls **reduce** risk, they do not eliminate the need for capture instructions, retake logic, deployment-specific thresholds, etc.

## 6. Medical / regulatory framing: state the boundary directly, never "does not apply"

Use **"FitXpress is not a medical device."** Frame compliance through data-privacy frameworks and contracts (HIPAA support under a BAA, GDPR roles in a DPA, CCPA/CPRA service-provider role) instead of medical-device frameworks. SOC 2 is an attestation 3DLOOK is still working toward, never a current status. Where the regulatory position itself is the point, use the live trust FAQ's wording from `brand-assets/product-info/compliance.md` (independent assessment: not a medical device under UK MDR / EU MDR; not cleared, authorized or approved by the FDA). Do not assert that a regulatory framework categorically "does not apply."

For intended-use boundaries, the standard sentence is: **"FitXpress does not diagnose conditions, make clinical decisions, or determine treatment eligibility."** Where the boundary needs a supportive half, pair it: *"FitXpress supports clinician review; it is not a diagnostic tool."*

> **Amended 2026-08-25** — the original wording of this principle was *"not positioned as a medical device."* `brand-assets/content-strategy/terminology-guardrails.md` §2.10 (Asselya's Doc, 2026-08-13) bans **"positioned as"** for product, intended-use and regulatory statements: it makes the product's identity depend on external perception, and turns a factual boundary into a marketing choice. Say what the product is and is not. Articles published before this date keep the old sentence and are not retro-edited.

> **Re-amended 2026-09-02 — the 2026-08-25 amendment above is reverted for this sentence only.** Review 1 on the Wellness Platforms hub names *"It is not positioned as a medical device."* as the approved medical-device wording, and Vadim took that call on 2026-09-02. The medical-device boundary goes back to the original wording. The rest of terminology guardrail §2.10 stands: "positioned as" is still banned for intended use, scope, replacement or equivalence, and every other product or regulatory statement. Guardrail **#7** below is therefore unchanged. `detect-ai-tells.py` licenses the medical-device sentence and nothing else. Articles published under either earlier wording are not retro-edited.

> **Re-amended 2026-09-11 — the direct form, with no exception left.** Vadim's call on the editor's final of the occupational-health intake article, which writes *"FitXpress is not a medical device."* The 2026-09-02 restoration above is withdrawn: "positioned as" is banned for the medical-device sentence as well, and `detect-ai-tells.py` no longer licenses any "positioned as" sentence. This is the rule's fourth state (prescribed 2026-06-09, banned 2026-08-13, restored for the medical-device sentence 2026-09-02, direct form 2026-09-11), and it matches the terminology Doc the 2026-08-13 ban came from. Published articles keep whichever wording they shipped with. An unpublished draft that still carries the old sentence now fails the detector, so it is corrected on its next editor pass.

> **Confirmed 2026-09-14.** The terminology Doc's §2.10 now spells out the pair itself: Avoid *"FitXpress is not positioned as a medical device."*, Prefer *"FitXpress is not a medical device."* The 2026-09-11 rule and its source agree. Nothing changes.

> **Spelling inside this framing (2026-11-30, `terminology-guardrails.md` §1.11).** The boundary and regulatory sentences take US spelling in every market: *authorized*, *standardized*, *anonymized*. A regulator's own words keep their spelling only as a verbatim quotation inside quotation marks, and its name keeps its own. A paraphrase of UK guidance is our sentence and is written in US spelling.

## 7. Conditional language for boundaries

> "FitXpress is not equivalent to DXA, BIA, or a calibrated scale **when the workflow, protocol, or regulatory standard requires those methods**."

> **Cost is not a boundary (2026-11-30, `terminology-guardrails.md` §1.13).** A sentence that states where FitXpress stands against DXA, BIA or a calibrated scale compares role, workflow and protocol. It does not compare cost: outside a landing and `/pricing/`, setting our cost against a named alternative implies a price.

> **DXA, not DEXA** (Vadim, 2026-09-02). The live framework article still writes DEXA and needs a CMS edit; new copy uses DXA and `article_lint.py` fails the old spelling.

Conditions make the boundary defensible and non-absolute. (Model sentence updated 2026-08-25: it previously read *"should not be positioned as equivalent to…"*, which breaks terminology guardrail §2.10.)

## 8. Diligence register, not insider register

Title question sections as "diligence questions." Remove self-praising or editorializing adjectives ("honest framing", "genuine framing") and punchy aphorisms. Frame scope **constructively**: how should this be used (*a supporting data layer*) rather than a blunt list of what it is not.

## 9. Lead with the right question, with concrete verticals

For accuracy/validation topics, open by reframing "how accurate is it?" to **"accurate enough for which decision?"**, and ground it immediately in real verticals (apparel sizing, uniform allocation, GLP-1 progress, remote screening, underwriting support) plus the four conditions that make accuracy meaningful: **reference method, measurement protocol, population tested, intended workflow**.

## 10. Structure defaults

- Numbered list for the five evaluation dimensions
- Bulleted disclaimer with a purpose-first opening bullet
- Clean Markdown tables (never tab-exported blobs)
- Preserve internal content-hub links on their anchor phrases

## 11. When in doubt, flag — don't decide

Any unresolved trade-off (an asymmetry, a dropped number, a possible contradiction) goes into an **Open items** block for Asselya's review, not a silent edit. Editorial judgment defers to Asselya.

---

## Mechanical writing rules

> Added 2026-07-07 from the Clinical Trials use-case review (Vadim). Lower-level than the 11 principles above, but apply to **all** 3DLOOK content and are enforced in the writing and editing passes. These fix recurring drafting slips, not positioning.

### M1. Expand every abbreviation at first use, except the commonly known ones

Spell out each acronym the first time it appears in the body, then use the short form: *dual-energy X-ray absorptiometry (DXA)*, *glucagon-like peptide-1 (GLP-1)*, *Food and Drug Administration (FDA)*, *International Council for Harmonisation (ICH)*, *Contract Research Organization (CRO)*, *decentralized clinical trial (DCT)*, *Electronic Data Capture (EDC)*, *electronic Clinical Outcome Assessment (eCOA)*, *Quality Assurance (QA)*, *Digital Health Technology (DHT)*, *API / SDK* (spelled out on first use).

**Do not expand the commonly known ones:** AI, WWW, iOS, and **BMI, CEO, UK, US, EU**. Write *BMI*, never *Body Mass Index (BMI)*.

Outside that list, first-use expansion is **universal** — it does not depend on which section the term lands in, and it still applies to regulators or standards cited as authority (FDA, ICH, GCP), which are the ones most often left bare.

A term that appears only inside a cited document's italicized title still needs its own gloss at its first standalone use.

The expanded form takes US spelling (*randomized controlled trial (RCT)*) unless it is a proper name: *International Council for Harmonisation (ICH)* and *Medicines and Healthcare products Regulatory Agency (MHRA)* stay as the bodies write them (`terminology-guardrails.md` §1.11, 2026-11-30).

> **Amended 2026-08-25** — M1 originally required expanding *every* acronym and named BMI as the canonical example of a term that feels obvious but must still be expanded. `brand-assets/content-strategy/terminology-guardrails.md` §1 (Asselya's Doc, 2026-08-13) lists BMI, CEO, UK, US and EU as commonly known, so they are now used bare. Everything else in M1 stands.

### M2. Prefer positive scoping over stacked negation

Compliance-heavy copy tends to negate twice in one breath. State a boundary **once, clearly**, and prefer the positive framing where the meaning survives.

Avoid:
- chained negatives — *"It does not replace DXA… **nor does it** independently validate endpoints."*
- interrupted / parenthetical negation — *"the scope FitXpress **is — and is not —** designed for"*
- double-negative idioms — *"**necessary but not sufficient**"*, *"not uncommon"*, *"they **do not, on their own,** make a study compliant"*

Prefer:
- *"Endpoint validation stays with the sponsor; FitXpress standardizes and documents capture."*
- *"FitXpress supports pre-check workflows; eligibility remains the investigator's determination."*

Keep exactly one clear negative statement of scope where a boundary must be stated (per #6, *"FitXpress is not a medical device."*, the direct form since 2026-09-11); do not chain a second negation onto it in the same sentence. (Repeating the scope disclaimer across sections, when each restatement fits its section, is acceptable — this rule is about negation density within a sentence, not about how often the disclaimer appears.)

### M3. Construction rules live in the terminology guardrails

`brand-assets/content-strategy/terminology-guardrails.md` Part 1 adds six construction rules and three spelling and pricing rules at the same mechanical level as M1/M2, and they apply to all content. The construction rules: write relationships explicitly ("depends on", "varies by"); no presumed audience reaction ("what trips people up"); no behavior attributed to concepts ("do the heavy lifting"); no corrective negation "X, not Y" outside a real boundary; no corrective "rather than"; and, since 2026-09-14, no internal content-cluster labels ("bridge", "hub", "pillar", "cluster", "supporting content") in headings, anchors or copy, where the section's topic, question or decision belongs. Part 2 holds the fourteen word-level rules, including three added on 2026-09-14: IEEE only in its two approved sentences, "buyer" / "customer" only in their procurement and contractual senses, and "80+ body measurements" with BMI and body composition kept out of the "body measurements" category. The fourteenth, added on 2026-09-28 (§2.14): "organization" is an umbrella for an unknown, mixed or non-commercial entity type, or for institution-level governance, policy or legal responsibility; when the actor is known, name it ("company" for a commercial business, "customer" for a contract, otherwise provider, clinic, pharmacy, employer, program, operator, care team, research sponsor, public institution). Run that file as its own pass, not from memory.

### M4. US spelling and prices (2026-11-30)

From the terminology Doc edited 2026-11-24 (`terminology-guardrails.md` §1.11-1.13). All three are mechanical and all three are gated by `detect-ai-tells.py`.

- **US spelling in all English content**, every channel and market (`british_spelling`). Exceptions: text inside quotation marks, and proper names.
- **Prices only on product and use-case landings and on `/pricing/`.** Everywhere else, link to `/pricing/`. State no price and imply none: no "affordable", no "low-cost", no cost comparison with a named alternative (`published_price`).
- **A price on a page is in USD, copied from the live `/pricing/` on the day of writing** (`local_price`). A converted figure is a new figure: principle #2 applies, and it needs Vadim's decision.

---

## How to apply

| Phase | Application |
|-------|-------------|
| Brief intake | Include this file (or a link to it) in the brief. Don't write a sentence without confirming none of the 11 are broken. |
| Phase 1 fact-check | Run the 11 as an explicit checklist. Flag every #1, #2, #3, #4, #6 risk before approving the brief. |
| Phase 3 writing | Enforce naскрізь — especially #1 (substantiation), #2 (one number everywhere), #3 (reserved words, IEEE wording), #4 (no bare percentages without methodology), #6 (medical framing stated directly), and **M1 (expand acronyms except the commonly known ones) / M2 (no stacked negation) / M3 (terminology guardrails as its own pass) / M4 (US spelling, no prices off a landing)**. |
| Phase 4 self-critique | List any place a guardrail was bent. Per #11, surface to Open Items for Asselya, not a silent edit. Run a first-use scan for every acronym (M1), a stacked-negation scan (M2), the terminology-guardrails pass plus the detector (M3), and the spelling and price check (M4). |
| Phase 5 metrics | Add a "Guardrails audit" subsection — pass/fail for each of the 11 principles + M1/M2/M3/M4. |

## Related references

- `brand-assets/content-strategy/terminology-guardrails.md` — **word-level and sentence-construction rules (Asselya's Doc). Wins on wording; it amends #6 and M1 above, and adds the IEEE case under #3.**
- `brand-assets/style-guides/ai-tells-sweep.md` + `scripts/detect-ai-tells.py` — AI-tell catalogue and mechanical detector
- `brand-assets/style-guides/blog-style-guide.md` — lower-level voice/structure spec for blog content
- `CLAUDE.md` §6 — tone of voice & banned phrases
- `CLAUDE.md` §15 — blog authoring standards
- `docs/quality-rubric.md` — QC rubric (if/when populated)
