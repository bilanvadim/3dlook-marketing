---
qc_date: 2026-12-15
agent: icp-validator
artifact: workspace/outbound/campaigns/2026-12-14-latam-glp1-programs/icp-validation-summary.md + decisions.md
track: outbound
artifact_type: icp-validation
total_score: 16/20
status: good
coordinator_review: done
---

# QC Report: icp-validator, 2026-12-15

**Artifact:** `workspace/outbound/campaigns/2026-12-14-latam-glp1-programs/icp-validation-summary.md` and `decisions.md` (548 rows: 304 from pass 1, 244 from pass 2)
**Total: 16/20** (good)

Scored against `card-validate.md` and `people-compact.csv`, the agent prompt and `quality-rubric.md`. Pass 2 (decisions L306-549) was read in full against compact L306-549. Pass 1 was spot-checked. Company facts were checked against `companies-verified.csv` and `companies.md`, because the summary cites them. Limits, bans, detector and completeness were taken from code as stated.

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 3 | 5 |
| C | Brand & tone | 3 | 3 |
| D | Format & structure | 3 | 3 |
| E | Output quality | 3 | 4 |

## What was wrong (specific)

### A. Adherence: 4/5
- Every step was done. The cap was applied at 30, not at the stale "first 15" text in card L70 (summary L19). Pools are in this first report. The summary explains that `skipped` put most people in "other", so the pools are built from FAIL reasons (L241). Every account that has a fitting route-in has one below C-level, or the summary says why it does not (Morsch, Sabin).
- The agent read more than its two input files. The prompt (L15) says "два файла, и только они", and card L5-7 says "do not go and read the sources". Summary L255-256 uses `apollo-candidates.csv` (705), the shortlist count (105) and the Apollo company count (39), and the PASS reasons cite program facts from `companies-verified.csv`. Most of what it took is accurate and useful. It is also where error B1 comes from.

### B. Factual accuracy: 3/5
- **L256: "75 of the 105 shortlist companies have no person on the list" misstates the gap.** In `companies-verified.csv`, 39 rows are IN, 1 is HELD (Clivi) and 65 are NOT-IN. The Apollo search covered those 39 IN companies (apollo-log L6). Almost every example L256 gives is OUT: OSDE, Swiss Medical, Galeno, Medife, the Isapres, Conexa, Docway, Alice and the Mexican insurers are NOT-IN. Clivi is held as competitive displacement. The real gap is 9 IN companies, and L256 does not name them: MedFlow Peso, Obesity Solutions, Instituto GL, NIRC, OCMI, Trivita Salud, Clinica Bupa Santiago, Unimed Marilia and DPSP. With a brief of "maximum fitting people", this sends the next pull toward excluded companies and away from the real gap.
- **decisions L468 / summary L75: Lenin Mogollon's clinic is likely mis-identified.** The reason says Auna Clinica Miraflores "houses the endocrinology and metabolism center". The source (companies-verified row 69) places that center in Miraflores, Lima, where Clinica Delgado sits. Lenin's earlier role is at EsSalud **Piura** (compact L468), and Auna's Clinica Miraflores is its Piura clinic. The Piura site GM, Rosa Calle, is FAIL at L471.
- decisions L403: "which runs an obesity teleconsultation program" uses the present tense. The source row says "2020 cohort; current status NOT confirmed".
- Spot-checks that held: the Vivir Liviano, Viva Leve, Morsch GLP-1, Santa Maria, Vozandes, Occidente and Mettabolic facts all match `companies-verified.csv`. The pass 2 angle split (22/19/13/1) and the Auna, Alemana, Rede D'Or and RedSalud counts reconcile. No invented people or clients.

### C. Brand & tone: 3/3
- No banned words. The only em dashes are in the three headings copied from the template (L10, L174, L262). The reasons are plain, specific and short.

### D. Format & structure: 3/3
- The frontmatter is complete (`product: fitxpress`, profile, campaign, created, stage, status). All template sections are present, and the added "Pass" column helps. decisions.md has 6 pipe-separated columns and no `|` inside reasons. FAIL reasons are 2-5 words.

### E. Output quality: 3/4
- Strong identity work: the INVIMA leaver (L462), the Deloitte CFO collision (L339), the clinical-research CRA under a "clinical operations" title (L319), the fake accounts (L428, L527), the duplicate empty GMs (L433-434) and the five templated Einstein accounts. The concerns are actionable: company-name normalization, the `group_map` merge bug, a program-title enrich from 705 candidates, the Avena route check, and the Better Humans lead.
- **The large-group unit rule is applied inconsistently.** Lenin Mogollon, a single-clinic medical director, is PASS (L468), while Juan David Sanchez, Saulo Cavero and Rosa Calle are FAIL for the same seat (L470, L471, L475). The Einstein main-hospital clinical and medical directors are PASS (L320, L325 P2, L329, L332) on the same logic ("hosts the obesity center") that pool F (summary L245) says needs a hypothesis change at Rede D'Or. This departure is not flagged to Vadim.
- **"Medical director, unit not shown" gets all three verdicts.** FAIL: Xenia Tirado (L466), and Erik Cortina (L389, whose reason claims a hospital the data does not show). WEAK: Werebe, Filho, Stuchi, Righi, Oyarzun and Galarce. PASS: Pedro Vieira (L328, no headline, no unit). Under the "maximum fitting people" brief, the two FAILs should at least be WEAK.
- **Food-service nutrition is handled both ways.** Juliana Gomes is PASS P2 (L361), but her headline reads "Gerente de Serviços de Alimentação" and she was earlier "Gerente de Gastronomia". Andrea Martinez (L363) and Mackenna (L455) are WEAK for the same profile. Milagros Castanos is PASS (L479) with a claims and medical-audit headline, while the medical auditor at Rede D'Or (L372) is FAIL.
- One reason is now stale. The Morsch CTO's WEAK reason still says he is "the only person at the account" (L51, summary L231), but the summary's own concern at L259 says otherwise.

## Top 3 issues (priority for improver)

1. Top concerns L256 counts NOT-IN and HELD companies (including Clivi) as uncovered shortlist companies and leaves out the 9 IN companies with nobody on the list. Coverage concerns should count only `status=IN` rows.
2. The large-group unit rule is applied unevenly: Lenin Mogollon PASS against three FAILs for the same seat, and Einstein main-hospital directors PASS on reasoning that pool F calls a rule change. A departure should be WEAK with a named reason, not PASS.
3. The same evidence gets different verdicts. "Medical director, unit not shown" lands in FAIL, WEAK and PASS, and food-service nutrition leads land in PASS P2 and WEAK. A consistency pass on look-alike rows before writing the summary is needed.

## Coordinator review

(filled in by Claude in chat after the auto-run QC)

agreement: agree
top_issue: uneven large-group rule (Auna single-clinic PASS vs three FAIL in the same seat; Einstein hospital directors PASS while Rede D'Or's are FAIL) and look-alike rows with different verdicts; the "75 of 105" coverage claim is wrong, the real gap is 9 IN companies with nobody.
action: Vadim was already given the correct gap (9 companies, named) in chat. The uneven rows (Lenin Mogollon, Einstein directors, "medical director, unit not shown", Juliana Gomes, Morsch CTO reason) go back to the validator in the consistency pass that follows Vadim's decisions on WEAK and pools, before `messages`.
