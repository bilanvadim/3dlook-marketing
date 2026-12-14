---
qc_date: 2026-12-14
agent: hypothesis-generator
artifact: workspace/outbound/campaigns/2026-12-14-latam-glp1-programs/hypothesis.md
track: outbound
artifact_type: hypothesis
total_score: 17/20
status: good
coordinator_review: done
---

# QC Report: hypothesis-generator, 2026-12-14

**Artifact:** `workspace/outbound/campaigns/2026-12-14-latam-glp1-programs/hypothesis.md`
**Total: 17/20** (good)

Scored against `icp-detail.md` (§1, §2, §4, §5 and universal exclusions), `proof-points.md`, the agent prompt and `quality-rubric.md`. Spot checks: `learnings.md` (HYP-2/4/5, MSG-1 figures), `accuracy-formulations.md` §1.2, the live-page capture `published-live-2026-12-10.md`, the 2026-10-05 LatAm hypothesis (Vidalink line), and the `outbound_pack.py` banned-term matcher. Limits, signature, bans, detector and completeness were taken from code as stated.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 4 | 5 |
| C | Brand & tone | 3 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence: 4/5
- Every prompt step is done: learnings read and applied (`learnings: 2026-10-30`, full `## Learnings applied`), registry checked (87 = 38+11+18+20), 18 WebSearch calls with a link on every market figure, one hypothesis, full pilot design (who, against what, what is counted, decisions out of scope; L354), `### Account facts` left as a deliberate placeholder, 5 open questions, each with a recommendation.
- The persona-to-`titles` step is only partly done (L222-313), and the code reads this block as the Sales Navigator filter. Feminine forms were added for three titles only (Diretora/Directora Médica, Coordenadora de Nutrição). Missing: Coordinadora de Nutrición, Jefa de Nutrición, Coordenadora/Coordinadora Médica, Diretora/Directora Clínica, Coordenadora de Obesidade, Coordinadora de Obesidad. That gap sits in the nutrition and clinical-coordination route-in roles that PPL-4 and L198 rank first. ICP §1 "Care Coordination Manager" (icp-detail L24) is missing even though L198 names the care-team lead as a route-in. There are no Brazilian health-plan titles for sub-segment E (Superintendente Médico / de Saúde, Gerente Médico, Coordenador de Linha de Cuidado), even though E has 29 candidates.

### B. Factual accuracy: 4/5
- Copy numbers are all approved: "80+ body measurements", "under 45 seconds from the photos to structured results", the repeatability sentence (verbatim with `accuracy-formulations.md` §1.2), 112,100 scans, the anonymized 34,000 line (cleared by precedent: 2026-09-29 US hypotheses), 100+ clients. Market figures stay as context and are banned from copy. Learnings figures check out (94/254, 9/94, 5/94, 56/127, 28/47, 8/87 replied vs 3/87 positive, 8/192). Sub-segment and country tables add up (140; A44 B15 C24 D11 E29 F17; IN 74 inside 60-90). There are 36 re-open companies.
- L362 states that "By default the 2026-10-05 line holds" but restates that line more narrowly than the original. The 2026-10-05 Rules (that hypothesis L587) ban "Peso Saudável, weight-loss pens, **GLP-1, prescriptions**, their validation, the audit, the balance" in every Vadim message. L362 drops GLP-1, pens and prescriptions. In a GLP-1 campaign, that turns the stated default into a relaxation Vadim never approved, and it pre-empts Open question 3 (L469).
- L356 and L184 merge two wordings into a clients line that neither source carries word for word: "3DLOOK has worked with 100+ clients since 2016, including weight management programs." `proof-points.md` L108 has only "3DLOOK has worked with 100+ clients". The page (capture L27) reads "100+ clients have used 3DLOOK body scanning since 2016, including weight management programs." This is minor and not misleading, but it is marked as a verbatim line.

### C. Brand & tone: 3/3
- No em or en dashes, no messaging.md banned words (the only hits are "Sales Navigator"), US spelling throughout. The copy-eligible verbatim lines (boundary line, repeatability, proof lines) are clean. The banned-terms matcher is word-bounded (`outbound_pack.py` L2125), so short entries such as ANS, EMS and SUS will not false-match "scans" or "plans".

### D. Format & structure: 3/3
- The frontmatter has every key the code reads (`product`, `profile`, `use_case`, `cap_per_group: 50`, `banned_terms`, `learnings`), along with `message_max_chars` and `referral_call`. All template sections are present, the `titles` fence is well-formed, the file path is correct and the Message 1 gate line is kept (L372).

### E. Output quality: 3/4
- Strong judgment overall: a page-derived single idea, sub-segments with explicit IN tests, the large-group and franchise caps, a feature screen that step 2 can act on, compounded and grey-market sellers set OUT, a no-decision-support line, ICP departures (§1/§2/§4/§5) recorded with reasons, and targets taken from katya's own baseline with HYP-5 applied.
- Sub-segment B (L58-61) and the `pharmacy` lane (L326) fit the thesis poorly. A Mexican consultorio follow-up is an in-person visit where weight is taken on the spot. The "remote check-in inside the program's app" value is weak there, and the Smart Scales cross-check against "entered weight" adds little when the weight is measured in-store. Similares and Ahorro consultorio doctors are often independent tenants, so "the group's own doctors" needs the step-2 `b_basis` proof the file already asks for. Only 6 IN are expected, which limits the damage.
- The size floor (L50) condition (b) lets in "two or more clinics or consultorios" with no app or web flow, and `channel=clinic-only` (L154) is not an OUT. The use case (L168) needs the program's own app or web flow to host the SDK, so a clinic-only multi-site program passes the floor but has nowhere to put the scan.
- Message 2 is very tightly packed (L353-354). The value line, a ~250-char four-part pilot, the 112-char boundary line, the page sentence with a 47-char URL and the calendar sentence with a 45-char URL leave about 200 characters inside 700. Expect templated-looking Message 2s, mostly in `program`, the lane that carries the HYP-6 test.
- The "Use case (1 sentence)" (L168) runs to about 95 words. The card copies it verbatim, which makes it a weak anchor for writers.

## Top 3 issues (priority for improver)

1. L362: the Vidalink "default" leaves GLP-1, weight-loss pens and prescriptions out of the 2026-10-05 line it claims to keep. In a GLP-1 campaign this quietly loosens an earlier QC hard line before Vadim answers Open question 3.
2. The `titles` block (L222-313) under-reaches LatAm route-in roles: feminine ES/PT forms for nutrition and clinical-coordination titles, Brazilian health-plan titles for E (Superintendente, Gerente Médico, Linha de Cuidado) and ICP §1 Care Coordination Manager. HYP-5 makes route-in volume this campaign's main lever.
3. Thesis-fit leaks into the list: B consultorio follow-up is in-person, so the remote-check-in angle and the Smart Scales cross-check are weak there, and the size floor admits clinic-only programs with no app or web flow (L50, L154) that cannot host the SDK.

## Coordinator review

(filled in by Claude in chat after the auto-QC run)

agreement: agree
top_issue: Vidalink rule was looser than the 2026-10-05 ban; titles block missed feminine ES/PT forms and Brazilian health-plan titles.
action: issues 1 and 2 sent back to a fresh hypothesis-generator pass on 2026-12-14 (Vadim approved the hypothesis the same day and wants the maximum number of people). Issue 3 (sub-segment B consultorios, clinic-only programs under the size floor) is left for Vadim to decide.
