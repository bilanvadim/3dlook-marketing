---
meta_title: "Body Composition Testing: DEXA, BIA, 3D Scans, Calipers"
meta_description: "Compare body composition test methods: DXA (DEXA), BIA, air displacement, skinfold calipers, tape and 3D scanning. What each estimates and when it fits."
url_slug: how-to-measure-body-composition
category: Body Composition
---

## Judgment checklist

- [x] intro_hook: opens on the reader's real situation (three methods, three numbers) and reframes it as "which method fits the job".
- [x] cta_type: two CTAs (blog-style-guide §5 with the Hub 9 rule): FitXpress API block after the short answer at about 12% of the body (landing anchor, image, Book a demo to the bare landing); closing CTA in "Next steps" with `#form`. TOFU vs Hub 9 conflict logged (plan-audit D4).
- [x] landing_link: down link `/fitxpress/for-connected-and-digital-fitness/`, anchor "body composition tracking for fitness apps", inside the first 30%. The landing's primary keyword appears only as the closing anchor, never in title fields.
- [x] anchors_sources (Version 3): every named outside source is linked on its name in the sentence (Kasper/Nutrients, Kuriyan, ISSN, NICE NG246 twice, Hodgdon and Beckett, National Academies, Frontiers in Medicine, Wilding/STEP 1); terminology-guardrails §2-3. No vendor blogs, no competitor names (Bod Pod named once as a device).
- [x] cannibalization: methods hub only; DXA comparison, BIA, smart scale, body fat %, lean mass, tape technique and scanning-technology pages each get one link and no repeat; accuracy goes to the framework.
- [x] distinct_intent: "body composition test" methods comparison (TOFU).
- [x] vertical_boundary: estimates only, no diagnosis, no person-level risk call; "FitXpress is not a medical device." once (scope note); GLP-1 and bariatric sections give no dosing or eligibility advice.
- [x] terminology_actors: DXA in text, DEXA only beside DXA; circumferences = body measurements; BMI and BMR calculated metrics; body composition = estimates.

## Meta variants

### Title
1. Body Composition Testing: DEXA, BIA, 3D Scans, Calipers (55 chars) [chosen; DEXA is the search term]
2. Body Composition Test Methods Compared: DEXA, BIA, 3D, Tape (59 chars)

### Description
1. Compare body composition test methods: DXA (DEXA), BIA, air displacement, skinfold calipers, tape and 3D scanning. What each estimates and when it fits. (152 chars) [chosen]
2. Compare body composition tests: DXA (DEXA), BIA, air displacement, calipers, tape and 3D scanning. What each one estimates, what skews it and when it fits. (155 chars)

## Open items

1. Republish at https://3dlook.ai/content-hub/how-to-measure-body-composition/ (slug unchanged). Keep the published date, set Updated at republish. Author: Asselya Sekerova (project default since 12-18).
2. H1 keeps "DXA (DEXA)" (gate 5) and fails M1 on the title only (documented case, `gate_m1_note`).
3. Links were not checked live from the cloud session: run `article_package.py checklist` on the VPS. NICE wording verified 2026-12-21 against the live NG246 page (last updated 08 January 2026, screenshot from Asselya): BCT-005 = rec 1.9.9 (do not use bioimpedance as a substitute for BMI as a measure of general adiposity in adults), BCT-008 = recs 1.9.5 (adults with BMI below 35 kg/m2 measure their own waist-to-height ratio), 1.9.8 (waist-to-height ratio with BMI as a practical estimate of central adiposity) and 1.9.15 (keep the waist to less than half of height).
4. AEO: live pull unavailable (`marketing.aeo.read` not granted). Fallback prompt 565780364091 (alternatives to DEXA for remote tracking, 7%) is answered in FAQ 5.
5. Hub 9 caption says "measurement"; terminology prefers "estimates" for body composition (same open item as the body-fat refresh).
6. When the Body Fat %, WHtR and LBM calculators ship: one link each (tape section, short answer).
7. After publish: the P2 row "Methods / older body-comp pages" adds an up link from bia-scan, ai-body-scanners-vs-dexa-scans, fit3d-vs-3dlook, inbody-vs-3dlook and skinny-fat-body-type to this page.
8. FAQPage schema: five questions from final.md (Version 2), Custom HTML block.
9. Retire the live page's third-party market statistics and API sales section (deletions ledger, plan-audit).

## Image and alt-text suggestions

1. Cover under the H1 and og:image (1200×630). Round 3 render (2026-12-21): light blue background, a real hand holding a phone (Pexels 8217463) whose screen shows front and side illustrative 3D figures from the body fat percentage article; title "Body Composition Testing:" with subtitle "DXA (DEXA), BIA, 3D Scanning, Tape and Calipers Compared"; disclaimer "Illustrative AI-generated 3D figures, not scans." Alt: "A hand holding a phone that shows front and side views of an illustrative 3D body figure, next to the title Body Composition Testing. Illustrative AI-generated 3D figures, not scans."
2. Image 1 under the comparison table. Concept (Version 2): matrix of seven methods against the information each provides (whole-body fat estimate, regional detail, bone, circumferences, body shape record); filled dot = standard output, hollow dot = depends on device or model; footer "Body composition results are estimates." Alt: "Matrix of seven body composition methods and the information each provides, from regional detail to body shape records" (119 chars)
3. Kept: FitXpress block image `2024/08/fitxpress-for-connected-fitness.jpg`. Alt as in final.md.

10. Version 2 (2026-12-21): external review applied; see review-response-v2.md. Cover direction changed on 12-21 (photo style); decide before rendering.
11. Second external review (2026-12-21): 9.2/10, approved with minor corrections, no Version 3. Corrections applied in Version 2: "without specialized scanning equipment", STEP 1 attribution (Wilding and colleagues, Journal of the Endocrine Society, 2021) in the paragraph, FAQ 1 aligned with repeatability, Image 1 dot legend, cover concept. Publish from the Version 2 tab. Word count 2,804 (band 2,082-2,817).
12. Hub 9 block caption kept verbatim ("If your app or program needs this measurement at scale: FitXpress API"); the reviewer suggested "needs body composition tracking at scale". Asselya, 2026-12-21: keep the plan wording for now.
13. Version 3 (2026-12-21, Vadim's review): one set of numbers everywhere (target 2,450, band 2,082-2,817, Version 3 2,801 words (12-21 handover fixes)). Author: Asselya Sekerova, a recorded decision replacing the live byline Oleksii Kaplanskyi. Kuriyan 2018 is now cited and linked in S3. Publish from the Version 3 tab once Vadim approves.
14. When the P1 article "Tracking Body Changes After Bariatric Surgery Beyond Weight Loss" (Hub 6) ships, link it from the bariatric section.
15. Link policy: resolved. Articles follow terminology-guardrails §2-3 (link the source on its anchor; neutral sources only); Vadim fixed the blog-style-guide line in main (b0f6967c, 2026-12-21).
16. Third external review (9.5/10 on Version 3), applied in place: US Navy women's report 84-29 linked (DTIC ADA146456); the derivation sentence (Vadim's optional 24) was removed; Vadim (12-21): it is the approved claim FIT-OUTPUTS-NOTE, optional, and stays out to keep the article under its word cap; 3D body composition outputs qualified as system-dependent; FAQ 1 repeatability restored; Image 1 footer "Body composition results are estimates."
17. Handover fixes (Vadim, 2026-12-21): the Doc's Version 3 tab had a copyedit that never reached final.md (full list in doc-vs-final-2026-12-21.md). final.md is the base; the tab was rebuilt from it. Author name in the frontmatter, (Cover) and Image 1 lines, illustrations.md intro, and review-response rows 11 and 24 corrected. 2,801 words.
