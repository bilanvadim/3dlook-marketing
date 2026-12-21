---
slug: body-scanning-technology-for-weight-loss-refresh
artifact: final.md
rubric: docs/quality-rubric.md (SEO final)
reviewer: "coordinator session, inline (the seo-qc agent was not spawned in this session; run it on the VPS for an independent score)"
date: 2026-12-17
score: 17/20
verdict: ship with notes
---

# QC: Body Scanning Technology for Weight Loss (refresh)

## A. Adherence: 4/5
- Every plan section is present and does what the outline says: S2 carries the "weight alone" argument the closed P2 row asked for; S4 gives a field list a product team can copy; S6 is the boundary block.
- Minus one: the Ahrefs and AEO steps did not run (no credentials), so the primary keyword is unmeasured and the FAQ is not grounded in tracked assistant prompts.

## B. Factual accuracy: 5/5 (code verdicts)
- article_lint PASS on all 10 gates; every figure line carries a claim marker that resolves to the pack.
- External figures checked at the source on 2026-12-17: "0.35% within a typical week … 1,421 participants" (Turicchi 2020), the quarter-FFM rule as an open question (Heymsfield 2014), NICE NG246 waist recording and BMI caution.
- The weight estimate uses the approved page wording only.

## C. Brand and tone: 3/3
- Detector CLEAN, density 0.0; mean sentence 13.5 words.
- Limits stated beside capabilities: "That margin is too wide to follow weight from one check-in to the next."
- Watch: "A weight-loss app can add three signals beside the scale" is a summary line close to template voice; acceptable as the section's turn.

## D. Format: 3/3
- Frontmatter complete; scope note early; boundary H2 present; two CTAs at 15.0% and in the last H2.

## E. Output quality: 2/4 → 3/4 after the fix pass
- Distinct value: the check-in field list with source labels on weight, and the honest weight-estimate limit, are things a template would not say.
- Two generic lines ("Each method answers a different question about progress.", "The methods can work together.") were rewritten in the fix pass with a concrete pairing (synced scale for weight, phone scan for circumferences).
- Remaining weakness: the table's "What the program should know" column states general method traits without sources (BIA and hydration). Low risk, no figures.

## for_agent_improver
- seo-planner: when `keywords_raw` is unavailable, add GSC query rows for the URL from `gsc-findings.md` to the secondary cluster table; it was the only measured demand here.
- seo-editor: the closing line of a comparison table section tends to repeat "The methods/options can work together" across articles (also in ai-body-scanning-for-fitness). Add it to the editor's cross-article echo list.
