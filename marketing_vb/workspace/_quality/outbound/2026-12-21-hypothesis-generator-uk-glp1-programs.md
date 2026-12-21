---
qc_date: 2026-12-21
agent: hypothesis-generator
artifact: workspace/outbound/campaigns/2026-12-21-uk-glp1-programs/hypothesis.md
track: outbound
artifact_type: hypothesis
total_score: 14/20
status: marginal
coordinator_review: pending
---

# QC Report: hypothesis-generator, 2026-12-21 (UK GLP-1 programs, FitXpress, katerina)

**Artifact:** `workspace/outbound/campaigns/2026-12-21-uk-glp1-programs/hypothesis.md`
**Total: 14/20** (marginal). One fix round, no regeneration. Segment, floor, persona and UK overrides are sound. The weak part is what the file says about Katerina's own earlier campaigns: several statements do not match the repo, and three decisions rest on them (re-open pitch, pool size, leading with D).

## Scores

| # | Category | Score | Max |
|---|----------|-------|-----|
| A | Adherence | 4 | 5 |
| B | Factual accuracy | 2 | 5 |
| C | Brand & tone | 3 | 3 |
| D | Format & structure | 2 | 3 |
| E | Output quality | 3 | 4 |

## Focus 1: is the pitch at a re-opened company really different?

- **Yes at the London (November), surgery and Vitality companies.** November sold a weight and BMI check inside the consultation. This one is about the months after it.
- **No, as the Rules stand, at the companies already pitched in October:** Reset Health, Habitual, Counterweight, LighterLife, PronoKal UK, and Medicspot inside Doctor Care Anywhere.
  - l.120 says October had "no medication context". The sent copy did (`2026-10-06.../closelyhq-import.csv`): l.519 Reset Health "patients on weight-loss medication, monthly consultations included"; l.2768 Habitual "For people on the medication plan ... a guided two-photo scan taken at home before a check-in".
  - Body composition was already offered there: l.2751 (Habitual CEO), l.1182 and l.1188 (MoreLife, "lean mass and fat mass come back as estimates").
  - What is new is narrower: weight without fat and lean mass as the pain, and the pilot design. l.210 does not say that. It says "the topic is follow-up after the prescription", which repeats October.
- **The writer cannot apply the rule.** The messages card takes only sections titled rules, use case, message angle, outreach language and decisions (`outbound_pack.py` l.886-894). The re-contact table (l.90-100) and "How this differs" (l.118) never reach it. l.203 and l.210 refer to lists of companies the writer will not have.
- l.210 also conflicts with l.206 for Counterweight and LighterLife (sub-segment D: "no prescribing topic").

## Focus 2: do the company facts carry a source?

- Mostly yes. Most seeds have a program URL, and the [S] and [F] tags and "(c) is not checked" are honest.
- **No source:** Counterweight "medication-supported follow-up" (l.96; its known programs are diet replacement, so it may fail floor (a) and the l.224 anti-case); WeightWatchers UK phone body scan (l.28, l.217; the only link is CheqUp's page); Cleveland Clinic London medication program (l.99, no link, no tag).
- **[S] or "search only" with no URL:** The Slimming Clinic, Cosmetic Skin Clinic, HealthExpress, Circle, Spire, Nuffield.

## What was wrong (specific)

### A. Adherence: 4/5
- Delta format, packs, learnings and registry were used as the prompt asks.
- The file never names an ICP section. l.243 flags only the revenue floor. Dropping the `icp-detail.md` §2 lead (UK pharmacies, compliance and defensibility) and its buyer Head of Compliance & Risk is not flagged. The EU twin's QC of 2026-12-14 raised the same point.

### B. Factual accuracy: 2/5
- Correct: all re-contact people counts checked against `katerina-registry.json`; HYP-2 baselines; product numbers.
- l.88 "The four London campaigns searched London only": false. 28 of their 59 IN companies are outside London (UK-A 20, UK-B 8), and the people pull was UK-wide.
- l.120 "no medication context": false (Focus 1).
- l.27 says October "went mostly to such providers" (D); l.120 says about half its people were at franchise and head-office diet programs. Of 223 people sent, MoreLife and Counterweight were 80 (36%) and LighterLife 68 (30%).
- l.27 "8 positive of 50" as evidence for D: only 4 of the 8 came from D-type providers (Counterweight 3, MoreLife 1), and one of those is not a buying signal (`data-2026-10-29.md` l.196-203). The other 4: an imaging company, Reset Health (A), an NHS trust (an anti-case here), LighterLife.
- l.26 "2-3 people per company": 72 of November's people were existing connections. The cold pulls gave 70 people from 52 companies (about 1.3 each), and 16 companies gave nobody.

### C. Brand & tone: 3/3
- No issues.

### D. Format & structure: 2/3
- "Feature screen" is an h3 inside Sub-segment (l.104). The validate card picks h2 titles only, so it is lost there. It was h2 in the EU twin.
- With no `icp-detail.md §N` reference, the validate card also drops the ICP segment.

### E. Output quality: 3/4
- **Live threads are missing.** The EU twin had a "Replies on file" column; this table has none.
  - Five companies; details are kept in the private repo (`outbound/2026-12-21-uk-glp1-programs-holds.md`).
- **The pool is thinner than stated.**
  - 5 of the 41 "new" companies were on the November lists and searched: HealthExpress, Weightless, Mayfair Weight Loss Clinic, Pearl, Prescription Doctor. No one was messaged at any of them.
  - November also held out 20 companies that Katerina contacts herself (November file l.237, l.440). The file does not say this; l.250 only asks for a check before step 3.
- The D stop rule (l.262) cannot fire: 20 accepted needs about 67 invites from about 8 companies.
- D buyers deliver NHS-commissioned services. l.220 excludes NHS bodies because there is no approved data-assurance wording, but the D objections (l.132) and Open questions do not mention that gap.

## Top 3 issues (priority for improver)

1. The re-open rule (l.210) repeats October's topic at six companies, l.120 misdescribes October, and the message card does not carry the list of re-opened companies.
2. The re-contact table omits live and warm threads, MoreLife and Counterweight first.
3. Pool size and the case for D rest on wrong readings of the November and October campaigns.

## Coordinator review

(заполняется Claude в чате после автозапуска QC)
