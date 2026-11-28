---
qc_date: 2026-11-28
agent: icp-validator
artifact: workspace/outbound/campaigns/2026-11-19-eu-connected-fitness/decisions.md + people-validated.csv + icp-validation-summary.md
track: outbound
artifact_type: icp-validation
total_score: 16/20
status: good
coordinator_review: done
---

# QC Report — icp-validator — 2026-11-28 — eu-connected-fitness

Saved by the coordinator from the opus quality-controller's final report (the harness blocks subagents from writing report files).

**Total: 16/20** — good

Verified by QC: summary numbers match `people-validated.csv` exactly (PASS 55, WEAK 13, FAIL 64; P1 7, P2 15, P3 33; per-company sums; 16 registry FAILs); cap and technical-integration limits hold; aliases, Benefit-as-club-operator, Fitify on olena, Lifesum IN applied; Thanh Hendricks collision caught; WEAK calls on Fabio Gomes, Javier Prytz Smith, Unai Rubio Sola and the Ieva Aleksandravica FAIL are evidence-led; Ricardo Manrique PASS confirmed (Apollo "Senior Product Manager at YAZIO").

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
- Decision 3 (FAIL only on wrong company, leavers, collisions, duplicates, location, function rules) not fully applied: seven FAILs have no card rule behind them: Jaime Olazabal (VivaGym CSO), Jaime Huete Ormaechea (VivaGym CTIO), Jolanta Rycerz (Benefit M&A/Strategy/New BD), Katarzyna Mazowiecka (Benefit), Maciej Chojnacki (Benefit CDO), Camilla Westad Kolsrud (SATS Data & Insight), Aurelio Arpaia (VivaGym Chief of Staff). Strategy, M&A, transformation and data are not on "Not the buyer"; Olazabal and Huete are C-level at a ~2,000-staff group → the C-level rule gives referral, as for COO Iberia Tortosa (PASS referral).
- PPL-5 stale-contact check skipped for Martin Mazanec (see B).
- "Every IN account gets at least one person below C-level" applied three ways: Cathrine Alterlund (Actic) PASS referral; Alexander Schopenhauer (LifeFit) WEAK; Jérôme Olivard (L'Orange Bleue) WEAK, in the same situation.

### B. Factual accuracy — 3/5
- Jose Nercellas (L'Orange Bleue) FAIL "head office not shown" contradicted by the Apollo row: group page `l-orange-bleue-france`, website lorangebleue-group.com, 1,200 staff, Role_started 2021-10, first item "Member of EuropeActive's President's Council for Operators", then "Chairman / CEO at L'Orange Bleue". Benker (INJOY, same doubt) got WEAK.
- Martin Mazanec (Fitify) PASS P2 without a currency check: first experience item "Co-Founder at Stealth Startup", Role_started 2026-09-01; Fitify listed after it. Only Fitify SEND.
- Iñigo Colomina (Trainingym): reason says "Founder and executive chairman of Trainingym"; the row says "Co-Owner & Chairman at Trainingym" (4th item). Founder is Rafa Martos. Board/investors are "Not the buyer" (Meijer FAIL on that basis), yet Colomina P2.
- Eugenio Perez Carlini (GO fit): "in Spanish club chains product means the training and activity programme" has no row support (Ferrovial manager, "Director Ciudad Deportiva").
- Annika Stark (SATS) WEAK "nothing confirms it", but raw summary and Apollo headline say "Head of training at SATS"; Gaute Sandal (SATS CDO, no headline) PASS P2.
- Andrew O'Connell: reason still says the Lykon link is to be checked; resolved 2026-11-28.

### C. Brand & tone — 3/3
No issues.

### D. Format & structure — 3/3
No issues.

### E. Output quality — 3/4
- Same title pattern, different verdicts: Chief Data (& AI) Officer (Prieto GO fit PASS vs Chojnacki Benefit FAIL); BD (Andås SATS PASS referral vs Rycerz FAIL); fitness product directors (Thoes Basic-Fit, ex Technogym functional-training PM, physio → member-app P1; Perez Carlini, facility background → training P2: lanes look swapped); Benefit product scope unknown (Balcerzak, Cybulski PASS referral; Bieńkowska WEAK though referral is allowed and she sits on the eFitness supervisory board; Jarek Zulpo, ex Head of Product, FAIL); customer service (Sec Ching Yong PASS referral vs Paweł Ciechomski FAIL).
- Beatrice Brestrich (Gymondo) P2 training is generous: row reads freelance instructor ("Personal- & Grouptrainerin & Head Coach | Dozentin | Ausbilderin | … Life Coach"); P3 or WEAK.
- Pools: "Operations (12)" names five then "…" (promote cannot be run from it); Storm-Olsen filed under tech-over-limit though SATS has no technical-integration PASS; strategy and data/AI pools claim a hypothesis change that is not needed.

## Top 3 issues
1. Jose Nercellas wrongly FAILed (row shows group page, Rennes HQ, EuropeActive operator council).
2. Martin Mazanec PASSed without a role-currency check (Stealth Startup since 2026-09).
3. FAILs without a card basis and inconsistent verdicts across companies (Olazabal/Huete, Chojnacki vs Prieto, Rycerz vs Andås, Colomina vs Meijer).

## Concrete fixes
1. Nercellas: PASS P3 referral or WEAK.
2. Mazanec: WEAK "newer Stealth Startup role from 2026-09; confirm still at Fitify".
3. Olazabal, Huete: PASS referral under the C-level rule or WEAK with a card reason; relabel the strategy pool "validator call, no card exclusion".
4. Chojnacki: WEAK "third tech/data at Benefit"; Kolsrud: referral or a card reason.
5. Colomina: reason "co-owner and chairman", re-decide under investors/board (P3 or WEAK), in line with Meijer.
6. Re-check Thoes and Perez Carlini lanes.
7. Brestrich P3 or WEAK; Annika Stark PASS P3 training, or the same evidence bar for Gaute Sandal.
8. One verdict for "only person below C-level" (Alterlund, Schopenhauer, Olivard).
9. O'Connell reason: Lykon resolved, never mention it.
10. Pools: list every name; move Storm-Olsen to an "IT application / function" pool.

## Coordinator review

```
agreement: ✅ agree
top_issue: Nercellas wrongly FAILed and Mazanec PASSed on a possibly stale role; both confirmed by the coordinator against the raw Apollo rows (Nercellas: group page, lorangebleue-group.com, 1,200 staff, EuropeActive council; Mazanec: "Co-Founder at Stealth Startup" first, Role_started 2026-09-01, headline still "CEO at Fitify").
```

All 10 fixes sent back to the same validator (playbook: QC fixes go to the agent that wrote the artifact). Mazanec goes WEAK until the Account facts round checks the role.
