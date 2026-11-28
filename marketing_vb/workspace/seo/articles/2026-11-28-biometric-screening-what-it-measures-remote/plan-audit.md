---
plan: plan.md
slug: biometric-screening-what-it-measures-remote
created: 2026-11-28
readers: seo-publisher, Vadim (not needed by the writer)
---

# Plan audit: biometric-screening-what-it-measures-remote

## 1. Phase 0 gate record
- **Row** (content-plan.md, Hub 5, synced 2026-11-19 from tab «Content Plan v 3.0»): «Biometric Screening: What It Measures, and Which Measurements Can Be Captured Remotely» · TOFU / MOFU · Create net-new · P1 · Pages "—". Recommendations (in Russian in the repo): the article owns the informational query, the planned landing owns the commercial ones (remote / at-home biometric screening, biometric screening companies, onsite biometric screening as an alternative); landing link in the first 30%; links to the hub, the rewards sub-hub and the trust FAQ; US topic.
- **Condition check:** no `Condition:`, no `Create if …`, no choice clause. Proceed.
- **Inventory:** `already_live: false`. No Hub 5 article published in the last 30 days. The P0 wellness-apps listicle has a plan and final dated 2026-11-28 in `workspace/seo/articles/2026-11-28-top-mobile-body-scanning-software-wellness-apps/`, not live.
- **Five cannibalization questions:**
  1. Does an existing page answer this? No. The rewards sub-hub uses biometric screening only as a statistic and as "biometric verification system"; it never explains the components. The wellness hub mentions screening twice in passing.
  2. Does the title overlap a hub? No.
  3. Broad enough for its own page? Yes: an 8,800-search head term with its own informational intent. A section inside the rewards sub-hub could not rank for it.
  4. Refresh / section-first / do-not-duplicate? No. "Create net-new".
  5. Intent owned: what a biometric screening is, what it includes, and which parts a phone at home can capture.
- **Sibling consistency:** the P0 listicle plan states "No rewards vendors and no explanation of biometric screening (… Biometric Screening own[s] those)", and its final.md has zero mentions of "biometric". No overlap.
- **Downstream:** the P2 row «Remote Body Measurement for Employee Wellness…» (refresh of Wellness Rewards Verification) says "Link to the Biometric Screening article once live". That link is the refresh's job.

## 2. Keyword decision
- **Primary `biometric screening` (8,800 / KD 2 / TP 1,800) over `what is a biometric screening` (2,500 / KD 2).** Both share the parent topic `biometric screening`, so a page that ranks for the head term collects the question variants (what is biometric screening 1,800, meaning 500, whats 300 …). Choosing the question form as primary would cap the target at about a quarter of the demand with no gain in difficulty (both KD 2). The cost of the head term: its searchers are mixed. They include employees looking for an appointment (near me 500, appointment 150, where can i get 100), and the term also means border and identity screening (CBP, TSA). The H1 resolves this by opening with the question form, which carries both strings in its first five words and signals the health meaning.
- **Figures:** API pull 2026-11-28 gives 8,800 / KD 2; the content-plan sheet shows 8,600 / KD 3 from an earlier pull. Plan uses the API figures.
- **Landing-owned seeds:** `remote biometric screening` no data (null, not zero); `biometric screening at home` measured 0; `at home biometric screening` 80 / KD null. Kept out of title, H1, meta title and H2s (landing-map rule 3). The article may use the phrases in prose only if natural; the plan does not require them.
- **Market:** US-led (UK about 150). The article does not declare location.

## 3. AEO
- **592927991844** «How can employers run biometric screening remotely? Include tools.» (0%, 0 runs checked, no ai_cites): the only on-topic prompt. Answered in Section 2 bullet 4 and the top of Section 6 as a hybrid, tool types only, FitXpress (3DLOOK) named in the answering bullet. Vendor choice stays with the P0 listicle.
- **565767449918** accuracy vs repeatability (0%): Section 9 FAQ 3, canon short forms.
- **565780359240** personal-data exposure (26%): partial, the Section 7 privacy note; not a target.
- Not relevant: 554650727320 (BMI verification page owns it), 565780364091 (DXA (also written DEXA) alternatives), 565495617300 (GLP-1), 565494877237 (bariatric), 565540613660 (fitness SDKs).
- **Open recommendation 184742668** «YourFit for Remote Biometric Screening» (LOW, NEW, match 8.45): partly taken. The article answers the remote question and names FitXpress for the body-measurement part. The product-positioning page the recommendation asks for is the planned landing `/fitxpress/for-wellness-programs/`, not this article. "YourFit" is not a 3DLOOK product name and is not used. Other recommendations (185656262, 185154393, 185656261, 185383869) do not match the topic.
- **Signal to Vadim:** no tracked prompt covers the informational core of this page. Suggested additions to HubSpot AEO: «What does a biometric screening measure?» and «Which parts of a biometric screening can be done from home?».

## 4. Sources ledger (all fetched 2026-11-28)

### Fetched and used
| Source | URL | Quoted / used |
|---|---|---|
| KFF 2025 EHBS | https://www.kff.org/health-costs/report/2025-employer-health-benefits-survey/ | Definition: "Biometric screening is a health examination that looks at a person's key health metrics, such as cholesterol level, body mass index (BMI), blood pressure, and blood glucose levels, to assess a person's general health and to identify their risk factors for different health conditions." (The page has a "such such" typo; do not copy it.) "As defined by this survey, assessing smoking status is not considered biometric screening." "Among firms that offer health benefits, 22% of firms with 10 to 199 workers and 43% of larger firms provide workers the opportunity to complete a biometric screening." "Some firms developed options for workers to complete biometric screening remotely. Among firms providing workers the opportunity to complete a biometric screening, 61% allow employees to complete the screening remotely, similar to the percentage last year (62%)" (Figure 12.4). 2023 methodology note: the question "was edited to include take-home kits, which collect biometric data, not just in-person exams." The survey elsewhere defines biometric screenings as "in-person health examinations conducted by a medical professional"; the take-home-kit and remote lines show the definition has widened. |
| OPM fact sheet (2014) | https://www.opm.gov/policy-data-oversight/worklife/health-wellness/fact-sheets/workplace-health-screenings-fact-sheet/ | "The purpose of biometric testing in worksite health promotion programs is to screen for potential medical concerns rather than diagnosis or treatment of a medical condition. Biometric testing includes measurements for blood pressure, cholesterol, diabetes, and obesity (BMI). These screenings are sometimes done in on-site health centers, in partnership with health plans, or in primary care clinics." |
| CDC Adult BMI Categories (2024-03-19) | https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html | "BMI is a screening measure. BMI should be considered with other factors when assessing an individual's health." |
| NHLBI Aim for a Healthy Weight (updated 2025-12-11) | https://www.nhlbi.nih.gov/health/heart-healthy-living/healthy-weight | "stand and place a tape measure around your middle, just above your hipbones." "Measure your waist just after you breathe out." Carrying most fat around the waist rather than the hips raises the risk of heart disease and type 2 diabetes. (The old URL `lose_wt/risk.htm` redirects here.) |
| AHA Home Blood Pressure Monitoring (reviewed 2025-08-14) | https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home | "The American Heart Association recommends an automatic, cuff-style, upper arm (biceps) monitor." "Choose a monitor that has been validated." "Wrist and finger monitors are not recommended. They give less reliable readings." The page does not mention smartphone apps, so the article says nothing about them. |
| CDC Testing for Cholesterol (2024-05-15) | https://www.cdc.gov/cholesterol/testing/index.html | Lipid profile: LDL, HDL, triglycerides, total. "The cholesterol test, or screening, requires a simple blood draw." Fasting may be needed. |
| MedlinePlus Cholesterol Levels (2024-10-15) | https://medlineplus.gov/lab-tests/cholesterol-levels/ | "You may be able to use an at-home kit to check your cholesterol levels." The kit uses a finger prick. |
| MedlinePlus Blood Glucose Test (2024-12-30) | https://medlineplus.gov/lab-tests/blood-glucose-test/ | Lab sample from a vein; home meters use a lancet finger prick; fasting depends on the test. |
| CDC A1C Test (2024-05-15) | https://www.cdc.gov/diabetes/diabetes-testing/prediabetes-a1c-test.html | "The A1C test measures your average blood sugar levels over the past 3 months." "You don't need to fast before an A1C test." |
| MedlinePlus Physical examination (reviewed 2025-01-01) | https://medlineplus.gov/ency/article/002274.htm | "During a physical examination, a health care provider checks your body to determine if you do or do not have a physical problem." |

### Fetched, deliberately not used
- **CDC BMI categories** (under 18.5; 18.5 to under 25; 25 to under 30; 30 or greater, with class 1-3). Not used: the page is not a reference chart, and placing cut-offs beside a FitXpress BMI sentence reads as risk assignment.
- **NHLBI waist thresholds** (more than 35 inches for women, more than 40 for men). Not used, same reason.
- **Fasting hours:** CDC says 8 to 12 hours, MedlinePlus 9 to 12. The sources disagree, so the article says only "may require fasting".
- **KFF 62% of larger firms with a screening program use incentives or penalties.** Incentives belong to the rewards sub-hub, which already cites this figure.
- **MedlinePlus "higher than 200 mg/dl" home-kit line:** a lab range, out of scope.
- **KFF issue brief, 2020** (https://www.kff.org/private-insurance/issue-brief/trends-in-workplace-wellness-programs-and-evolving-federal-standards): EEOC repealed the incentive provisions of its ADA and GINA wellness rules in December 2018, other provisions remain. Six years old and about rule detail the article must not explain.

### Not fetched, not cited
- **CDC Workplace Health Glossary** (`cdc.gov/workplacehealthpromotion/tools-resources/glossary/glossary.html`): two 60-second timeouts. A search snippet gives the CDC definition (height, weight, BMI, blood pressure, cholesterol, glucose, aerobic fitness, "taken at the worksite"), but an unfetched snippet is not a source. The CDC Worksite Health ScoreCard glossary was fetched and has no biometric screening entry.
- **CDC cotinine fact sheet:** HTTP 503. Hence no "cotinine" and no specimen types in the tobacco row.
- **FDA home-use tests (cholesterol):** HTTP 403. MedlinePlus covers the home-kit fact.
- **CDC Diabetes Testing index:** timeout. The A1C page and MedlinePlus cover it.
- **EEOC:** no current eeoc.gov page on wellness-program rules was found. The search turned up only the 2016 rulemaking material, later partly vacated and repealed.

## 5. Decisions and deviations
1. **Smart Scales omitted** although the row's verbatim boundary mentions "weight cross-checked by Smart Scales, beta". Coordinator decision 2026-11-28 (canon inconsistency on the beta label between tech-spec.md and landing-map.md). Weight is described as entered by the person.
2. **"Optional weight" not used.** FXS-LIFECYCLE lists weight as an optional input. Saying so would raise the question of how BMI is calculated without it, which leads to the excluded weight estimate. The article says height and weight are entered.
3. **No standalone "What FitXpress does not do" H2.** The live hub owns that section (editorial-rewrites.md section 7 precedent; the sibling P0 plan does the same). The boundary is in the scope note, the plain statement in Section 5, and the boundary paragraph in Section 7, as coordinator decision 2 asks.
4. **No thresholds or ranges at all** (coordinator decision 1: "keep thresholds minimal"). The fetched values are listed in section 4 above, so an editor who wants one sentence has it sourced.
5. **No EEOC link.** Coordinator allows a generic EEOC pointer only if sourced; no current eeoc.gov page could be confirmed, and a 2016 rule page would mislead. The article names ADA, GINA, EEOC and HIPAA only inside the pack's own no-compliance-claim sentence.
6. **Down-link anchor «body measurements for employee wellness programs», not «remote biometric screening».** The stand-in target is the connected-fitness page. The remote anchor would send the wellness landing's primary keyword to the wrong page and promise a full remote screening that page does not offer. When `/fitxpress/for-wellness-programs/` ships, the publisher may switch to «remote biometric screening».
7. **Accuracy FAQ kept.** It answers a 0% AEO prompt and the obvious employer question when the waist step moves from a staff tape to a phone. It uses the accuracy-formulations.md section 5 short forms only. No waist figure (BIO-WAIST note).
8. **FXS-POPULATION third sentence used:** Section 6 is a workflow section, which section 5 of accuracy-formulations.md allows.
9. **FAQ count three.** A fasting FAQ was considered and rejected: no measured query, it is lab preparation, and the hour figures conflict between sources.
10. **Scope note in bold**, as `**Scope note.**` (coordinator + editorial-rewrites.md section 7). The pack's tone_delta says italic; the coordinator instruction is newer and specific, and `article_package.py` accepts both.
11. **FXS-GDPR kept** although the topic is US-led: BIO-TRUST-FAQ names both wordings and the article does not declare location.
12. **KFF definition over CDC:** CDC was unreachable (section 4). KFF is primary survey data and the 2025 edition is current.
13. **Target 2,000 prose words.** The length gate skips table lines, so the nine-row table adds about 170 words on top. The editorial-final benchmark for workflow pieces is about 1,900; this page adds a component table and four short body-measurement H3s.

## 6. Open items
1. **Waist definition (product).** tech-spec.md lists several waist-level circumferences (waist, mid-waist, lower waist, abdomen). Which one matches the NHLBI landmark (just above the hip bones, read after breathing out)? Until product confirms, the article tells programs to confirm the definition and makes no equivalence claim.
2. **Landing debt (landing-map rule 6), for the publisher:**
   - `Relink when /fitxpress/for-wellness-programs/ goes live: body measurements for employee wellness programs → /fitxpress/for-connected-and-digital-fitness/`
   - `Relink when /fitxpress/for-wellness-programs/ goes live: closing CTA "talk to 3DLOOK about the body-measurement step" → /fitxpress/for-connected-and-digital-fitness/#form (then {landing}#demo, rule 4)`
3. **`#form` anchor:** curl-verified on 2026-11-28 for the sibling plan. Re-check at write time (pack open question).
4. **KFF 61% remote figure:** KFF does not define "remotely", and the base of Figure 12.4 (all firms or by size) should be confirmed at write time. The article quotes it as KFF frames it and never implies phone scans.
5. **CDC definition:** if the editor wants the CDC wording over KFF, fetch the Workplace Health Glossary first. Unfetched, it is not citable.
6. **OPM fact sheet is from 2014.** Optional in Section 1 and FAQ 2; the editor may drop it. KFF carries both points alone, except "neither lists drug tests", which then becomes "the KFF definition does not list drug tests".
7. **Tobacco row is generic.** If the editor wants "cotinine" or specimen types, fetch the CDC biomonitoring page first (503 today).
8. **Weight input consistency (product, not this article):** FXS-LIFECYCLE says weight is optional, BIO-BMI says BMI is calculated from height and weight.
9. **P0 wellness-apps listicle:** add a sideways link here once it is live. Until then, no link (pack open question).
10. **Published slug:** recommend `what-is-a-biometric-screening` (matches the H1 question form). Publisher or Vadim decides; the working dir stays.
11. **Hub up link:** the pack notes the hub was "not yet indexed on 09-21, check". Publisher confirms that the URL resolves 200 with a self-canonical.
12. **HubSpot AEO:** add the two informational prompts from section 3 so the page's core question is measured after publishing.
