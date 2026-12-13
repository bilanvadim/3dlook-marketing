# QC Report — digital-health-fitness-statistics-2027

Type: off-matrix ebook-promotion statistics roundup (direct Vadim brief, 2026-12-13)
Rubric: docs/quality-rubric.md (20 pts)

## A. Adherence — 4/5

- All 14 supplied third-party figures are present, themed into logical sections (demand, apps,
  telehealth, GLP-1, fitness clubs, preventive care), matching the brief's figure count and intent.
- Link-scope overrun against the brief's stated routing: the brief specifies primary CTA = ebook
  landing, "one soft secondary link to glp-1-market." The article links to `glp-1-market` **twice**
  ("The shape of the GLP-1 market runs through all five of these figures" and later "read the GLP-1
  market overview"), and adds three more internal links the brief never mentioned: "The wider case
  for [AI in telehealth]...", "Where [AI fits the fitness industry] is a separate question...", "The
  same structured body data runs across [wellness platforms]." Lint confirms 7 internal links / 5
  distinct — more link surface than the brief called for.
- Hard constraints respected cleanly: no FitXpress accuracy figures (lint `accuracy_figures_present:
  False`), no named customers, no competitors, no our-prices, no reproduction of the ebook's own
  analysis — the piece repeatedly defers to the ebook ("The ebook ties them together," "the evidence
  base") rather than summarizing its conclusions.

## B. Factual accuracy & anti-hallucination — 4/5

- No hard-fail triggers: no invented customers, no invented numbers, no "most accurate scanning"
  framing anywhere.
- Per the SEO override ("sources cited only if actually opened via WebFetch"): 8 of 14 figures were
  opened and verified directly (Sensor Tower, Fortune Business Insights, AHA, Future Market Insights,
  HFA, Grand View x2, William Blair). The remaining 6 fall short of that bar — 4 are search-confirmed
  only because the primary page wouldn't load this run (Ipsos, Adjust, Goldman, IFIC), FACT-06 KFF
  required a mid-process URL correction (old pack URL 404'd), and FACT-12 FAIR Health was restored
  from an image PDF that isn't machine-readable at all, explicitly flagged "for human eyeball before
  publish." That's honest, disclosed discipline, not fabrication — but it means roughly 6/14 figures
  don't clear the override's "actually opened" bar yet, which is the right amount to dock for, not
  zero.
- The transparency mechanism itself is a strength: all of this is logged in HTML-comment
  source-verification notes and carried into the publish package's open items, so nothing is silently
  presented as more-verified than it is.

## C. Brand & tone — 3/3

- Zero hits on the banned-word list (leverage, utilize, harness, robust, seamless, comprehensive,
  delve, navigate, tapestry, realm, unlock, unleash, game-changing, cutting-edge) — lint hard-bans
  clean.
- Medical framing handled correctly: "FitXpress is not a medical device." — the approved short form,
  used once, not stretched into a corrective-negation pattern elsewhere.
- Hedging reads measured rather than hollow, e.g. "These figures track what executives expect by
  2031, which signals direction more than certainty" — states the limit of the AHA survey data without
  undercutting the point it's making.

## D. Format & structure — 3/3

- Lint verdict PASS: prose_words 1353 (in band 1275-1724), ai_density 0.41/1000, sentence length mean
  13.7 / p90 20 / over_25 2.2% / over_35 zero — all comfortably inside gates.
- Keyword "digital health and fitness statistics" appears 5x including the first paragraph; h2_count
  11 gives the AI-answer-citation structure the piece is built for.
- FAQ block (3 Q&As) mirrors the headline figures in a directly quotable, source-attributed format,
  which matches the stated "built for search AND AI-answer citation" goal.

## E. Output quality — 3/4

- Each figure consistently pairs number + named source + year + a one-line implication for a
  fitness/telehealth/weight-management program, which is exactly the atomic, standalone-citable shape
  the brief asked for (e.g., "Close to one in eight adults is an active GLP-1 patient today" after the
  KFF figure).
- FACT-12 (FAIR Health) is handled honestly in the visible text — the numbers and population/timeframe
  read cleanly in-paragraph, with no language overstating certainty; the caveat lives in the internal
  flag rather than cluttering the reader-facing copy, which is the right call for a pre-publish item.
- Minor repetitive connector phrasing pulls polish down a notch: "stands on its own" / "runs through"
  / "matches the figure above" (used twice in the three-item FAQ: "Both match the figures above" and
  "matches the figure above") reads slightly mechanical on a close pass, though it doesn't register as
  an AI-tell in the detector (density 0.41/1000 is very low).

## Total: 17/20 — Good (approve, minor edits)

Verdict: **ship with notes**. No B hard-fail, no banned brand language, mechanics all pass. The two
notes worth acting on before/at next publish: (1) the glp-1-market link is doubled and three
unbriefed internal links were added — trim to the one soft secondary link the brief specified; (2)
FACT-12 still needs the human eyeball check the coordinator flagged before this goes live.

## for_agent_improver

1. **seo-writer / internal-linking step**: for off-matrix briefs that explicitly cap secondary links
   (here: "one soft secondary link to glp-1-market"), the writer added that link twice plus three
   more to unrelated content-hub pages. Tighten the writer prompt to treat an explicit link cap as a
   hard constraint, not a suggestion, and have the mechanical lint check link targets against an
   allowed-list when the brief supplies one.
2. **coordinator / source-verification logging**: when a figure fails to clear WebFetch verification
   (site blocked, PDF not machine-readable) and gets search-confirmed or coordinator-restored instead,
   that gap is currently recorded only in HTML comments inside the article. Surface it explicitly in
   the publish-package digest Vadim sees, not just in open items buried in the article source, so the
   pre-publish human check is less likely to get skipped.
3. **seo-writer style**: light self-check pass for repeated connector phrases ("stands on its own,"
   "runs through," "matches the figure above") before finalizing a stats-roundup format, where the
   per-figure template structure makes repetition more likely than in a narrative article.

coordinator_review:
agreement: ⚠️ partial — agree on score (17/20) and on FACT-12 needing a human eyeball. Partially disagree on the "unbriefed links" note: the three extra sideways links (ai-in-telehealth, ai-in-fitness-industry, wellness-platforms) are explicitly sanctioned by the context pack as supporting/sideways links, and the brief's "2-CTA rule" governs CTAs, not supporting links; so they are in-scope, not an overrun. The doubled glp-1-market link (once supporting in the GLP-1 section, once as the product-fit secondary CTA) is mildly redundant but serves two distinct purposes; kept, noted for Vadim. QC (sonnet) did not see the pack, so read the brief literally — reasonable but not a defect here.
top_issue: FACT-12 (FAIR Health) is UNVERIFIED — source is an image-only PDF; restored as a Vadim-supplied figure with a flag. Needs a human eyeball on the FAIR Health national infographic before publish to confirm 53.7% / 3.9% / 3.4%. Surfaced at the top of the final digest.
