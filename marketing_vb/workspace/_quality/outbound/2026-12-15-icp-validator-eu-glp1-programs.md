---
qc_date: 2026-12-15
agent: icp-validator
artifact: workspace/outbound/campaigns/2026-12-14-eu-glp1-programs/icp-validation-summary.md + decisions.md
track: outbound
artifact_type: icp-validation
total_score: 16/20
status: good
coordinator_review: done
---

# QC Report — icp-validator — 2026-12-15 — eu-glp1-programs

**Artifact:** `workspace/outbound/campaigns/2026-12-14-eu-glp1-programs/icp-validation-summary.md` + `decisions.md`
**Scored against:** `card-validate.md` + `people-compact.csv` only. Limits, bans, detector and completeness were taken as given (checked by code).
**Total: 16/20** — good

QC checked these and found them correct: PASS 146 (P1 7, P2 63, P3 76), WEAK 34 and FAIL 365 add up to 545, and the per-group table sums match. The Mehiläinen count is 15/4/11 of 30 rows, ranked in the card's order (5 group clinical leads, then 10 product). No other large group is above 15. No company has more than two technical-integration PASS, no technical person is the only contact at an account, and no `empty-profile` row is PASS. The collisions are correctly caught: 8 Sanitas rows, MEDLIFE SAS and the Confido rental startup. The Boots Ireland routing question for `katerina` is raised. Pools A-G name people and state the hypothesis change each would need.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 3 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence — 4/5
- **Decision 3 / PPL-2 not applied consistently.** Stefan Kaup (DocMorris, which is not a large group) is "Head of Category Management & Cooperations", previously "Head of Sales Cooperations". He got FAIL "retail category and sales". Cooperations is a partnerships function, and the card's "Not the buyer" list only excludes sales staff *below head level*. That makes him a referral PASS or WEAK, not a FAIL. Dariusz Rodak (Medicover, Head of Corporate Development, group level) and Bartosz Wiśniewski (LUX MED, "Head of M&A and Development") got FAIL. The card's rule (b) admits group BD, so both are borderline and should be WEAK. All three appear in Pool E, so Vadim can still see them.
- **Urszula Czerniawska-Kapeluch (Holi) PASS referral.** Her title is "Head of Brand & Partnerships", her headline is "Driving Brand Growth and Engagement" and her earlier role was beer-brand manager. The card puts brand under "Not the buyer" (PPL-3 marketing 0/52), so she should be WEAK.
- **UK-located people.** The coordinator said they are out. The validator made all 5 WEAK and raised the conflict with the card's pull rule. Escalating is defensible because the card's text says "stays on olena". Azeem Yussouf is the exception (see E).

### B. Factual accuracy — 3/5
- **Petri Leiponen (Mehiläinen) FAIL "regional medical administration".** The row says "Medical Director, Administration at Mehiläinen, Acting Chief Medical Officer at Mehiläinen", and nothing in it mentions a region. Fredrik Forsstrom, whose CMO unit is also unstated, got WEAK. At Mehiläinen a group clinical lead outranks all 10 product people, so an unsupported FAIL here changes who fills the 15 slots.
- **Elsa Bilbault (Annette) PASS retention "runs patient operations".** The row only says "Head of Ops @Annette | Ex-Uber". Jens Karrenbauer (TeleClinic) has the same title and the same PPL-3 doubt about non-clinical ops, and he got WEAK.
- **Susanna Boman PASS "where employer weight programs sit".** This is an assumption. The row only says "CMO, occupational health care".
- No other unsupported facts. The UK, US, Bolivia, Turkey, Ukraine and Moldova location calls all match the rows.

### C. Brand & tone — 3/3
- No issues.

### D. Format & structure — 3/3
- No issues. Frontmatter is complete (`product: fitxpress`, `profile: olena`, stage, status). The summary follows the template. Adding the "large groups against 15" and "every group" tables made the cap recount easy. `decisions.md` is in the right format.

### E. Output quality — 3/4
- **The large-group rule was applied with an exception the card does not contain: a group's home-market business counts as group level.**
  - PASS: Britta Wallgren ("Country President/VD, Capio Sweden", reason "Capio's core business") and Erik Wiklund ("CIO & CDO @ Aleris Sweden", reason "the group's home and main business").
  - WEAK: Ameli Norling ("Country manager, Sweden", reason "its home and largest market", "the card fails country managers at large groups").
  - The card says roles tied to one country business FAIL "whatever the title says (… Country Manager …)". The same exception decides roughly 10 Capio/Aleris PASS, and Top concerns does not present it to Vadim as an interpretation.
- **Division level is split two ways.** Division CDO and BD roles are PASS: Anna Rosenborg (CDO Capio Specialistkliniker) and Johan Wranne (BD, Capio Specialist Clinics), both "not a branch". Division heads are WEAK: Karin Hult Steinberg, Per-Olov Persson and Conny Mathiesen, with "card is silent on division heads".
- **Site-level weight and nutrition leads are split too.** Catarina Durao (Head of Nutrition, Hospital CUF Tejo) is WEAK, although her own reason says "FAIL under the large-group rule". Lina Vigren and Mahir Ismaiel (Capio Gastro Center Skåne) and Maria Jose Ortega Saez (Dorsia Málaga, obesity procedures) are FAIL and in Pool B.
- **Pharmacists are split.** Fathallah (Wellis) is PASS "prescribing-side review". Ciara Rowan (Support Pharmacist, Healthwave Digital Pharmacy) is FAIL "no program role". That leaves Healthwave with only its MD, so the account has no route-in below C-level (PPL-1).
- **Azeem Yussouf is WEAK although his own reason says "the role covers Embla's UK business".** The card's anti-case "People and product decisions outside the EU, EEA and Switzerland" rules him out under the card and under the coordinator's instruction alike, so he should be FAIL.
- **PASS rows with broken names are not flagged before sequencing:** "Med Scheffel" (slug `dr-med-oliver-scheffel`), "Lahode Brigitta" (surname first) and "Pierre-Olivier Cpo" (slug `pierreoliviercalande`). If the message stage greets people by first name, these become "Hi Med" and "Hi Lahode".

## Top 3 issues (приоритет для improver)

1. **Pick one reading of "country business" and "division" at large groups and state it to Vadim.** Right now Britta Wallgren and Erik Wiklund are PASS as "home market = group" while Ameli Norling is WEAK in the same position. Division CDO and BD roles are PASS while division heads are WEAK. This decides about 10 of the 12 Capio/Aleris PASS.
2. **Two decisions rest on details that are not in the row.** Petri Leiponen's FAIL relies on "regional", which no field says. He should be WEAK like Forsstrom, and if he is group level he outranks a PM in Mehiläinen's 15. Elsa Bilbault's PASS relies on "runs patient operations", which no field says. She should be WEAK like Karrenbauer.
3. **Azeem Yussouf should be FAIL (UK-business role) under both the card and the coordinator.** Separately, Med Scheffel, Lahode Brigitta and Pierre-Olivier Cpo need their first names fixed before message-sequencer runs.

Smaller fixes: Stefan Kaup should become referral PASS or WEAK. Rodak and Wiśniewski should be WEAK. Czerniawska-Kapeluch should be WEAK. Catarina Durao should be FAIL and go into Pool B, or Pool B's members should be WEAK, so the two match. Ciara Rowan should be WEAK so it matches Fathallah.

## Coordinator review

(заполняется Claude в чате после автозапуска QC)

```
agreement: ✅ agree
top_issue: The "home market = group level" exception at Capio/Aleris is the validator's own reading of the large-group rule and decides about 10 PASS; it goes to Vadim as an explicit question at the checkpoint.
```
