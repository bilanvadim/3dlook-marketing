---
slug: top-mobile-body-scanning-software-wellness-apps
workspace: 2026-11-28-top-mobile-body-scanning-software-wellness-apps
product: fitxpress
stage: seo-editor
round: first edit (no-checkpoint pipeline)
input: draft.md + plan.md + context pack 2026-11-28-top-mobile-body-scanning-software-wellness-apps.yaml
output: final.md
date: 2026-11-28
verdict: PASS (article_lint 10/10, detector CLEAN 0.0/1000)
---

# Editor report: mobile body scanning software for wellness apps

The full change log and self-check are in the `final.md` frontmatter. This file has the decisions the publisher needs: coordinator notes, writer deviations, length, and open items. plan.md, plan-audit.md and draft.md were not touched. Nothing was committed.

## Gates

| Gate | Draft | Final |
|---|---|---|
| `article_lint.py` | PASS 10/10 | PASS 10/10 |
| Prose words (length gate) | 2,306 | 2,222 (target 2,100, band 1,785-2,415, +5.8%) |
| Sentence length | mean 13.5, over_25 0 | mean 13.9, p90 22, over_25 0 of 133, over_35 0 |
| Near-duplicate pairs | none | none (two pairs appeared mid-edit and were reworded) |
| `detect-ai-tells.py --channel article` | CLEAN 0.37, 1 soft (L50 corrective contrast) | CLEAN 0.0, no soft hits, rhythm variation 0.39 |
| Early CTA position | 23.0% | 21.6% |

## Coordinator notes

1. **Roadmap wording (voice prompts).** Now "Voice prompts for a member scanning alone are available in web flows." The "coming to the native iOS and Android SDKs" clause is gone. roadmap.md (2026-11-11) says real-time voice guidance is web ready, with native iOS/Android in testing, and "OK for web flows". The source comment next to the sentence records this. Listed under open items.
2. **Writer deviations.** All five are kept (see table below).
3. **Length.** The final is 2,222 words. Section 1 went from 262 to 224. The scope note is 66 words of canon on its own, and four abbreviations are expanded here at first use, so the plan's 170 could not hold. I did not cut further: below this point the cuts would remove canon or plan-required links.
4. **Kept:** the H1; the bold `**Scope note.**` paragraph (body line 18 after the frontmatter, which is what `article_package.py` counts; file line 96); the early CTA at the end of Short answer to `/fitxpress/for-connected-and-digital-fitness/` (anchor "body measurements for employee wellness programs"); the closing CTA in Next steps to `.../#form`; FAQ before Next steps. No competitor names. Mean sentence length 13.9.
5. **Soft corrective contrast.** "RTPV is a capture-quality control, not a posture or health assessment." became "It is a capture-quality control and does not assess posture or health." The sentence now states what RTPV is, then the boundary, with one negation. The detector no longer flags it.

## Writer deviations, judged against canon

| Deviation | Decision | Why |
|---|---|---|
| FXS-HIPAA with "executed business associate agreement (BAA)" | Keep | M1: BAA's first use is this sentence, and plan Voice guardrails lists BAA for expansion. The claim's words are unchanged; only the abbreviation is spelled out. 21 words. |
| FXW-DPA split into two sentences | Keep, one wording change | Joined, with DPA expanded, it runs 27 words. editorial-rewrites §8 says to keep the claim and fix the shape. I changed the second sentence from "A UK Addendum is included where UK GDPR applies." to "The DPA includes a UK Addendum where UK GDPR applies." so the reader knows what the Addendum is attached to. The claim is unchanged. |
| Privacy H3: more canon sentences than the plan's three | Keep | It holds three claims (FXW-PHOTOS, FXS-IDS, FXW-DPA) in five sentences. FXW-PHOTOS is two sentences. Cutting it to the first half would bring back the banned_claims trap "Production photos are deleted after processing" without the blur condition. To compensate, the "why" paragraph was cut from three sentences to two. |
| Second up link to the wellness hub, anchor "goal-aligned progress views" | Keep | The hub has an H3 with that exact title (`2026-08-31-ai-body-data-wellness-platforms-hub/published-live-2026-09-21.md` L47), so the anchor matches what it links to. The plan's cannibalization line says progress-view design belongs to the hub ("link up"). This link is where the page hands that topic over. It uses the same URL as the intro link, with no fragment. |
| "3DLOOK does not determine whether two scans belong to the same person." (not in approved_claims) | Keep, verbatim | It comes from `compliance.md` §3, Body Progress note, which is canon for compliance wording. It has no figure, so the "every number in approved_claims" rule does not apply. The telehealth documentation final already carries it. It now opens with the actor who owns the step ("Matching scans to members stays with the app:", editorial-rewrites §5), so it is not a bare denial. It is recorded in the frontmatter as `non_pack_canon`. |

## Other editor decisions worth a look

- **Link dedup (Pass 1).** The third link to the trust FAQ is gone (Data export, "answers deletion questions"), because the privacy H3 already sends deletion questions there. The accuracy framework link stays three times: once on each figure paragraph (accuracy canon) and once in short-answer bullet 5, for the "Include sources" prompt (565540613659, the lowest-visibility prompt).
- **Positions added, no new figures:** repeatability usually comes first for a wellness app; fewer outputs mean fewer fields to store and label; the first evaluation step usually tells a product team the most.
- **Cut after drafting.** A Section 6 caveat ("fit is weaker where a protocol names DXA or members visit a site") repeated the Section 5 in-person bullets, so it was removed. Section 6 is 81 words against the plan's 110.
- **Bare REST:** "REST API" is the FXW-SDK canon wording, and gate M1 passes. FAQ is also bare.
- **FXS-POPULATION** keeps two negations in one sentence. It is approved wording (Vadim 2026-09-11) and was not restructured for M2.

## Open items for the publisher

1. **Voice prompts, native SDKs.** The text claims voice prompts for web flows only. Product should confirm before publishing. When native iOS/Android voice guidance goes Live in roadmap.md, the sentence can drop "in web flows" or name the native SDKs. Until then there is no "coming" wording (coordinator note 1; plan open item 4).
2. **Landing debt (plan open item 3, landing-map rule 6), verbatim:**
   - `Relink when /fitxpress/for-wellness-programs/ goes live: body measurements for employee wellness programs → /fitxpress/for-connected-and-digital-fitness/`
   - `Relink when /fitxpress/for-wellness-programs/ goes live: closing CTA "book a FitXpress demo" → /fitxpress/for-connected-and-digital-fitness/#form (then {landing}#demo, rule 4)`
3. **Non-pack compliance sentence.** "3DLOOK does not determine whether two scans belong to the same person." comes from compliance.md §3 and is not in the context pack. Add it to the pack's approved claims, or accept it as compliance canon.
4. **Published slug (plan open item 5).** The recommendation is `mobile-body-scanning-software-wellness-apps`: it matches the H1 and drops "top". Publisher or Vadim decides.
5. **Primary keyword is unmeasured (plan open item 1).** Measure the page by AEO visibility on the six prompts 30 days after publishing.
6. **Named-vendor version (plan open item 2).** This needs Vadim's call. The text names no competitors.
7. **`ai-body-scanning-for-fitness` refresh is pending (plan open item 7).** If its slug changes, update the sideways link in Section 1 (anchor "Fitness tracking with AI body scanning").
8. **Schema.** FAQPage uses the three FAQ H3 questions verbatim. They are unchanged from the plan.

## Section lengths (prose words, length gate)

| Section | Plan | Final |
|---|---|---|
| 1 Opening + scope note | 170 | 224 |
| 2 Short answer + early CTA | 220 | 241 |
| 3 Eight criteria | 860 | 912 |
| 4 Five solution types (incl. table) | 250 | 296 |
| 5 Decision framework | 160 | 148 |
| 6 Where FitXpress fits | 110 | 81 |
| 7 Vendor evaluation | 120 | 108 |
| 8 FAQ | 170 | 161 |
| 9 Next steps | 40 | 37 |
| H1 + byline | (not in plan) | 14 |
| **Total** | **2,100** | **2,222** |
