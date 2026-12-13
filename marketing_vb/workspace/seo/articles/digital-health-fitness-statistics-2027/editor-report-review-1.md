# Editor report, review round 1: digital-health-fitness-statistics-2027 (2026-12-13)

Input: `review-1-decisions.md` (items 1-5). File edited: `final.md` only. Nothing else was touched: no git, `publish-package.md` and `meta.md` untouched.

## Per item

**1. Scope note: done.** Added as its own paragraph inside the first section, directly after the «Each number below stands on its own…» paragraph and before the «**Download the full edition.**» line (body line 16, inside the first 40 lines the checklist reads).

- old: (none)
- new: `**Scope note.** Every figure on the page comes from a named outside source and is shown with its year. None of them is FitXpress data or a result achieved with FitXpress. The page gives no medical advice.`

No second «FitXpress is not a medical device.» was added: the body has it once, in «How FitXpress fits these trends». The note does not use «accuracy» or «diagnostic». It has no claim marker, because it states no product claim.

**2. One link to glp-1-market: done.** In «GLP-1 and weight management», after the FACT-14 paragraph:

- old: `… to hold members through the change. The shape of the [GLP-1 market](https://3dlook.ai/content-hub/glp-1-market/) runs through all five of these figures.`
- new: `… to hold members through the change.`

The link in «How FitXpress fits these trends» (secondary CTA) stays. The body now has one glp-1-market link. The internal-links gate counts 6 links, 5 distinct (was 7 and 5).

**3. Verification log heading: done.**

- old: `## Source verification log` followed by a blank line, then the comment block
- new: the comment block follows the final CTA paragraph after one blank line

All 15 HTML comment lines are byte-identical to before.

**4. Precision of two meaning lines: done.**

- IFIC (FACT-13), old: `Half the adult population is actively managing weight, with or without medication.`
  new: `About half of surveyed Americans are actively managing weight, with or without medication.`
- KFF (FACT-06), old: `Close to one in eight adults is an active GLP-1 patient today.`
  new: `Close to one in eight U.S. adults is taking a GLP-1 drug today.` (verbatim from the decisions file)

**5. Frontmatter: done.**

- `word_count: 1410` → `word_count: 1376` (the lint's prose_words after the edits)
- `changes_summary`: added one «Review 1 (2026-12-13 …)» line describing items 1-5.

## Gate

`python3 scripts/article_lint.py workspace/seo/articles/digital-health-fitness-statistics-2027/final.md`: all 10 gates ok, detector CLEAN (ai_density 0.4), mean_words 13.6, over_25 = 2 (2.1%), over_35 = 0, prose 1376 words against a band of 1275-1724.

**VERDICT: PASS**

Canon checks:
- 0 em or en dashes.
- «FitXpress is not a medical device.» appears once in the body.
- «accuracy» does not appear in the file.
- No client or competitor names.
- No British spellings found.
- The checklist logic for scope_note_early (copied from `article_package.py`) now returns True.

## Flags

1. **Old word_count did not match any count.** The previous 1410 matched neither the lint prose count (1353 before the edits) nor a plain body word count without comments (1368). I set the new value to the lint's prose_words so it can be reproduced.
2. **«diagnostic» is still in the frontmatter.** It appears inside the existing «Gate-forced wording on FACT-12» line of `changes_summary`, which already says the detector fails on it. Lint passes, so the detector does not scan frontmatter. I left the line alone because the round said to change nothing else. If the publisher copies frontmatter anywhere that gets scanned, cut that word there.
3. **Small overlap with the intro.** The scope note's first sentence partly restates the intro («They are gathered here with their sources and years» and «Each entry pairs a number with its named source and year»). Item 1 requires that content, and the round forbids style rewrites, so both stay. The lint's repeated_phrases list is unchanged («source and year x3»). The note itself uses «named outside source … with its year» and does not add a fourth occurrence.
4. **The literal sentence appears twice in the file.** One copy is in the body and one is in the older Pass 4 line of `changes_summary` in the frontmatter. My new summary line does not repeat the sentence. `article_package.py` counts the body only, so the count it checks is 1.
5. **FACT-12 still needs a human check.** It still carries its earlier flag for a check against the FAIR Health infographic. This round did not touch it.
