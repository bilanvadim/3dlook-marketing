# Review 1 decisions — digital-health-fitness-statistics-2027 (2026-12-13)

Source: publish-package checklist run by `scripts/article_package.py assemble` (3 failed items, STOP) plus the
QC report `workspace/_quality/seo-digital-health-fitness-statistics-2027.md` (17/20). Vadim: «впровадь все як краще».
Apply every item. Change nothing else: all 14 figures, sources, years, links to sources and claim markers stay as they are.

1. **Scope note (checklist: scope_note_early, boundary_section).** Add one paragraph in the canonical shape
   `**Scope note.** ...` inside the first section, directly after the «Each number below stands on its own…» paragraph
   and before the «**Download the full edition.**» line. It must say, in plain words: every figure on the page comes
   from a named outside source with its year; none of them is FitXpress data or a result of FitXpress; the page gives
   no medical advice. Do not add a second «FitXpress is not a medical device.» (it must stay exactly once on the page,
   in the product section). Do not use the words «accuracy» or «diagnostic».
2. **One link to glp-1-market (QC, section A; brief: one soft secondary link).** Keep the link in the section
   «How FitXpress fits these trends» (it is the secondary CTA). In the section «GLP-1 and weight management» delete the
   sentence «The shape of the [GLP-1 market](…) runs through all five of these figures.» and do not replace it.
3. **Verification log heading.** The visible heading `## Source verification log` would publish as an empty section.
   Remove the heading line; keep every HTML comment under it unchanged.
4. **Precision of two meaning lines.**
   - «Half the adult population is actively managing weight, with or without medication.» → the IFIC figure is 51% of
     surveyed Americans trying to lose weight; say «About half of surveyed Americans» and keep the rest of the meaning.
   - «Close to one in eight adults is an active GLP-1 patient today.» → «Close to one in eight U.S. adults is taking a
     GLP-1 drug today.» (the poll measures use, and «patient» is a role we do not assign).
5. **Frontmatter.** Update `word_count`, add a line to `changes_summary` for this round.

Decided by coordinator, not for the editor: the three sideways links (AI in telehealth, AI in fitness, wellness
platforms) stay (the pack allows them); category stays «GLP-1 & Weight Loss Programs»; the pack now lists link
targets as full URLs (sideways + down = ebook landing), so the direction gate checks what this off-matrix page
really needs. There is no FitXpress product page to link «up» to (`/fitxpress/` redirects to the homepage).

After the edits run `python3 scripts/article_lint.py workspace/seo/articles/digital-health-fitness-statistics-2027/final.md`
and fix until VERDICT: PASS. Note: the detector hard-fails on the literal word «diagnostic» anywhere in the file,
comments included.
