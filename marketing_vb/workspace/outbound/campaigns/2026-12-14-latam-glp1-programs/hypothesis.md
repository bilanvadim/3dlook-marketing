---
product: fitxpress
profile: katya
market: South America + Mexico (PROFILE_GEO["katya"]; Israel and the Gulf are not in this brief)
created: 2026-12-14
status: approved
approved: 2026-12-14
use_case: fx-telehealth-weight-loss
angle_source: https://3dlook.ai/fitxpress/for-glp-1-programs/
cap_per_group: 50
message_max_chars: 900/700
referral_call: yes
banned_terms: [Yazen, UK Meds, UK-Meds, Healthyr, Erakulis, Zing Coach, Verv, Safariland, Burlington, Jim's Formal Wear, Generation Tux, Tailoor, Redthread, Prism, Size Stream, Fit:match, Bodygram, Mirrorsize, Bodd, Spren, InBody, Tanita, Withings, seca, Omron, Evolt, Styku, Fit3D, Boditrax, Hims, Noom, Signos, Oviva, Ozempic, Wegovy, Mounjaro, Zepbound, Saxenda, Rybelsus, Foundayo, Olire, Lirux, Ozivy, Poviztra, Zempneo, Semaclique, semaglutide, semaglutida, tirzepatide, tirzepatida, liraglutide, liraglutida, orforglipron, retatrutide, Novo Nordisk, Lilly, EMS, Germed, Biomm, Hypera, Eurofarma, Medix, Elea, NovoDia, SURMOUNT, ANVISA, COFEPRIS, INVIMA, ANMAT, DIGEMID, ARCSA, ANS, CFM, CFF, Conitec, SUS, IMSS, ISSSTE, Fonasa, Supersalud, Superintendencia, Profeco, Procon, Federal Police, PAHO, ABESO, SBEM, ENSANUT, Peso Saudável, LGPD, GDPR, HIPAA, SOC 2, FDA, AWS, US-West, data residency, medical device, MDR, CE mark, compliant, certified, certification, accredited, clinically validated, clinically proven, medical-grade, accuracy, accurate, 3.5%, mean absolute error, MAE, verify, verified, verification, eligibility, eligible, mismatch, fraud, fraudulent, fraudster, cheat, cheating, liar, lying, fake, faked, manipulate, manipulated, compounded, compounding, AI-generated, DEXA, DXA, BIA, bioimpedance, bioimpedância, bioimpedancia, impedance, MRI, visceral, muscle, sarcopenia, retention, churn, obese, before and after, before-and-after, bikini, summer body, burn fat, fat loss, cellulite, anti-aging, cure, reversal, guarantee, guaranteed, ROI, free trial, trial, anonymous, not stored, no personal data, positioned as, selfie, selfies, funding, investor, investors, valuation, acquisition, acquired, merger, IPO, writer note, never a promise, not a promise, context only, generic figure, Circling back, Following up, Saw your post]
learnings: 2026-10-30
---

# Outbound Hypothesis: 2026-12-14, body composition between clinic visits for GLP-1 and medical weight-loss programs in South America and Mexico (Katya)

- **Campaign:** `2026-12-14-latam-glp1-programs`, the Latin American twin of `2026-12-14-eu-glp1-programs` (`olena`, approved 2026-12-14). Same page, same idea, same sub-segment logic (A to F), lanes, Rules structure and page-derived claims; everything region-specific is rebuilt here. The EU twin never appears in copy.
- **Sender:** Kateryna (Katya) Boichuk, profile `katya`. Geography = `PROFILE_GEO["katya"]` in `scripts/outbound-pipeline.py`: Brazil, Argentina, Chile, Colombia, Peru, Ecuador, Bolivia, Uruguay, Paraguay, Venezuela and Mexico. The tuple also lists Israel and the Gulf from her closed market; they are not in this brief. Central America and the Caribbean belong to no profile and stay out. `OWNER["katya"] = "Kateryna"`: `Kateryna` alone on the last line. Calendar https://meetings.hubspot.com/kateryna-boichuk (`outbound-message2-template.md`) in every Message 2. English cold copy (Katya's Latin America default, decided by Vadim for 2026-11-05 and kept in 2026-11-19; Open question 2).
- **Angle source, cited for every product claim:** the live use-case page https://3dlook.ai/fitxpress/for-glp-1-programs/. Re-fetched with curl on 2026-12-14: HTTP 200, no redirect, "Last updated: December 2026". Every page line this file uses was found in the live text and in the capture of record `workspace/pages/for-glp-1-programs/published-live-2026-12-10.md` (string checks: the scale-weight pain line, "treatment decisions remain with the care team", the Smart Scales cross-check, the pilot measures, "Clinic methods stay wherever the protocol requires them", "No integration fee", the lean-mass FAQ, "including weight management programs"). The page is the one content link in the messages, plain text, no UTM.
- **ICP:** `icp-detail.md` §1 (Telehealth & GLP-1 / Weight Loss Programs) is the core; §2, §5 and §4 are the nearest sections for sub-segments B, C and E, each with a departure in Learnings applied. `icp-detail.md` names no Latin American geography; Katya's market is Latin America (CLAUDE.md §5) and her 2026-10-05 weight-loss campaign is the precedent. Use-case file `fx-telehealth-weight-loss` (the card loads it); its hero line, its "Smart Scales detects self-reported weight mismatch" framing and its KPI list are not copy.
- **Registry, checked 2026-12-14** (`outbound-registry.py status`, `global-company-registry.json`, `katya-registry.json`, a name search of the other four registries): `katya` holds 87 Latin American companies from four campaigns (2026-10-05: 38, 10-19: 11, 11-05: 18, 11-19: 20). 36 of them touch this thesis and may return as re-opens, with their history below; only people `katya` never messaged are invited. No Latin American company is held by another profile; Nutrium (Portugal) is `olena`'s and stays there. No 3DLOOK customer is in Latin America; the 12 registry customers and any HubSpot closed-won account stay out.

> **Read this first.**
> 1. **One idea, taken from the page.** A GLP-1 program follows patients between clinic visits mostly by scale weight. Weight shows how much a patient lost, not how much of the loss was fat and how much lean mass. FitXpress adds a guided two-photo scan to the program's own app at intake and at each scheduled check-in: 80+ body measurements, fat and lean mass estimates beside weight, one timestamped record per scan for the care team, dated progress views for the patient. Clinic assessments stay wherever the protocol requires them.
> 2. **Broad on purpose (Vadim 2026-12-14: as many people as honestly fit).** Six sub-segments, every organization type that runs or supports a GLP-1 or medical weight-loss program in Katya's countries: telehealth and online-doctor programs (A), pharmacy groups that prescribe through their own doctors or run a weight program with follow-up (B, Mexico's consultorio model above all), private obesity, metabolic and bariatric centers (C), digital obesity programs and companion apps (D), health plans, insurers with care teams and corporate-health platforms running an obesity program (E), aesthetic, nutrology and longevity chains with a supervised GLP-1 program (F). About 140 candidates (Brazil 68, Mexico 30, the rest 42); expected 60-90 IN; step 2 proceeds at 40. People: about 330-500 invites. Large groups at most 15 people, program owners and group-level roles only; franchise networks: head office, with unit owners as `referral`, at most 5.
> 3. **What is new against Katya's earlier campaigns.** 2026-10-05 was a fixed Sales Navigator list across five mixed segments, with GLP-1 as context only; 10-19 went to longevity memberships, 11-05 to life underwriting, 11-19 to gym chains. This is Katya's first campaign on the GLP-1 page, the first researched GLP-1 list across all her countries, the first with pharmacy consultorios, hospital obesity centers, health-plan obesity programs and the page's pilot design. 36 companies may return with a new angle and their history shown; only new people.
> 4. **Two hard lines in every message.** The scan never decides or supports a decision on prescribing, eligibility, dosing, reimbursement, coverage or continuation, and copy never cites a regulator, a payer, a public system, a medical society, a consumer agency, a court or the press. Medication appears only as "GLP-1" or "weight-loss medication": no drug, molecule, brand or manufacturer name. Never one country's market to a prospect in another.
> 5. **No Latin American client, no named weight-management client.** Proof is the page's anonymized lines and 3DLOOK-wide scale (Rules). Training data comes from the US and Europe (`proof-points.md`); Latin American populations are not characterized separately (replies only).

---

## Vadim's direction 2026-12-14 (relayed by the coordinator)

1. Geography: Latin America, the `katya` profile's countries (`PROFILE_GEO["katya"]`).
2. Sender: `katya` (Kateryna Boichuk). Signature, language rules and calendar link from her earlier Latin American campaigns and the profile config.
3. Product: FitXpress, built on the live landing https://3dlook.ai/fitxpress/for-glp-1-programs/. Pains, value arguments and wording come from the live page; the page is the one content link in messages, plain, no UTM.
4. «Розшир максимально, щоб побільше людей було»: as broad as honestly fits the ICP. Every organization type that runs or supports a GLP-1 or medical weight-loss program, in clear sub-segments; a company list well above 20-30; targets per sub-segment and per country; search queries per country in Spanish and Portuguese; a low size floor; a wide title block and a generous per-company cap, tighter for big multi-site groups.
5. Standing rules: Message 1 is a question that explains the pain and the fix (never just "two photos"); Message 2 asks for a call; no client names; no accuracy figures beyond approved proof points; no "HIPAA compliant"-style claims; repeats of topic and wording inside one company are fine.
6. Template: `2026-12-14-eu-glp1-programs/hypothesis.md`, reused for structure, frontmatter keys, sub-segment logic, rules, banned terms and page claims; region-specific parts adapted.

## Vadim's decisions 2026-12-15

1. **Large-group cap raised from 15 to 30 people per group** («з великих ліміт підійми до 30»). Still program owners and group-level roles first; branch, store and ward roles stay out. Decision 1 of 2026-12-14 is superseded on this number only; franchise networks stay at 5. The code reads only `cap_per_group: 50`, so the 30 is a validator rule the coordinator recounts before `promote` and `build-import`.
2. **People sources:** Hlib's Sales Navigator export of 2026-12-15 (321 rows, company names normalized to the shortlist) plus an Apollo top-up for the companies where the export gave fewer than 10 people (251 credits, 236 written).
3. **After the validation checkpoint (110 PASS, 56 WEAK of 548; Vadim: «все так» to the coordinator's recommendations):**
   - The send list is approved as the base.
   - The strongest WEAK are taken: the head of nutrition at Fundacion Valle del Lili, the two nutrition physicians at RedSalud, Amil's own-services director and the two Total Care people, the director general of Clinica del Occidente, the three Hapvida people the validator named, and the CTO of Telemedicina Morsch (no longer the only person at the account). The other WEAK stay out.
   - Two pools are added to the persona: health-plan network and physician-relations directors (referral angle), and Auna's country heads for Mexico and Colombia. Single-hospital directors, center directors and department heads stay out.
   - Avena stays on `katya`.
   - Keralty Mexico is in for `katya` (Mexico is her market): Paula Garavito, VP Business Development, is taken.
   - **List of 159 approved 2026-12-15** («апрув списка»). **Clinica Santa Maria stays in** («не виключати клініку») as an exception to the Anti-cases deal rule: its parent group was sold (closed about 2026-12-03); copy never mentions the sale, the parent or the buyers. The four Einstein main-hospital directors stay PASS as referral.
   - A second Apollo enrich by program titles (obesity, bariatric, preventive medicine, telemedicine, digital health, primary care, nutrition leads): 68 credits, 68 written. Apollo total for the campaign: 331 credits.

## Vadim's decisions 2026-12-14 (answers to the open questions; hypothesis approved the same day)

Vadim answered «все ок» to the five open questions; every recommended default stands.

1. **Large groups: at most 15 people per group, 5 per franchise network** (franchise unit people as `referral`). Program owners and group-level roles only. The pipeline reads one cap (`cap_per_group: 50`), so the 15 and the 5 are validator rules the coordinator recounts before `promote` and `build-import`.
2. **Evidence floor accepted,** including the new clause "a named team of five or more clinicians".
3. **Boundary line:** no "not a medical device" line; every Message 2 carries "FitXpress supports remote progress tracking and clinician review; treatment decisions remain with the care team."
4. **Vidalink:** re-opened only if step 2 finds clinical follow-up inside the benefit; the benefit's name stays out of copy.
5. **Language:** English.
6. Applied defaults stand: compounding pharmacies and programs promoting compounded or unregistered GLP-1 are out.

## Vertical

Organizations in South America and Mexico that run, prescribe for, dispense with follow-up, or fund a GLP-1 or medical weight-loss program in which patients are followed over months, mostly remotely, between clinic visits.

## Sub-segment

Product decisions in Katya's countries. Named leads below come from a desk pass on 2026-12-14 and from `katya`'s registry; step 2 verifies every one, and none is imported unchanged. The desk pass found named programs mostly in Brazil and Mexico; Spanish-speaking South America is thinner, and its targets are estimates that step 2 may not reach.

**Size floor (low on purpose; a departure from the `icp-detail.md` §1/§2 $2M+ revenue floor).** No headcount floor (Vadim 2026-09-29). Revenue is rarely published by private Latin American providers, so a company is IN when it shows all three of: (a) a live, paid GLP-1 or medical weight-loss program with follow-up beyond the first prescription (repeat consultations, dose-adjustment or refill reviews, nutrition or coaching check-ins, clinic visits over at least three months); (b) a patient-facing channel it controls (its own app, a patient portal, a web or WhatsApp-led flow run by its own team) or two or more clinics or consultorios; (c) evidence of scale: 10+ employees on LinkedIn, or two or more sites, or a published revenue or patient figure, or a named multidisciplinary team of five or more clinicians on its own site (Latin American clinics under-report staff on LinkedIn). Revenue of $2M+ or a published patient base scores fit 4-5; the three conditions without it score fit 3. Single-doctor practices, single-site clinics with no digital channel, and sellers with no follow-up fail.

**A. GLP-1 telehealth and online-doctor programs (core; `program`, `clinical`, `pharmacy` lanes).** Telemedicine companies, digital clinics and lab or hospital groups' digital units that prescribe GLP-1 medication and follow patients with consultations, dose reviews or coaching.
- Brazil: Sabin Clinic (Grupo Sabin's metabolic-health unit, launched 23 November 2026 in Brasília: quarterly digital packages with telemedicine endocrinologists, nutritionists and nurses, [NeoFeed](https://neofeed.com.br/negocios/sabin-entra-na-disputa-das-canetas-emagrecedoras-com-nova-unidade/)); Telemedicina Morsch (GLP-1 program with medical follow-up and dose adjustment, [site](https://telemedicinamorsch.com.br/tratamento-com-caneta-emagrecedora)); Dasa (a "GLP-1 package" of tests including body composition, [NeoFeed](https://neofeed.com.br/negocios/a-dasa-quer-uma-dose-do-mercado-de-r-18-bilhoes-das-canetas-emagrecedoras/); large group, in-clinic overlap, not displacement); Liti and MedTrue/MedSlim (re-open); generalist telehealth (L2D Saúde Digital re-open, Conexa, Docway, Dr. Consulta, Amor Saúde) IN only with a GLP-1 or obesity program of their own; others from the Brazil queries.
- Mexico: Clivi (online clinic for obesity and diabetes; medication programs with medical follow-up, specialized nutrition, psychological support and an exercise plan, [Expansión, 2026-02-12](https://expansion.mx/tecnologia/2026/02/12/salud-tecnologia-diabetes-reducen-costo)); others from the Mexico queries.
- Spanish-speaking South America: Llamando al Doctor (AR), holadr. IPS (CO), Reliv (EC) as re-opens only with a GLP-1 program; 1DOC3 (CO), Medismart (CL) and others from the country queries.
- **Target: 44 candidates, about 28 IN.**

**B. Pharmacy groups that prescribe through their own doctors or run a weight program with follow-up (`pharmacy`, `program` lanes).** IN only with (a) GLP-1 prescribing by the group's own or contracted doctors (Mexico's consultorios adjacent to pharmacies, a chain-owned telemedicine service), or (b) its own weight-control program with scheduled follow-up consultations. Chains that only dispense prescriptions written elsewhere fail, whatever their size. Brazilian pharmacists do not prescribe GLP-1, so a Brazilian chain is IN only through a telemedicine service of its own or a follow-up program.
- Mexico: Farmacias Benavides (a "Consulta Control Peso" through its BenaMedic consultorios, [Benavides](https://www.benavides.com.mx/benamedic); a reported purchase by Farmacias del Ahorro is unconfirmed, step 2 checks the deal rule), Farmacias del Ahorro, Farmacias Similares (Dr. Simi consultorios), Farmacias Guadalajara, Farmacias San Pablo ([Expansión, 2026-01-15](https://expansion.mx/empresas/2026/01/15/farmacias-guadalajara-similares-o-del-ahorro-cual-ofrece-mas-servicios-de-salud)).
- Brazil, IN only with (a) or (b): RD Saúde (Raia Drogasil), Pague Menos (GLP-1 a fast-growing share of sales, investing in digital channels, [Consumidor Moderno](https://consumidormoderno.com.br/pague-menos-glp1-ia-experiencia-do-consumidor/)), Panvel, DPSP, Araujo.
- Elsewhere, same test: Cruz Verde, Salcobrand, Ahumada and Dr. Simi (CL), Cruz Verde (CO), Farmacity (AR), InRetail Pharma (Inkafarma, Mifarma; PE).
- **Target: 15 candidates, about 6 IN.** Every B row is a large group (rule below).

**C. Private obesity, metabolic and bariatric centers with follow-up between visits (`clinical`, `program` lanes).** Specialist obesity clinics, private hospital obesity centers and bariatric centers that combine medication, surgery or both with remote or scheduled follow-up.
- Brazil: Instituto GL and Instituto Lumiere (re-open), Grupo Endos, obesity centers of private hospital groups (Hospital Israelita Albert Einstein, Hospital Alemão Oswaldo Cruz, Rede D'Or), private bariatric centers from the queries.
- Mexico: Obesity Solutions (non-surgical GLP-1 treatment with a nutrition app for follow-up, [site](https://obesitysolutions.com.mx/en/sin-cirugia)); bariatric centers in Tijuana, Monterrey and Guadalajara that run remote follow-up after the patient returns home (many patients live in the US; the row stays on `katya` when the company and its product decisions are in Mexico, `patients=` noted).
- Elsewhere: Clínica Las Condes and Clínica Alemana obesity centers (CL), Instituto Cormillot (AR), Céntriqo (EC, re-open only with a program), private obesity centers in Colombia and Peru from the queries.
- **Target: 24 candidates, about 13 IN.** Clinical obesity care has the fewest positive replies in the pooled data (3/87, HYP-4 `[watch]`): kept, read separately.

**D. Digital obesity programs, nutrition platforms and GLP-1 companion apps (`program`, `clinical`, `partnership` lanes).** Apps and programs that run a medication-supported track or serve GLP-1 patients and their clinics, with or without own prescribers.
- Brazil: Liti (re-open; online obesity program with prescriptions, medication delivery and a connected scale in its app, noted 2026-10-05; overlap, not displacement), Tecnonutri, Dieta e Saúde, Vigilantes do Peso (owner check), others from App Store Brazil.
- Mexico: Avena (nutrition app a GLP-1 clinic gives its patients; `partnership` route), others from App Store Mexico.
- Peru and the region: Fitia (nutrition app, HQ check; IN only with a GLP-1 product or clinic channel).
- **Target: 11 candidates, about 6 IN.**

**E. Health plans, insurers with their own care team, and corporate-health platforms that run an obesity or GLP-1 program (`program`, `clinical`, `partnership` lanes).** Coverage of the medication is not required; a care program with follow-up is. Underwriting is not the use here (2026-11-05 territory).
- Brazil: health plans and insurers with care teams (Alice, Sami, Omint, SulAmérica, Bradesco Saúde, Porto Saúde, Hapvida NotreDame Intermédica, Unimed cooperatives with their own preventive programs, Care Plus with a route check); corporate-health re-opens only with an obesity program (Vidalink, Open question 3; GESmed, Salvia, Atrys Brasil/AxisMed, Wellbe, iMND, Nilo Saúde, Amparo Saúde, Abertta Saúde).
- Mexico: Sofía (insurer with its own doctors), GNP and AXA's health arm (step 2 keeps them apart from the 11-05 life rows).
- Colombia: Sura, Colsanitas/Keralty (its expert consensus ties drug treatment to a formal integrated program with monthly to quarterly follow-up, [repositorio Unisanitas](https://repositorio.unisanitas.edu.co/bitstreams/3189ccb7-cf1a-4015-ab59-438273ba7871/download)), Compensar. Chile: Isapres Colmena, Consalud, Banmédica, Cruz Blanca (route check). Argentina: OSDE, Swiss Medical, Galeno, Medifé, Omint. Peru: Pacífico Salud/Sanna, Rímac, Auna.
- **Target: 29 candidates, about 12 IN.** Most E rows are large groups.

**F. Aesthetic, nutrology and longevity chains that sell a doctor-supervised GLP-1 program (medium fit; `program`, `clinical` lanes).** IN only with a structured program of several months with medical follow-up; one-off injection sales fail.
- Brazil re-opens from 2026-10-05 (Emagrecentro, Magrass, Lipocenter, Siluets, Pró-Corpo, Face Doctor, Grupo 5S) and from 2026-10-19 (Fleury Lifecare, Care Club, Centeni, Med-Rio Check-up, Humanolab, Timeless, Lonvida, ERA Longevity, AIONIS, Zentum, Previva), each only where step 2 finds a GLP-1 program today; new nutrology and aesthetic chains from the queries.
- Mexico, Colombia, Chile: aesthetic and medical-spa chains with a "programa médico de pérdida de peso" from the queries.
- **Target: 17 candidates, about 9 IN.**

**Large groups.** A private healthcare, diagnostics, health-plan, occupational-health or pharmacy group with five or more hospitals, clinics, labs, health centers, consultorios or pharmacies, where the weight program is one service among many: Dasa, Fleury, Grupo Sabin, Rede D'Or, Einstein, Hapvida, larger Unimed cooperatives, Sura, Keralty/Colsanitas, Auna, Swiss Medical, OSDE, every B chain and every similar group. Step 2 marks them `large_group=yes`; step 4 keeps at most 15 people per group, program owners and group-level roles only (Target buyer persona). At Grupo Sabin the Sabin Clinic team is the program owner.

**Franchise networks** (Emagrecentro, Magrass, Lipocenter, Siluets, Face Doctor and similar): the franchisor's head office is the buyer, because the client app belongs to the franchisor. Unit owners and unit staff are `referral`, at most 5 per network (2026-10-05 rule).

**Totals:** about 140 candidates (A 44, B 15, C 24, D 11, E 29, F 17); expected **60-90 IN** (about A 28, B 6, C 13, D 6, E 12, F 9), with 12-18 of them re-opens. Step 2 proceeds at 40 verified IN.

### Per-country targets (candidates)

| Market | Candidates | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| Brazil | 68 | 22 | 5 | 9 | 6 | 14 | 12 |
| Mexico | 30 | 9 | 5 | 7 | 3 | 3 | 3 |
| Colombia | 10 | 3 | 1 | 2 | 0 | 3 | 1 |
| Chile | 10 | 2 | 2 | 2 | 0 | 3 | 1 |
| Argentina | 10 | 3 | 1 | 2 | 1 | 3 | 0 |
| Peru | 7 | 2 | 1 | 1 | 1 | 2 | 0 |
| Ecuador | 3 | 2 | 0 | 1 | 0 | 0 | 0 |
| Uruguay, Paraguay, Bolivia, Venezuela | 2 | 1 | 0 | 0 | 0 | 1 | 0 |
| **Total** | **140** | **44** | **15** | **24** | **11** | **29** | **17** |

### Search queries for step 2 (country and language)

| Market | Queries (company-researcher adds the obvious variants) |
|---|---|
| Brazil (PT) | "tratamento com caneta emagrecedora telemedicina acompanhamento"; "programa de emagrecimento GLP-1 online médico nutricionista"; "clínica de obesidade acompanhamento online aplicativo"; "centro de obesidade hospital acompanhamento multidisciplinar"; "nutrologia programa de emagrecimento acompanhamento mensal"; "plano de saúde programa de obesidade acompanhamento"; "gestão de saúde corporativa programa obesidade"; "farmácia telemedicina consulta emagrecimento"; "aplicativo acompanhamento caneta emagrecedora"; "clínica estética programa médico emagrecimento caneta" |
| Mexico (ES) | "tratamiento para bajar de peso GLP-1 en línea seguimiento"; "clínica de obesidad seguimiento en línea app"; "programa médico control de peso mensual"; "consultorio farmacia control de peso"; "centro de cirugía bariátrica seguimiento a distancia"; "aseguradora programa de obesidad"; "app seguimiento tratamiento GLP-1 México" |
| Colombia (ES) | "programa manejo integral de obesidad"; "clínica de obesidad Bogotá Medellín seguimiento virtual"; "telemedicina obesidad Colombia"; "EPS programa de obesidad seguimiento" |
| Chile (ES) | "programa obesidad GLP-1 clínica Santiago"; "isapre programa de obesidad"; "telemedicina bajar de peso Chile seguimiento" |
| Argentina (ES) | "tratamiento obesidad GLP-1 programa online Argentina"; "prepaga programa de obesidad"; "clínica de la obesidad Buenos Aires seguimiento" |
| Peru (ES) | "programa de obesidad GLP-1 Lima clínica"; "EPS programa control de peso Perú"; "telemedicina bajar de peso Perú" |
| Ecuador, Uruguay, Paraguay, Bolivia, Venezuela (ES) | "programa médico control de peso [país]"; "clínica de obesidad [país] seguimiento" |
| Every market | LinkedIn company search: "obesidade", "emagrecimento", "nutrologia", "obesidad", "control de peso", "medicina metabólica", "GLP-1"; App Store and Google Play country stores: GLP-1 companion and medical weight-loss apps with a Latin American publisher; Distrito, Liga Ventures and Crunchbase tags "obesity", "GLP-1", "metabolic health" with a Latin American HQ |

### Re-contact history (`katya`, no contract; re-open at company level, new people only)

Counts are people in `katya-registry.json` (2026-12-14). A company returns only if step 2 confirms it runs a GLP-1 or medical weight-loss program today; Vadim waives it in `check --waive-companies`. Everyone `katya` messaged before, in any campaign, FAILs as a person.

| Company | Sub | Earlier campaign | People in registry | Replies on file |
|---|---|---|---|---|
| Liti | A/D | 2026-10-05 | 7 | none |
| MedTrue (MedSlim) | A | 2026-10-05 | 2 | none |
| L2D Saúde Digital | A | 2026-10-05 | 4 | none |
| Llamando al Doctor (AR) | A | 2026-10-05 | 4 | none |
| holadr. IPS (CO) | A | 2026-10-05 | 2 | none |
| Reliv (EC) | A | 2026-10-05 | 3 | none |
| Instituto GL | C | 2026-10-05 | 1 | none |
| Instituto Lumiere | C | 2026-10-05 | 1 | none |
| Céntriqo (EC) | C | 2026-10-05 | 2 | none |
| Vidalink | E | 2026-10-05 | 16 | none (Open question 3) |
| GESmed, Salvia, Atrys Brasil (AxisMed), iMND | E | 2026-10-05 | 4, 3, 3, 1 | none |
| Nilo Saúde, Amparo Saúde, Abertta Saúde | E | 2026-10-05 | 10, 2, 1 | none |
| Wellbe | E | 2026-10-05 | 3 | 1 personal question (that person stays out) |
| Emagrecentro, Magrass, Lipocenter, Siluets | F | 2026-10-05 | 2, 8, 1, 4 | none |
| Pró-Corpo, Face Doctor, Grupo 5S | F | 2026-10-05 | 3, 1, 2 | none |
| Fleury Lifecare | F | 2026-10-19 | 20 | none (large group) |
| Care Club, Centeni, Med-Rio Check-up, Humanolab, Timeless | F | 2026-10-19 | 4, 3, 7, 3, 3 | none |
| Lonvida, ERA Longevity, AIONIS, Zentum | F | 2026-10-19 | 2, 2, 2, 1 | Zentum: 1 unclear |
| Previva | F | 2026-10-19 | 1 | 1 decline (that person stays out) |

36 companies in all; 12-18 expected to return as IN (Liti and MedTrue most likely). Not re-opened: the 18 underwriting companies of 2026-11-05 (their health-plan sister companies, such as Bradesco Saúde, are separate rows and step 2 keeps the names apart); the 20 gym chains and platforms of 2026-11-19, unless step 2 finds a medically supervised GLP-1 program run by the chain; tele-diagnostics, employee assistance, mental health, pharmacogenetics and philanthropic providers of 2026-10-05 (Telecárdio, RWE Telemedicina, TELUS Health Brazil, Grupo Wellness Latina, Saluta, Zínea, Terapia Online, Sensorial, GnTech, SPDM, OrienteMe, Inc Beauty); N2B Brasil (body-composition kiosks, Anti-cases). Warm threads stay in the reply kit, never a cold re-invite: Inc Beauty (a question from its head of commercial, 2026-10-05) and Sensorial (a CEO asking for the studies, 2026-10-05).

## Feature screen (step 2 writes it into `notes` on every row)

- `sub=A|B|C|D|E|F`
- `program=` what the company runs, with the URL that shows it (GLP-1 program, consultorio weight control, obesity center pathway, companion app, health-plan obesity program)
- `rx=own-prescribers|group-prescribers|partner-prescribers|none`
- `follow_up=` cadence and form (monthly consultation, dose review, nutrition check-ins, clinic visits)
- `channel=app|portal|web|whatsapp|clinic-only` and `app=` store URL where there is one
- `body_metrics=none|entered-weight|scale-photo|connected-scale|in-clinic-device|phone-scan` (`phone-scan` is held for Vadim as competitive displacement)
- `compounded=yes|no`: yes when the company's site sells or promotes compounded ("manipulada", "magistral") or unregistered GLP-1 products; yes is OUT (Anti-cases)
- `size=` the evidence for the floor (LinkedIn headcount, sites, published figure, named clinical team) and `revenue_estimate`
- `parent=` and `deal=` (role and date where there is one)
- `history=` campaign and date for re-opens
- `route=` for any row whose parent or HQ may belong to another profile
- `large_group=yes|no` (definition in Sub-segment); `franchise=franchisor|unit|no`
- `patients=local|us|both` on Mexican C rows
- `yazen_market=yes|no`: yes when the program serves patients in Sweden, Norway, Denmark, the Netherlands, Spain or Germany (rare here); these companies never get the 34,000 line (Rules)
- `b_basis=own-prescribing|group-prescribing|follow-up-program` on every B row, with the URL that shows it

## Use case (1 sentence)

A GLP-1 or medical weight-loss program in South America or Mexico adds a guided two-photo FitXpress scan to its own app or web flow at intake and at each scheduled check-in, so its care team reviews 80+ body measurements and fat and lean mass estimates beside weight at every remote follow-up and the patient sees dated progress in the program's app, while prescribers can also compare a Smart Scales weight estimate with the weight the patient entered against review thresholds the program sets, with every clinical and prescribing decision left to the care team.

## Why this is plausible (3 reasons grounded in evidence)

1. **GLP-1 treatment in Latin America is growing fast, getting cheaper and moving into private, digital and pharmacy channels.** Context for the hypothesis; none of these figures goes into copy.
   - Brazil: the semaglutide patent expired on 20 March 2026 ([Olhar Digital](https://olhardigital.com.br/2026/03/20/medicina-e-saude/ozempic-sem-patente-brasil-aflito-por-genericos-novas-canetas-chegam-em-breve/)); the first nationally produced semaglutide pen and a first generic followed ([BBC via O Povo, 2026-05-30](https://www.opovo.com.br/agencia/bbc/2026/05/30/amp/quando-a-ozivy-concorrente-do-ozempic-feita-no-brasil-deve-custar-e-quando-a-caneta-chegara-as-farmacias.html); [Correio da Manhã, August 2026](https://www.correiodamanha.com.br/especiais/saude/2026/08/311470-anvisa-aprova-primeiro-generico-de-semaglutida-no-brasil.html)). Retail GLP-1 sales were about R$10 billion in 2025, forecast to double in 2026 ([IstoÉ Dinheiro, 2026-01-08](https://istoedinheiro.com.br/canetas-emagrecedoras-mercado-brasil-712026)); weight-loss pens were about 11% of listed pharmacy chains' revenue in Q2 2026 ([Forbes Brasil, October 2026](https://forbes.com.br/forbes-money/2026/10/canetas-emagrecedoras-ja-representam-11-da-receita-de-grandes-redes-de-farmacias-no-brasil/)); prescriptions on one digital-prescription platform grew more than 300% between 2024 and 2025 ([Viva](https://viva.com.br/saude-e-bem-estar/prescricoes-de-canetas-emagrecedoras-crescem-mais-de-300-entre-2024-e-2025.html)). Lab groups are building programs: Sabin Clinic (above) and Dasa's GLP-1 package. Health plans have no duty to cover outpatient pens and feel the pressure ([Viva](https://viva.com.br/saude-e-bem-estar/canetas-de-glp-1-transformam-tratamento-da-obesidade-nos-sistemas-de-saude.html); [Revista Apólice, May 2026](https://revistaapolice.com.br/2026/05/canetas-emagrecedoras-pressionam-planos-de-saude/)); in September 2026 the Ministry of Health asked Conitec to assess the pens for the public system ([Agência Gov](https://agenciagov.ebc.com.br/noticias/202609/ministerio-da-saude-protocola-na-conitec-pedido-de-analise-para-incorporacao-de-canetas-emagrecedoras-no-sus)).
   - Mexico: 37.3% of adults live with overweight and 38.9% with obesity (ENSANUT 2023, via [Expansión, 2026-02-12](https://expansion.mx/tecnologia/2026/02/12/salud-tecnologia-diabetes-reducen-costo)); oral semaglutide was approved in August 2026 ([Expansión, 2026-08-17](https://expansion.mx/empresas/2026/08/17/mexico-aprueba-semaglutida-oral-novo-nordisk-wegovy)); a Mexican pharma company is launching biocomparables ([Expansión, 2026-11-17](https://expansion.mx/empresas/2026/11/17/medix-biocomparables-ozempic-precio-mexico)); pharmacy chains sell the medication online and run weight-control consultations in their consultorios (Benavides, above).
   - Elsewhere: Argentina's first nationally produced semaglutide ([El Cronista](https://www.cronista.com/brand-strategy/laboratorio-elea-lanza-la-primera-semaglutida-de-produccion-nacional-y-democratiza-el-acceso-al-tratamiento/)); Wegovy reached Chile in 2026 ([CNN Chile](https://www.cnnchile.com/servicios/las-nuevas-terapias-para-la-obesidad-el-desafio-sanitario-que-proyecta-14-millones-de-afectados-para-2030/)); in Colombia more than 60% of adults live with overweight or obesity and only four in ten are formally diagnosed ([Cambio, October 2026](https://cambiocolombia.com/salud-y-bienestar/articulo/2026/10/obesidad-en-colombia-entre-el-estigma-el-subdiagnostico-y-un-tratamiento-que-va-mas-alla-de-la-dieta)).
2. **The follow-up these programs run is thin exactly where the page points.**
   - **Weight-only check-ins.** The page: "Scale weight shows how much a patient lost. It does not show how much of that loss was fat and how much was lean mass." Brazil's 2026 obesity drug-treatment guideline weighs body composition and fat distribution beyond BMI and says BMI alone fails to assess either ([InfoMoney](https://www.infomoney.com.br/saude/obesidade-entidade-atualiza-diretriz-com-indicacao-inedita-de-canetas-emagrecedoras/); [IntraMed](https://www.intramed.net/content/diretriz-abeso-2026-o-novo-paradigma-no-tratamento-farmacologico-da-obesidade)); an international consensus summarized for Brazilian clinicians recommends monitoring body composition during GLP-1 therapy ([Nutritotal](https://nutritotal.com.br/pro/material/consenso-internacional-sobre-nutricao-e-terapia-com-glp-1/amp/); primary text not read). Brazilian clinics measure body composition on in-clinic devices ([Estado de Minas, February 2026](https://www.em.com.br/mundo-corporativo/2026/02/7352855-uso-de-bioimpedancia-muda-forma-de-acompanhar-emagrecimento.html)); between visits a remote program has weight and little else.
   - **Programs are expected to be structured.** Colombian expert consensus (Keralty) ties drug treatment to a formal integrated care program with follow-up monthly to quarterly (above). Telemedicine programs sell monthly or quarterly follow-up (Morsch, Sabin Clinic, Clivi). A structured check-in is where a scan sits.
   - **Remote and unregulated channels worry authorities.** Brazil restricted compounding (semaglutide compounding prohibited; tirzepatide compounding under tighter control; seven compounding pharmacies interdicted in 2026 inspections, [Canaltech](https://canaltech.com.br/saude/anvisa-cria-regras-eproibe-versoes-manipuladas-da-semaglutida-usada-no-ozempic/); [ANVISA, April 2026](https://www.gov.br/anvisa/pt-br/assuntos/noticias-anvisa/2026/anvisa-anuncia-novas-medidas-de-combate-a-irregularidades-na-importacao-e-manipulacao-de-canetas-emagrecedoras/DOC20260406WA0014..pdf)) and set new prescribing and dispensing rules for GLP-1 agonists ([CFF, 2026-01-16](https://site.cff.org.br/noticia/Noticias-gerais/16/01/2026/anvisa-estabelece-novas-regras-para-prescricao-e-dispensacao-de-medicamentos-agonistas-de-glp-1)); Mexican authorities warned about illegal tirzepatide products ([Merca2.0](https://www.merca20.com/?p=12558613)); PAHO issued an alert on GLP-1 misuse in the Americas ([PAHO, 2026-02-27](https://www.paho.org/sites/default/files/2026/02/2026-feb-27-phe-alerta-agonistas-glp-1-es.pdf)). Programs that want a better record of each follow-up than a typed weight have a reason to look now. Context only: never in copy (Rules).
3. **FitXpress covers this as the live page describes it.**
   - Mechanism (page): web and mobile SDKs, including supported iOS and Android integrations, embed guided capture in the program's app; a baseline at intake after the program's consent flow, then repeat scans on the program's check-in schedule; Real-Time Pose Validation gives pose and framing guidance for the front and side photos; recommended setup is SDK with API. Each scan returns a timestamped record through the API; the program links scan identifiers to its patient records in date order.
   - Outputs (page): 80+ body measurements (waist, hip, chest, thigh, calf); fat and lean mass estimates beside weight, with the care team deciding whether further assessment is needed; a Smart Scales weight estimate that cross-checks the entered weight against review thresholds the program sets; BMI and BMR calculated; 3D Body Progress and 3D Goal Visualization on the Pro plan. Clinic methods stay wherever the protocol requires them.
   - Pilot (page): a selected patient cohort, a comparable cohort on the usual check-in flow, an observation period agreed before start; measures: scan completion at each scheduled check-in, data completeness and usefulness for care-team review, care-team review time per record, patient use of progress views, continued program participation against the comparable cohort.
   - Proof without names (`proof-points.md`): one weight-management platform ran 34,000 scans in 2025 (no country attached); 112,100 scans in 2025 across all 3DLOOK customers; "3DLOOK has worked with 100+ clients", the page adding "since 2016, including weight management programs". Capture screens exist in Portuguese and Spanish (Vadim 2026-11-19; replies only).
   - **Limits.** No Latin American client, no nameable weight-management client. Lean mass is not a measurement of muscle (page FAQ); body composition values are estimates from internal validation that is not peer-reviewed (page). Data is hosted on AWS in the US (`compliance.md`), and body data may be sensitive data under local privacy law: never in cold copy, replies go to legal@3dlook.me. The medical-device assessment rests on UK MDR and EU MDR only, which is why Katya's cold copy carries no medical-device status (Open question 1). Prism and Size Stream Health target the same buyers (`competitors.md`): this campaign leads with two-photo remote capture inside the program's own app, the care-team record and white-label data ownership, never with accuracy.

## What earlier campaigns teach this one

- **`2026-10-05-latam-health-weightloss`** (128 sent): 5 replies, none interested: three questions (a CEO asked for the studies behind the technology; a head of commercial asked how it works; one asked whether Katya is Brazilian), one referral (a head of commercial named the head of product), one courtesy greeting. Here: validation questions are answered on reply with the repeatability sentence and the NDA route; referral asks stay (PPL-2); franchise head offices are the buyers; Vidalink's pen-benefit line holds in full, and Vidalink returns only with clinical follow-up inside the benefit (Open question 3).
- **`2026-10-19-latam-everlab-similar`** (48 sent): 2 replies on file, one decline. **`2026-11-19-latam-connected-fitness`** (189 sent): 1 referral by 2026-11-30. **`2026-11-05-latam-insurance-underwriting`** (126 sent): replies not exported yet. Katya's Latin American lists are accepted often and answered rarely (HYP-5); volume and route-in people matter more than a new angle.
- **Vadim's process for `katya`** (2026-11-19): his checkpoints are the hypothesis and the messages; people from Apollo first by titles, Hlib's Sales Navigator pull added; the people list goes through validation and QC without a stop.
- **Vadim, 2026-11-18:** Message 1 explains the pain, how FitXpress fixes it and what the buyer gets, never only "two photos".

## Target buyer persona

**Who buys:** the owner of the GLP-1 program and of the patient app it runs in. At small and mid-size providers (A, D, F) that is the founder, CEO or general manager, the medical director, and the head of product or digital. At pharmacy groups that prescribe or run a weight program (B) it is the head of the group's consultorio or telemedicine service, the group head of pharmacy or health services, and the head of digital or product for the weight program. At obesity and bariatric centers (C) it is the medical director or coordinator of the obesity center, the head of nutrition and the director of clinical operations. At health plans, insurers and corporate-health platforms (E) it is the head of the obesity or chronic-care program, the head of population health, health management or preventive medicine, the medical director and the head of digital health. At large groups only program owners and group-level roles buy (rule below).

**Who routes (PPL-1, PPL-4):** every IN account gets at least one person below C-level where the export has one: the clinical operations lead, the nutrition coordinator or lead dietitian, the coaching or care-team lead, the obesity physician who leads the program, the head of pharmacy or consultorio services. Practitioner and clinical-program titles gave most of the positive replies in the pooled data (PPL-4). At large groups the route-in is the program owner or a group-level clinical lead, never a branch lead.

- **Why these titles, not others:** the decision is "a new step in our patients' check-ins", which the program owner and the clinical lead make together; prescribing-side review belongs to the prescribing lead or the consultorio service head. Partnerships and business development replied most often of any function (PPL-3) and carry the vendor and platform conversations in D and E.
- **What they care about:** what the care team has at each remote check-in; patients staying in the program past the first months; time clinicians and nutritionists spend per review; a consistent, dated record of each check-in; patient-facing progress inside their own brand; no hardware to ship or install.
- **Likely objections and the honest answer:**
  - "We already weigh patients / they send a scale photo / we measure body composition in the clinic." It stays. The scan adds body measurements and fat and lean mass estimates at the remote check-ins between clinic visits, in the program's app (page comparison table). Never suggest their method is wrong.
  - "Is this muscle?" No: lean mass includes organs, bone and water along with muscle, and FitXpress does not measure muscle or muscle loss (page FAQ). Replies only.
  - "Does it replace the clinic check?" No (page FAQ): clinic methods stay wherever the protocol requires them.
  - "Can it confirm BMI for prescribing?" The care team compares the Smart Scales estimate with the entered weight against thresholds the program sets; prescription decisions stay with the prescriber (page FAQ). FitXpress does not determine eligibility (`compliance.md` §10).
  - "Accuracy? Studies?" On reply only: the repeatability sentence (`accuracy-formulations.md` §1.2) and the page's note that figures come from internal validation, with methodology under NDA. Validation participants were from the US and Europe.
  - "Portuguese or Spanish? Where is the data? Local privacy law?" Replies only: capture screens exist in Portuguese and Spanish; data and legal questions from `compliance.md` §10 and legal@3dlook.me.
  - "Price?" The call. Plans and request volumes are on the pricing page.
- **CTO, head of engineering, head of technology:** `technical-integration`, at most two per company, never the only person at an account (engineering 1/90, PPL-3).
- **C-level at groups over about 500 staff (CEO, CFO, COO of a hospital, lab, health-plan or pharmacy group):** `referral`, never P1 for title alone (PPL-1).
- **Contracted prescribers on a telehealth platform** (profiles that name the platform as one of several engagements): `referral`, after the account's buyers, at most five per company.
- **Large groups: at most 30 people each (raised from 15 by Vadim 2026-12-15), program owners and group-level roles only** (the EU twin's rule, Vadim 2026-12-14; Open question 4). A large group is a private healthcare, diagnostics, health-plan, occupational-health or pharmacy group with five or more hospitals, clinics, labs, health centers, consultorios or pharmacies, where the weight program is one service among many: Dasa, Fleury, Grupo Sabin, Rede D'Or, Einstein, Hapvida, larger Unimed cooperatives, Sura, Keralty/Colsanitas, Auna, Swiss Medical, OSDE, every B pharmacy chain and every similar group (step 2 marks them `large_group=yes`). At these groups only two kinds of people PASS: (a) owners of the group's weight, obesity or GLP-1 program, including the physician, nutritionist or coach who leads it (at Grupo Sabin, the Sabin Clinic team); (b) group-level roles: group CMO or medical director, group clinical operations, group product, digital, digital health, telemedicine or consultorio services, group population health or preventive medicine, group partnerships or business development, group C-level as `referral`, at most two engineering leads as `technical-integration`. Every role tied to one country business, region, hospital, clinic, lab, ward, consultorio, store or site FAILs, whatever the title says (unit medical director, unit coordinator, store pharmacist, consultorio doctor, regional or country manager included), unless the profile shows the person owns the group's weight program. Rank the PASS people: (a) first, then group clinical roles, then product and digital, then partnerships, then `technical-integration`, then `referral`. The first 15 stay PASS; the rest become WEAK with the reason "large-group cap 15". Every row of one group carries the same company name. `scripts/outbound_pack.py` enforces only `cap_per_group: 50`, so the coordinator recounts each large group before `promote` and `build-import`.
- **Franchise networks:** head-office people are buyers; unit owners and unit staff are `referral`, at most 5 per network, routed to the head office's program owner.
- **Compliance, risk, regulatory affairs and legal titles:** not pulled. One the export brings at an A or B account is `referral`, routed to the program owner or prescribing lead.
- **Not the buyer:** marketing, brand, content, social and PR; CRM, retention, lifecycle and growth marketing (PPL-3 0/44, HYP-6); performance marketing; sales reps and account executives below head level; customer service; non-clinical operations and facilities (PPL-3 0/55); finance below the CFO; HR and benefits buyers at employer clients; legal, privacy and data-protection counsel; engineers below lead; pharmacists, doctors and nurses in stores, consultorios, units or wards with no program role; investors and board members.

### Target buyer persona: Sales Navigator pull for step 3

**Pull by title filter inside the approved company list, never by company alone.** Geography: people located in Katya's countries; a person located elsewhere at an IN company is checked against the other registries and stays on `katya` only when the company's product decisions are in her market. Order (as in 2026-11-19): Apollo first by these titles on every IN account; Hlib's Sales Navigator title pull is added when it arrives. Only people `katya` has never messaged. Portuguese and Spanish titles exist for the pull only; copy is English.

```titles
Chief Executive Officer
Founder
Co-Founder
Fundador
Fundadora
Cofundador
Cofundadora
Sócio-Fundador
Sócia-Fundadora
Managing Director
General Manager
Country Manager
Diretor Geral
Diretora Geral
Director General
Directora General
Gerente General
Chief Medical Officer
Medical Director
Diretor Médico
Diretora Médica
Director Médico
Directora Médica
Coordenador Médico
Coordenadora Médica
Coordinador Médico
Coordinadora Médica
Chief Clinical Officer
Clinical Director
Diretor Clínico
Diretora Clínica
Director Clínico
Directora Clínica
Head of Clinical Operations
Director of Clinical Operations
Gerente de Operações Clínicas
Gerente de Operaciones Clínicas
Head of Care
Head of Patient Care
Care Coordination Manager
Gerente de Coordenação do Cuidado
Gerente de Gestão do Cuidado
Coordenador do Cuidado
Coordenadora do Cuidado
Gerente de Coordinación de Cuidados
Coordinador de Cuidados
Coordinadora de Cuidados
Lead Physician
Head of Obesity
Coordenador de Obesidade
Coordenadora de Obesidade
Coordinador de Obesidad
Coordinadora de Obesidad
Head of Weight Management
Head of Metabolic Health
Head of Nutrition
Lead Dietitian
Coordenador de Nutrição
Coordenadora de Nutrição
Gerente de Nutrição
Coordinador de Nutrición
Coordinadora de Nutrición
Jefe de Nutrición
Jefa de Nutrición
Head of Coaching
Head of Health Coaching
Head of Patient Experience
Chief Product Officer
Head of Product
VP Product
Product Director
Product Lead
Head de Produto
Diretor de Produto
Diretora de Produto
Gerente de Produto
Director de Producto
Directora de Producto
Gerente de Producto
Chief Digital Officer
Head of Digital
Head of Digital Health
Head of Telemedicine
Diretor de Saúde Digital
Diretora de Saúde Digital
Director de Salud Digital
Directora de Salud Digital
Gerente de Telemedicina
Coordenador de Telemedicina
Coordenadora de Telemedicina
Diretor de Inovação
Diretora de Inovação
Director de Innovación
Directora de Innovación
Gerente de Gestão de Saúde
Gerente de Saúde Populacional
Gerente de Promoção da Saúde
Gerente de Medicina Preventiva
Superintendente Médico
Superintendente Médica
Superintendente de Saúde
Gerente Médico
Gerente Médica
Coordenador de Linha de Cuidado
Coordenadora de Linha de Cuidado
Director de Salud Poblacional
Directora de Salud Poblacional
Gerente de Programas de Salud
Jefe de Medicina Preventiva
Jefa de Medicina Preventiva
Head of Pharmacy
Gerente de Serviços Farmacêuticos
Director de Servicios Farmacéuticos
Directora de Servicios Farmacéuticos
Chief Operating Officer
Head of Partnerships
Partnerships Director
Head of Business Development
Head de Parcerias
Gerente de Parcerias
Diretor de Novos Negócios
Diretora de Novos Negócios
Director de Alianzas
Directora de Alianzas
Gerente de Alianzas
Director de Desarrollo de Negocios
Directora de Desarrollo de Negocios
Chief Technology Officer
Head of Engineering
Diretor de Tecnologia
Diretora de Tecnologia
Director de Tecnología
Directora de Tecnología
```

**`cap_per_group: 50`** (default for every campaign; only Vadim changes it; the only cap the code reads). **Large groups: 30** (Vadim 2026-12-15, was 15), held by the large-group rule above. **Franchise units: 5 per network**, as `referral`. Other long accounts stay under 50: past 50 the validator ranks by lane (program owners, clinical leads and pharmacy or consultorio leads first) and Vadim decides. A title filter cannot see unit level: at large groups and franchises the pull returns unit leads, and step 4 applies the rules above. Store-level pharmacy titles (farmacêutico responsável técnico, químico farmacéutico de local, regente) are not pulled.

## Message angle: lanes and account facts

Every person gets exactly one lane. Lane notes are instructions to the writer; none of their sentences goes into a message.

**The angle, for every lane (a target; each writer finds new words for each person):** how this company follows patients between clinic visits today (weight the patient types or sends, a scale photo, a clinic device at some visits) and what a guided phone scan adds at each remote check-in inside the company's own app or web flow: what comes back, who reviews it and what the patient sees. Facts about the company come only from Account facts.

**Lanes:**
- **`program`** Target: the remote check-in the program already runs and the place a guided scan would take in it (intake baseline, scheduled check-ins, the progress view in the app). Founders, CEOs and general managers of small and mid-size providers, product and digital heads, heads of patient experience, health-plan program owners. Question targets: what the care team has at a remote check-in besides weight; where a scan would sit between intake and the scheduled check-ins; the progress views the app shows patients today; how the program would judge a new check-in step. Message 2 value: the pilot design in its parts (Rules), continued program participation counted against the comparable cohort and never promised.
- **`clinical`** Target: what physicians, nutritionists and coaches review at a remote check-in, and fat and lean mass estimates beside weight between clinic visits, with the team deciding whether further assessment is needed. CMOs, medical directors and coordinators, clinical operations, obesity physicians who lead a program, nutrition coordinators, heads of coaching and care. Question targets: how body composition change is followed between clinic visits; what a nutritionist or coach has in front of them at a remote check-in; when the protocol brings a patient in for an in-clinic assessment; how body measurements enter coaching conversations. Message 2 value: one dated record per check-in that physicians, nutritionists and coaches review, and the boundary line (Rules).
- **`pharmacy`** Target (B, and prescribing leads at A): the follow-up the group's own doctors or pharmacists run at a scheduled weight-control consultation or a repeat prescription, and what they have there: standardized front and side photos taken with pose and framing guidance, 80+ body measurements and fat and lean mass estimates beside weight, and a Smart Scales weight estimate the team compares with the entered weight against thresholds the group or program sets; the prescriber decides. Heads of consultorio or telemedicine services, group heads of pharmacy or health services, prescribing leads at A. Question targets: what a doctor has at a follow-up consultation besides the weight taken that day or typed at home; what the team sees between in-store visits; how consistent progress photos are from one follow-up to the next; who sets review thresholds. Message 2 value: the two integration options (the capture SDK alone, the group keeping the photos, or the full FitXpress record; `fx-online-pharmacy-bmi.md`, Vadim 2026-12-03) and the boundary line.
- **`partnership`** Target (D and E vendors, platforms, health plans and pharmacy groups that serve many clinics, members or employers): one integration their client programs could switch on under their own brand. Question targets: how client programs or partner clinics request new check-in features; what members or partner clinics ask for beyond weight; how add-on features are packaged for partners. Message 2 value: web and mobile SDKs and the API, one record per scan back to the platform under each client's brand, the pilot design for one client cohort, the boundary line.
- **`technical-integration`** Target: integration and vendor review, technical tone. Question targets: how a new SDK step enters the intake flow; how a structured record reaches the patient record; how a new data processor is reviewed. Message 2 value: SDK with API as the recommended setup (pose and framing validation runs in the SDK's capture layer), photo handling and random identifiers in `compliance.md` forms; documents through legal@3dlook.me.
- **`referral`** Target: what the scan is and why it matters for this company's program, then one question about the person's own work. Message 2 value: a line that continues their question, the call offer with the calendar link, and an easy out pointing to one of five targets: the owner of the weight-loss program; the clinical lead for remote follow-up; the head of consultorio, pharmacy or prescribing services; whoever reviews new patient-app vendors; the partnerships owner. Pick the target that fits the person; the same target may repeat at one company (Vadim 2026-11-20).

**Question discipline at one company.** Each person's question is built from their own title and fits that person. Pains, questions, value points, easy-out targets and wording may repeat at one company when they fit each person (Vadim 2026-11-20).

### Account facts

Sources: step 2 (2026-12-14, "s2") and a 2026-12-15 re-check (curl, 15 searches). Company facts come only from here; each Never is a hard stop. Pre-2026 or undated facts describe how the company works, never news. Every account, never: company figures, owners, deals, partners, device makers, the in-clinic measuring method (one MSG-4 sentence where marked), accreditations, societies, regulators, press, other prospects, colleagues. Auna's Mexico and Colombia heads and Keralty Mexico: no other country's facts.

- **Hapvida NotreDame Intermedica:** preventive-medicine obesity groups (nutrition, psychology, endocrinology), national elective teleconsultation; weak, undated sources (search 2026-12-15). Use: those lines; else the lane's generic opener. Never: program names, member numbers, complaints.
- **Amil:** Programa de Emagrecimento since June 2016: multidisciplinary team, individual plan, in person and by teleconsultation (dol.com.br/dino/700747, 2022-03-04); Total Care chronic-care network with telemedicine. Use: the program as how Amil works. Never: patient counts, 2026 sale talks.
- **Auna / Clinica Delgado:** Lima endocrinology and metabolism center: obesity care, in-clinic body-composition evaluation, teleconsults; app booking with endocrinologists and nutritionists (auna.org/pe/sedes/centro-endocrinologia-y-metabolismo, 2026-12-15). Use: Peru people (MSG-4). Never: this center to the Mexico or Colombia heads; Clinica Delgado as its site.
- **Hospital Israelita Albert Einstein:** obesity center (endocrinology, nutrition, psychology, physiotherapy, surgery); online nutritional reeducation via its telemedicine (einstein.br/n/en/services/telemedicine/nutritional-reeducation; search 2026-12-15, site 403). Use: online nutrition consults between visits. Never: any insurer program.
- **Hospital Alemao Oswaldo Cruz:** Specialized Center for Obesity and Diabetes: both in one center, medication and surgical care (s2; site 403). Use: the center and its two tracks. Never: the center head, "first in Latin America".
- **RedSalud:** Programa de Obesidad: evaluation, action plan, a multidisciplinary team before, during and after treatment (undated press, semanariolocal.cl/?p=5731); a group telemedicine service. Use: the program as standing practice. Never: public-payer bundles, prevalence figures.
- **Clinica Alemana:** Vivir Liviano (clinicaalemana.cl/programas/vivir-liviano, 2026-12-15): a seven-discipline team, a medical and a surgical track, teleconsultations. Use: Vivir Liviano's two tracks. Never: BMI cut-offs, medication (not on page).
- **Hospital Italiano de Buenos Aires:** PROSAHI, a group, interdisciplinary obesity program, 20+ years old in 2015 (intramed.net/content/obesidad-otra-mirada, 2015-02-25); Terra Nova innovation unit. Use: PROSAHI as long-running. Never: its current format. Axel Beskow only: co-wrote "Tratamiento de la obesidad" (hospital journal, 2025-04; unread), light mention.
- **Keralty / Colsanitas:** no member program confirmed; its own guidance ties obesity medication to a formal program with scheduled follow-up (2023); its bariatric standard covers post-op follow-up (Jan 2026) (repositorio.unisanitas.edu.co). Use: follow-up between visits as its standards frame it. Never: drug names, the EPS intervention. Keralty Mexico: no specific hook, use the lane's generic opener.
- **RD Saude:** Vitat Cuida, own brand (vitat.com.br/vitat-cuida/sobrepeso, 2026-12-15): 4-month nutritionist journey in the Vitat app: 3 online consultations, chat, progress view; optional home scale. Use: the app check-ins. Never: the home scale (overlap), medication, discounts, compounded medicines.
- **Clinica Santa Maria:** kept by Vadim 2026-12-15 although its parent group changed owner (closed about 2026-12-03). Programa de Sobrepeso y Obesidad, led by a diabetologist (s2, undated). Use: the program and how patients are followed between its visits; no dated hook, so the lane's generic opener is fine. Never: the sale, the parent, the buyers, any ownership change.
- **Hospital Aleman:** bariatric and metabolic surgery unit with a nutritionist; endoscopic options; pre- and post-procedure nutrition follow-up (s2, search extracts). Use: nutrition follow-up after a procedure; no dated hook. Never: the like-named hospitals in Brazil and Chile.
- **Rede D'Or Sao Luiz:** obesity care runs per hospital (e.g. Brasil Maua's obesity center), endocrinologist-led, multidisciplinary; a patient app (rededorsaoluiz.com.br/doencas/obesidade, 2026-12-15). Use: group digital health, primary care, the app. Never: the in-clinic exam the page lists, insurer ventures.
- **Bradesco Saude:** Meu Doutor - Obesidade, launched October 2023: clinical and surgical care, a pathway reviewed as each member's condition changes (cqcs.com.br, 2023-10-31; status now open); a member app. Use: the program (2023). Never: its hospital partner, entry criteria, the group's life insurer.
- **Clinica Anglo Americana:** balloon program with nutritionist-monitored diet phases and psychological support; a bariatric unit (clinicaangloamericana.pe, 2022-06-20). Use: nutrition follow-up after the balloon. Never: the balloon brand, its app or scale (overlap); Luciano Poggi, the page's author, to colleagues.
- **Fundacion Valle del Lili:** endocrinology treats obesity; nutrition follows patients, with in-clinic body-composition measurement (valledellili.org/servicios, 2026-12-15). Use: nutrition follow-up between visits (MSG-4). Never: its 2020 obesity teleconsultation study as current.
- **Unimed Curitiba:** Viva Leve (unimedcuritiba.com.br handout, Feb 2023): multidisciplinary weight program, about 10 weekly online group meetings, portal content; no medication. Use: online group sessions, as of 2023. Never: medication, other Unimeds.
- **Avena:** nutrition software and patient app; new GLP-1 log: patients record dose, protein goal and side effects daily, seen in the clinician's record (avena.io, 2026-12-15). Use: body composition beside that log. Never: dose or protein tied to the scan, device imports, prices, counts, team locations.
- **Clinica del Occidente:** new Clinica de la Obesidad in Bogota (lanotaeconomica.com.co, 2026-11-29): one team of gastroenterology, nutrition, psychology, sports medicine; follow-up from three months to a year. Use: the new unit and that follow-up. Never: the press, quotes, figures.
- **Grupo Sabin (Sabin Clinic):** Sabin Clinic, launched late November 2026: a digital "clinic in the cloud", metabolic health first: telemedicine, multiprofessional follow-up, monitoring, medication when indicated; 3-month cycles. Launch headline: what the scale does not tell (metropoles.com/conteudo-especial/sabin-clinic, 2026-12-01). Use: the launch, that idea in English. Never: investment figures, before-and-after.
- **Hospital Vozandes:** Clinica de la Obesidad y Metabolismo (hospitalvozandes.com, 2023-07-31): procedures, then continuous follow-up, emotional support, rehabilitation; nutritionists before and after. Use: follow-up after the procedure. Never: fees, medication (none seen).
- **Obesity Health:** "GLP-1 OH Online" (obesityhealth.com.mx/glp1ohonline, 2026-12-15): online assessment, nutrition and psychology group sessions, home delivery, a follow-up app. Use: the program and its app. Never: drug names, its supply partner, raffles.
- **Telemedicina Morsch:** GLP-1 service (telemedicinamorsch.com.br, 2026-12-15): online evaluation, monthly chat or video follow-up, nutritionist and psychologist on the platform; web only. Use: the monthly online follow-up. Never: renewal or dose decisions, prices.
- **Althera:** 100% online clinic (althera.com.br, 2026-12-15): online assessment, then periodic follow-up in the Althera app with progress monitoring. Use: the app's progress monitoring. Never: dose adjustments, partner pharmacies, the medical director.
- **Mettabolic:** Santiago clinic: obesity and metabolic control, telemedicine follow-up (page 2026-04-01), in-clinic body-composition tests (mettabolic.cl). Use: telemedicine follow-up between visits (MSG-4). Never: accreditations, its prescription-renewal service, aesthetics.
- **NuClinic:** nutriology clinic: obesity as chronic disease; medical evaluation, medication chosen per patient, bariatric referral with follow-up; telemedicine; in-clinic body-composition tests (nuclinic.cl/perder-peso, 2026-12-15). Use: follow-up between telemedicine and clinic visits (MSG-4). Never: medication choice or response.
- **Obesity Control Center:** Tijuana: five years of post-op care via its app, online support groups and an on-call team; a 3-month online Metabolic Nutrition Program with video check-ins at weeks 6 and 12 (obesitycontrolcenter.com, 2026-12-15). Use: those check-ins or the five-year follow-up. Never: where patients come from, counts, before-and-after.
- **Unimed Guarulhos:** Programa Obesidade in Viver Bem preventive medicine since August 2024: five disciplines; in person at its head office since July 2025 (unimed.coop.br, search 2026-12-15). Use: the program, running since 2024. Never: its weight totals, other Unimeds.

## Outreach language

English, every country (Katya's Latin America default: decided by Vadim for 2026-11-05, kept in 2026-11-19; Open question 2). US spelling in our own text (program, center, organization, anonymized; `terminology-guardrails.md` §1.11). Readers are Brazilian, Mexican and Spanish-speaking physicians, nutritionists, product heads and founders reading in a second language: short sentences, one idea each, plain words, no idioms. Portuguese or Spanish words appear only as proper names (the company, its program, its app). A reply in Portuguese or Spanish is answered by Katya or handed to Vadim.

## Rules for steps 3-5

- **Sender and format.** Kateryna, English only. Connection request with no note. `message_max_chars: 900/700`: Message 1 up to 900 characters, Message 2 up to 700, links included. Both are ceilings; a message ends when the pain, the fix and the question are in. `Kateryna` alone on the last line; first names only.
- **Message 1, in this order (Vadim 2026-11-18).** A line that could only be written to this company (from Account facts). The pain, about the method, never about the company's patients, clinicians or app. How FitXpress fixes it, as a mechanism, and what the company gets. One question. No call ask, no link, no price.
- **The pain (topics; the writer picks one per person and finds the words).** Weight-only follow-up between clinic visits: a scale shows how much was lost; it does not show how much of the loss was fat and how much lean mass. A body composition baseline taken in the clinic that remote check-ins cannot follow without another visit. Weight the patient types or sends at a remote check-in. Progress photos or scale photos with no measurement and no standard pose. Progress the patient cannot see in dated form. For `pharmacy`: the follow-up the group's doctors or pharmacists run at a weight-control consultation or a repeat prescription, built on a weight taken that day or typed at home and photos that differ in pose, framing and distance from one follow-up to the next. Never say or imply that patients lie, cheat, misreport or quit; never criticize the company's clinicians, prescribers, app or clinics; never cite a regulator, payer, public system, medical society, consumer agency, court or press story.
- **The fix: mechanism and what they get (topics; vary per person).** Every Message 1 carries at least two mechanism items: a guided two-photo scan in the program's own app at intake and at each scheduled check-in; 80+ body measurements (waist, hip, chest, thigh, calf); fat and lean mass estimates beside weight; one timestamped record per scan through the API, linked by the program to the patient record; the care team (physicians, nutritionists, coaches) reviewing the dated check-ins; dated progress the patient sees in the program's app. Writers then add from: pose and framing guidance during capture; a Smart Scales weight estimate cross-checked against the program's own thresholds (`pharmacy` and `clinical` only); 3D Body Progress and 3D Goal Visualization on the Pro plan; web and mobile SDKs with supported iOS and Android integrations; no scanning hardware. What the company gets, one topic per person in its own terms: body composition between clinic visits without hardware; structured data for care-team review; progress views under its own brand; the record in its own patient files. A single clause naming only the input ("two photos") never passes.
- **"Check-in" means a scheduled remote check-in or follow-up** in the program, never a clinic visit itself.
- **The clinic method stays (MSG-4).** Where the company measures body composition in the clinic, the message says once what the phone scan adds between visits, in the page's terms: clinic methods stay wherever the protocol requires them. Never name a device, a maker or a measuring method, and never suggest the clinic method is wrong or should go.
- **Lean mass, precisely.** "Fat and lean mass estimates" or "body composition estimates" only. Never muscle, muscle loss, muscle preservation or sarcopenia; never imply the scan shows whether treatment protects muscle; never say GLP-1 medication causes lean mass loss. The page's lean-mass figure stays out of every message.
- **No decision support.** The scan never decides, supports or documents a decision on prescribing, eligibility, dosing, coverage, reimbursement, benefit access or continuation. The Smart Scales cross-check is described only as the care team comparing the estimate with the entered weight against thresholds the program sets, with the decision staying with the prescriber or care team. Never say or imply that a scan meets, counts as or replaces any regulator's, medical society's, payer's or health plan's requirement. No question routes body data to employers, HR or health-plan analytics.
- **Medication wording.** "GLP-1", "GLP-1 program" and "weight-loss medication" only. No drug, brand, molecule or manufacturer name, no trial name, no word about compounded or locally produced versions, prices or patents. Person-first: "people living with obesity", never "obese patients".
- **Countries.** Never mention a prospect's country regulator, law or public system; never mention one country to a prospect in another; never compare markets.
- **Message 2.** A value line that continues Message 1's question. In `program` and `partnership`, the pilot design in its parts (next rule); in other lanes, the lane's Message 2 value. Then the boundary line, then the page URL https://3dlook.ai/fitxpress/for-glp-1-programs/ as plain text with a sentence around it that differs each time, then the call offer with https://meetings.hubspot.com/kateryna-boichuk as plain text, last before `Kateryna`. Referral included. No call length or minutes. Up to 700 characters.
- **The pilot design in its parts, one goal, inside the 700 cap.** At most two short sentences, about 250 characters, naming four parts from the page. Who: a selected patient cohort, scanning at intake and at the scheduled check-ins. Against what: a comparable cohort that keeps the usual check-in flow, over an observation period agreed before the start. What is counted: two or three of scan completion at each check-in, data completeness and usefulness for care-team review, care-team review time per record, patient use of progress views, continued program participation against the comparable cohort; in `program`, continued participation is always one of them (the HYP-6 test). The decision: the agreed measures are reviewed together and the next deployment scope set from them. The pilot measures the effect: no message claims or implies that scanning raises participation, engagement or results. Never call it a trial, never imply it is free.
- **Continued participation: a marked test of HYP-6.** It appears only as a pilot measure in Message 2, against a comparison cohort. Never in Message 1, never as the pain, never as a promise, never as a statistic. The words retention and churn are banned.
- **Numbers only from this list.** "two photos" or "2 photos"; "80+ body measurements"; speed only as "under 45 seconds from the photos to structured results", as its own sentence where speed is the point; repeatability only as "For most evaluated measurements, repeated scans showed typical scan-to-scan differences of less than 1 cm.", at most once per pair, in `clinical` and `technical-integration`; "3DLOOK has worked with 100+ clients since 2016, including weight management programs."; "112,100 scans in 2025 across all 3DLOOK customers" as its own sentence; "One weight-management platform ran 34,000 scans in 2025." with no country, region or language attached, never to a `yazen_market=yes` company. No accuracy percentage, error figure or weight-estimate figure; no lean-mass, market, prescription, price, coverage or medication figures; no integration time; no figures about the prospect (patients, clinics, stores, revenue, downloads, members).
- **Prices.** No currency amount, plan or tier price in any message. "No integration fee" may appear once per pair, in Message 2 only (page). The Pro plan may be named only as where 3D Body Progress sits. A price question goes to the call.
- **Boundary line: exactly one per pair, in Message 2, never in Message 1, every lane, verbatim:** "FitXpress supports remote progress tracking and clinician review; treatment decisions remain with the care team." (the page's sentence under its outputs, with "It" replaced by "FitXpress"). No medical-device status in cold copy (Katya's Latin America default, Open question 1); no data-protection law of any country; nothing on hosting, transfers, encryption standards, health-data classification, HIPAA, SOC 2 or FDA. `technical-integration` may add, as their own sentences, that photos are deleted after processing or retained for up to 30 days under the customer's policy with blurring and face obfuscation, and that each scan uses a randomly generated identifier. Replies use `compliance.md` §10 and legal@3dlook.me.
- **Data handling.** The program chooses which scans to compare and which views patients and the care team see; each scan comes back as a record the program owns and links to its own patient file. Never write or imply that FitXpress or 3DLOOK tracks, monitors or follows patients.
- **Out of cold copy:** anti-fraud live human validation (iOS and Android SDK only; replies only), real-time voice guidance (native apps in testing, `roadmap.md`), clothing detection, capture-screen languages (exist; Katya answers if asked), any 2027 feature.
- **Proof without names.** No 3DLOOK client is named, and nothing implies that any company on this list, or any competitor of theirs, uses FitXpress. The 34,000 line never carries a country, a region or "Latin American".
- **Vidalink (re-opened only if step 2 finds clinical follow-up inside the benefit; Vadim 2026-12-14, Open question 3).** The 2026-10-05 line holds in full: no Vidalink message mentions the benefit's name (Peso Saudável), weight-loss pens, GLP-1, prescriptions, their validation, the audit, the balance or anyone's access to a benefit. The Medication wording rule does not apply to Vidalink: no medication word of any kind, "weight-loss medication" included. Copy to Vidalink speaks only about follow-up in its weight program: the scheduled check-ins with physicians or nutritionists and what a guided scan adds there. No body data routed to employers or HR.
- **Several people at one company.** Name the company in every Message 1. Never mention colleagues, other teams, a sister brand or a conversation that did not happen. Pains, questions, value points, easy outs and whole sentences may repeat between colleagues when they fit each person (Vadim 2026-11-20). Identical Message 2 sentences at two different companies stay a hard gate check.
- **Never name one prospect in another prospect's copy.** A company's own brand and app may be named in its own copy.
- **Only new people.** Nobody `katya` has messaged before is in this campaign. At re-opened companies, copy never refers to earlier messages to the company or its people.
- **Owners, deals and figures.** Never mention funding, investors, owners, parents, acquisitions, mergers, revenue, patient numbers, clinic or store counts or ratings, for any company.
- **No body promises.** No appearance, shape or weight-loss promise, no before-and-after, no "results".
- **Former employers** may be named unless they are an account in this campaign, a competitor, a device maker, a pharma company or a banned term.
- **The use-case file is background.** Its hero line ("prove program ROI"), its "Smart Scales detects self-reported weight mismatch" line and its KPI list are not copy.
- **Word traps.** Never "objective" about our data (standardized, timestamped, structured, repeatable); no em or en dash; no "plus" as a connector; no "so" introducing a benefit; no corrective "X, not Y"; none of the hard-bans card words.
- **Writer notes and card instructions are not copy.** Lane notes, targets and rule sentences are never pasted; the quoted lines in these Rules are the only verbatim copy.
- **Message 1 gate.** Every message 1 carries at least one product specific from `proof-points.md` and one line that could only have been written to that company; each pair of messages cites at least one number. The gate recognizes "two photos", "2 photos", "body measurements", "body composition", "lean mass", "fat mass", "3D progress", "API" and "SDK" as product specifics, and "80+ body measurements", "2 photos", "two photos", "under 45" and "112,100 scans" as numbers. Referral people included.

## Anti-cases (where it does NOT work)

- **Customers with a contract:** Yazen, UK Meds, Healthyr, Erakulis, Zing Coach, Verv and the Mobile Tailor accounts (registry `existing_customer_excluded`), and any HubSpot closed-won account. None is in Latin America; never targeted, never named.
- **Deal targets:** any company bought, merged or under an announced sale since about December 2025 is OUT and never mentioned; acquirers stay in. Step 2 checks every row (first: Farmacias Benavides and a reported purchase by Farmacias del Ahorro).
- **Pharma manufacturers, their affiliates and their patient programs** (Novo Nordisk, Lilly, EMS, Germed, Biomm, Hypera, Eurofarma, Medix, Elea and every other maker): out; partner or clinical-trial conversation. **CROs and trial sites:** `fx-clinical-trials`.
- **Compounding pharmacies (farmácias de manipulação, farmacias magistrales) and any clinic, program or seller whose site sells or promotes compounded, "manipulated" or unregistered GLP-1 products,** grey-market and "research peptide" sellers, and any site without a named responsible physician or a licensed pharmacy (`compounded=yes` is OUT).
- **Pharmacies that only dispense:** chains that fill GLP-1 prescriptions written elsewhere, with no own or group prescribing and no follow-up program, whatever their size.
- **Store, consultorio, unit, clinic and ward roles at large groups:** FAIL under the large-group rule (Target buyer persona). **Franchise unit people** beyond 5 per network.
- **Doctor marketplaces, booking and e-prescription platforms with no program of their own** (Doctoralia and Docplanner brands, prescription platforms).
- **Single-doctor practices, single-site clinics with no digital channel.**
- **Public hospitals, public health services and social-security institutions** (procurement cycle); private hospital groups' obesity centers stay in C. Colombian EPS and Chilean Isapres are private companies and stay in E when they run their own program.
- **Any program or app that already ships a phone-camera body scan or has announced a scanning partner:** held for Vadim as competitive displacement. In-clinic devices are overlap, not displacement.
- **Makers, distributors and kiosk operators of scales, body-composition devices and imaging** (N2B Brasil included).
- **Nutrition and coaching programs with no medication arm,** gym chains (2026-11-19 territory) and longevity memberships (2026-10-19 territory), unless step 2 finds a GLP-1 program of their own.
- **Insurers in an underwriting role** (2026-11-05 territory); only obesity programs run by health plans and insurers with a care team are in E.
- **Employee-assistance, mental-health, tele-diagnostic and pharmacogenetic services** from 2026-10-05, unless step 2 finds an obesity program.
- **Programs for children or adolescents, pregnancy and postnatal programs.**
- **Route to other profiles:** US-headquartered companies with Latin American arms are `nick`'s (one company, one profile); Nutrium (Portugal) is `olena`'s; Bupa-owned entities (Care Plus, Isapre Cruz Blanca and similar) are a route check: the row stays on `katya` where product decisions sit in Latin America.
- **People and product decisions outside Katya's countries;** Central America, the Caribbean, Israel and the Gulf are not in this brief.
- **Warm threads:** Inc Beauty and Sensorial question threads (2026-10-05) go to the reply kit, never a cold re-invite. People who declined or replied before stay out as people.

## Vadim's standing decisions (already applied above)

1. **No headcount floor** (2026-09-29); the revenue floor is replaced by the evidence floor in Sub-segment (Open question 5).
2. **`cap_per_group: 50` for every campaign, no waves** (2026-09-29): one closely.io import file. Large groups at most 30 (Vadim 2026-12-15; was 15 from the EU twin).
3. **A lane for every relevant function at an IN company** (2026-09-29); FAIL only for the wrong company, people who left, identity collisions and duplicates, along with this campaign's location and function rules.
4. **Former employers may be named; live 3DLOOK pages may be linked as they are** (2026-09-29), within the Rules' limits.
5. **No 3DLOOK client is named;** 112,100 scans as 3DLOOK-wide scale (2026-09-29); "3DLOOK has worked with 100+ clients" (2026-09-30).
6. **Message 1 asks, Message 2 calls,** every lane, referral included (2026-10-07).
7. **Katya's Latin America defaults** (2026-10-05, 10-19, 11-05, 11-19): English cold copy; never a prospect's regulator or law; never one country to a prospect in another; no medical-device status in cold copy; `Kateryna` alone on the last line; calendar link in every Message 2.
8. **Companies without a contract may be re-contacted,** listed with their history; only customers with a contract stay out (2026-11-17).
9. **Message 1 explains the pain, the mechanism and what the buyer gets** (2026-11-18).
10. **Only new people for `katya`** (2026-11-19); repeats at one company allowed when they fit (2026-11-20).
11. **Plain links, no UTM, in messages** (2026-12-07).
12. **For the same page in Europe** (2026-12-14, applied here): no currency figure, "No integration fee" at most once in Message 2; `900/700`; the page link in every Message 2; the page's lean-mass figure out of copy; pharmacies IN only with own or group prescribing or a follow-up program.

## Validation criteria (Step 2 will check)

- **List size, one gate.** At least 40 companies verified IN → proceed to step 3. Fewer than 40 → stop and report to Vadim with `companies.csv`. Target 60-90 IN from about 140 candidates, across at least five sub-segments and five countries. Do not pad with single sites, marketplaces, compounding or grey-market sellers, device makers or nutrition programs without medication.
- **Each IN row shows:** HQ and product decisions in Katya's countries; the three-part size floor with its evidence; a live GLP-1 or medical weight-loss program with follow-up beyond the first prescription (URL); not a customer; not a deal target since about December 2025; no phone-camera scan; `compounded=no`; not routed to another profile; `large_group`, `franchise` and `yazen_market` marked. A B row also shows own or group prescribing, or its own weight program with follow-up (`b_basis`, with the URL).
- **Row schema:** `company_name, website, linkedin_url, hq_country, hq_city, employees, revenue_estimate, fit_score_1_to_5, fit_reason, source_url, notes`, with `notes` carrying every Feature screen key. `hq_country` is the country (Brazil, Mexico, Colombia ...), never "Latin America" or "LatAm". Names keep sister companies apart (Bradesco Saúde, never a bare "Bradesco"; Cruz Verde Chile and Cruz Verde Colombia as two rows).
- **Fit scores:** 5 = own GLP-1 program with own app or portal and a care team running repeat check-ins; 4 = online prescriber, pharmacy group with consultorio or telemedicine follow-up, or an obesity center with remote follow-up; 3 = companion app without prescribing, health-plan or corporate program, aesthetic, nutrology or longevity chain with a structured program, or the size floor without $2M+ evidence.
- **Routing:** `validate-companies --campaign 2026-12-14-latam-glp1-programs --profile katya --write-routed` exits 0, and every "maps to no profile" warning is resolved in `companies.md`.
- **Registry and CRM:** `outbound-registry.py check --profile katya`, with `--waive-companies` only for the re-opens Vadim approves; HubSpot checked for closed-won (out) and open deals (shown with stage and owner).
- **People reachable:** each IN account has a program owner, clinical lead or pharmacy or consultorio lead in Apollo or Sales Navigator; at least 250 people reach PASS across 40+ companies. Only people `katya` has never messaged count.
- **Relevant case:** the anonymized 34,000-scan weight-management line and the page's "including weight management programs". No Latin American reference; if a discovery call asks for one, that gap goes back to Vadim.
- **Large groups and franchises:** step 2 lists every `large_group=yes` and `franchise=franchisor` row in `companies.md`, so that step 4 applies the caps.
- **Hypothesis gate:** after Vadim approves, the coordinator runs `hypothesis-gate --campaign 2026-12-14-latam-glp1-programs --stamp` before the list is built.

## Success metrics for this campaign

Baselines are `katya`'s own (`learnings.md` HYP-2); HYP-1 says a new angle alone does not promise more; HYP-5 says her Latin American lists accept most and reply least. Denominators are Closely's invite and acceptance counters, never import rows.

| Metric | Target | Floor | Basis |
|---|---|---|---|
| IN companies | 60-90 | 40 | step-2 gate |
| Invites sent | 330-500 | 250 | about 5-6 per IN company; cap 50, large groups 30, franchise units 5 |
| Acceptance (accepted / invites) | ≥ 37.0% (about 150 of 400) | 25% | `katya` 94/254; her LatAm lists 56/127 and 28/47 |
| Replied / accepted | ≥ 9.6% (about 14 replies on 150 accepted) | 5% | `katya` 9/94; LatAm 5/56 |
| Positive replies | ≥ 5 (stretch 8) | 2 | `katya` 5/94 = 5.3% predicts about 8 at 150 accepted; HYP-5 argues for the lower number |
| Qualified leads | ≥ 2 discovery calls at different accounts | 1 | |
| Per sub-segment and country read | replied/accepted and positive/accepted for A-F and for Brazil, Mexico and the rest, each with its denominator | | HYP-4: no segment choice from past rates; C is `[watch]` at 3/87 positive |
| HYP-6 test | `program` lane: replies after Message 2 over `program` Message 2s sent; ≥ 1 per 25 keeps the pilot-measure framing; 0 of 25+ adds it to HYP-6; under 25 sent, no read | | Message 2 replied/sent 8/192 = 4.2% in pipeline v2 (MSG-1) |
| Language signal | two or more replies saying English was the obstacle is reported to Vadim | | Open question 2 |

## Learnings applied

- HYP-1: no target above `katya`'s baseline on the strength of the new page or the broader list.
- HYP-2: baseline for sender `katya` is accepted 94/254 (37.0%), replied 9/94 (9.6%), positive 5/94 (5.3%); every target above comes from it.
- HYP-5: a Latin American list accepts most and replies least (accepted 56/127 and 28/47, replied 5/56): the list is sized for volume (330-500 invites), every account gets a route-in below C-level, and the positive target sits below what the baseline predicts.
- HYP-4: sub-segments were not chosen or dropped on past reply rates (GLP-1 telehealth 72/576, online pharmacy 19/123, clinical obesity care 8/87 overlap); clinical obesity care stays at its share and is read separately as `[watch]`.
- HYP-6 (departure, marked test): no `weight-management`, `retention` or `virtual-care` lane; the `program` lane is built on the page's check-in workflow. Continued program participation appears only as a pilot measure in Message 2 against a comparison cohort, read on `program` replies after Message 2.
- HYP-7: before import, the coordinator confirms Katya's profile shows 3DLOOK as current employer, a headline that names a buyer's problem and a photo; no GLP-1-specific rewrite is proposed.
- HYP-3: not applicable (Australia).
- PPL-1: every IN account gets a route-in below C-level (clinical operations, nutrition coordinator, coaching lead, obesity physician, consultorio or pharmacy services lead); C-level at groups over about 500 staff is `referral`, never P1 for title alone.
- PPL-2: non-buyers in relevant functions at IN accounts are `referral` PASS with an easy out picked from five targets; 2026-10-05's one referral came from a head of commercial.
- PPL-3: no marketing, CRM, retention, growth or non-clinical operations; engineering only as `technical-integration`, at most two per company; partnerships and BD carry D and E.
- PPL-4: the titles block leads with the practitioner and clinical-program roles that gave most positive replies (nutrition coordinator, coaching lead, obesity physician, clinical operations), in English, Portuguese and Spanish forms.
- PPL-5 [watch]: no stale-contact filter; the Account facts round before step 5 re-checks that P1 people are in post.
- MSG-1: the strongest specifics (guided scan in their app, 80+ body measurements, fat and lean mass estimates, timestamped record) and a number go in Message 1.
- MSG-2 [watch]: the call ask stays in Message 2.
- MSG-3: `900/700`, a ceiling with room for pain, mechanism and outcome.
- MSG-4: central here: Brazilian and Mexican clinics often measure body composition in the clinic; the clinic method and the scale stay, answered once on the page's terms, never naming a device, maker or method.
- MSG-5 [watch]: the page URL in Message 2 is the forwardable item; the 2-pager stays in replies.
- MSG-6: compliance, language and platform questions are answered from `compliance.md` and Vadim's 2026-11-19 language note, never improvised.
- MSG-7: openers come from dated Account facts; no opener from a template that fits any provider.
- Departure from `icp-detail.md` §1/§2: the $2M+ revenue floor is replaced by an evidence floor that also accepts a named clinical team of five or more (Latin American LinkedIn under-reports clinic staff); retention, growth and member-engagement titles from §1 are not pulled (PPL-3, HYP-6). §1 names no Latin American geography; Katya's market and the 2026-10-05 precedent carry it.
- Departure from `icp-detail.md` §2: §2 is UK-priority BMI verification led through compliance. Sub-segment B here is pharmacy groups that prescribe through their own consultorio or telemedicine doctors or run a weight program with follow-up, approached through that follow-up, with no compliance or defensibility lead; compliance titles are not pulled.
- Departure from `icp-detail.md` §5: §5 is pre-qualification at bariatric and metabolic clinics. Sub-segment C reuses its clinic types for follow-up between visits; pre-qualification is not offered.
- Departure from `icp-detail.md` §4: §4 is wellness rewards and verification at $5M+ health plans and employers. Sub-segment E reuses its organization types for obesity programs run by health plans, insurers with care teams and corporate-health platforms, under the evidence floor, with no rewards or verification angle.

## Open questions for Vadim

1. **Boundary line.** **Recommendation:** Katya's Latin America default, no medical-device status in cold copy (the assessment covers UK MDR and EU MDR only); one verbatim line in every Message 2: "FitXpress supports remote progress tracking and clinician review; treatment decisions remain with the care team." Alternative: the page's two sentences together, as in the EU twin ("FitXpress is not a medical device." first), which needs `medical device` taken off `banned_terms`.
2. **Language.** **Recommendation:** English, as decided for 2026-11-05 and kept for 2026-11-19: gates, bans and approved wording exist only in English, and 2026-10-05's replies mostly came in English. Alternative: Portuguese for Brazil-located and Spanish for Spanish-speaking readers, which needs translated bans and a manual gate.
3. **Vidalink and the pen benefit.** Vidalink (16 people messaged on 2026-10-05) runs a corporate pen benefit that the 2026-10-05 QC put off limits (prescription validation, an audit, a balance, employer data). **Recommendation:** re-open Vidalink only if step 2 finds clinical follow-up inside that benefit (scheduled check-ins with physicians or nutritionists); copy may then speak only of follow-up in "the weight program in the Vidalink app", while the 2026-10-05 line holds in full: the benefit's name, weight-loss pens, GLP-1, prescriptions, their validation, the audit, the balance, anyone's access to a benefit and employer data stay out (the name stays in `banned_terms`). Alternative: keep the 2026-10-05 framing as well (an optional body record in the Vidalink app in general, no weight program), or leave Vidalink out.
4. **Large-group cap.** **Recommendation:** 15 people per large group, program owners and group-level roles only, as you set for the EU twin, applied to Dasa, Fleury, Grupo Sabin, Rede D'Or, Einstein, Hapvida, Unimed cooperatives, Sura, Keralty, Auna, Swiss Medical, OSDE and every B pharmacy chain; franchise unit owners at most 5 per network as `referral`; everyone else up to 50. Alternative: 10 for pharmacy chains, where most LinkedIn staff are store-level.
5. **Size floor.** **Recommendation:** the evidence floor (live program with follow-up, own channel or two sites, and 10+ LinkedIn staff or two sites or a published figure or a named team of five or more clinicians), the lowest bar that still filters single-doctor practices. Alternative: the EU twin's floor without the named-team clause, which cuts more Brazilian nutrology and obesity clinics.

**Defaults applied without a question (Vadim may overrule any):** compounding pharmacies and every program promoting compounded or unregistered GLP-1 are OUT; Mexican bariatric centers serving US patients stay on `katya` when the company sits in Mexico; the page link in every Message 2; the 34,000 line usable here with no country attached; the 2026-10-05 warm threads stay in the reply kit.

## Coordinator notes (outside every card)

- WebSearch calls in step 1: 18. Every market figure above is context for the hypothesis and is banned or excluded from copy by the Rules.
- Desk leads in Sub-segment are unverified except where a source is cited; step 2 verifies every row and finds the rest from the country queries. Spanish-speaking South America had few named programs in the desk pass; its 42 candidates are a target, not a list.
- The `### Account facts` placeholder is deliberate: a fresh round fills it before step 5, including the Vidalink line if Vidalink returns.
- The live page shows USD plan prices; copy never repeats them, and a price question goes to the call.

## Sources

- Live page, fetched 2026-12-14 (HTTP 200, no redirect): https://3dlook.ai/fitxpress/for-glp-1-programs/; capture of record `workspace/pages/for-glp-1-programs/published-live-2026-12-10.md`.
- Internal: `learnings.md` (2026-10-30), `CLAUDE.md`, `icp-detail.md` §1, §2, §4, §5, `fx-telehealth-weight-loss.md`, `fx-online-pharmacy-bmi.md`, `proof-points.md`, `accuracy-formulations.md` §1.2, `compliance.md` §9, §10, `competitors.md`, `roadmap.md`, `outbound-message2-template.md`; the hypotheses of `2026-12-14-eu-glp1-programs` (template), 2026-10-05, 10-19, 11-05 and 11-19 (`katya`); `responses-summary.md` of 2026-10-05, 10-19 and 11-19; `katya-registry.json`, `global-company-registry.json` and the other four registries (2026-12-14).
- Brazil market: [Olhar Digital, patent expiry](https://olhardigital.com.br/2026/03/20/medicina-e-saude/ozempic-sem-patente-brasil-aflito-por-genericos-novas-canetas-chegam-em-breve/) · [BBC via O Povo, first Brazilian pen](https://www.opovo.com.br/agencia/bbc/2026/05/30/amp/quando-a-ozivy-concorrente-do-ozempic-feita-no-brasil-deve-custar-e-quando-a-caneta-chegara-as-farmacias.html) · [Correio da Manhã, first generic](https://www.correiodamanha.com.br/especiais/saude/2026/08/311470-anvisa-aprova-primeiro-generico-de-semaglutida-no-brasil.html) · [IstoÉ Dinheiro](https://istoedinheiro.com.br/canetas-emagrecedoras-mercado-brasil-712026) · [Forbes Brasil, pharmacy revenue share](https://forbes.com.br/forbes-money/2026/10/canetas-emagrecedoras-ja-representam-11-da-receita-de-grandes-redes-de-farmacias-no-brasil/) · [Viva, prescriptions](https://viva.com.br/saude-e-bem-estar/prescricoes-de-canetas-emagrecedoras-crescem-mais-de-300-entre-2024-e-2025.html) · [Viva, health systems](https://viva.com.br/saude-e-bem-estar/canetas-de-glp-1-transformam-tratamento-da-obesidade-nos-sistemas-de-saude.html) · [Revista Apólice](https://revistaapolice.com.br/2026/05/canetas-emagrecedoras-pressionam-planos-de-saude/) · [Agência Gov, Conitec request](https://agenciagov.ebc.com.br/noticias/202609/ministerio-da-saude-protocola-na-conitec-pedido-de-analise-para-incorporacao-de-canetas-emagrecedoras-no-sus) · [Consumidor Moderno, Pague Menos](https://consumidormoderno.com.br/pague-menos-glp1-ia-experiencia-do-consumidor/)
- Brazil players: [NeoFeed, Sabin Clinic](https://neofeed.com.br/negocios/sabin-entra-na-disputa-das-canetas-emagrecedoras-com-nova-unidade/) · [NeoFeed, Dasa GLP-1 package](https://neofeed.com.br/negocios/a-dasa-quer-uma-dose-do-mercado-de-r-18-bilhoes-das-canetas-emagrecedoras/) · [Telemedicina Morsch](https://telemedicinamorsch.com.br/tratamento-com-caneta-emagrecedora)
- Brazil clinical and regulatory: [InfoMoney, 2026 guideline](https://www.infomoney.com.br/saude/obesidade-entidade-atualiza-diretriz-com-indicacao-inedita-de-canetas-emagrecedoras/) · [IntraMed](https://www.intramed.net/content/diretriz-abeso-2026-o-novo-paradigma-no-tratamento-farmacologico-da-obesidade) · [Nutritotal, international consensus](https://nutritotal.com.br/pro/material/consenso-internacional-sobre-nutricao-e-terapia-com-glp-1/amp/) · [Estado de Minas, in-clinic body composition](https://www.em.com.br/mundo-corporativo/2026/02/7352855-uso-de-bioimpedancia-muda-forma-de-acompanhar-emagrecimento.html) · [Canaltech, compounding](https://canaltech.com.br/saude/anvisa-cria-regras-eproibe-versoes-manipuladas-da-semaglutida-usada-no-ozempic/) · [ANVISA, April 2026 measures](https://www.gov.br/anvisa/pt-br/assuntos/noticias-anvisa/2026/anvisa-anuncia-novas-medidas-de-combate-a-irregularidades-na-importacao-e-manipulacao-de-canetas-emagrecedoras/DOC20260406WA0014..pdf) · [CFF, prescribing and dispensing rules](https://site.cff.org.br/noticia/Noticias-gerais/16/01/2026/anvisa-estabelece-novas-regras-para-prescricao-e-dispensacao-de-medicamentos-agonistas-de-glp-1)
- Mexico: [Expansión, Clivi and ENSANUT](https://expansion.mx/tecnologia/2026/02/12/salud-tecnologia-diabetes-reducen-costo) · [Expansión, oral semaglutide approval](https://expansion.mx/empresas/2026/08/17/mexico-aprueba-semaglutida-oral-novo-nordisk-wegovy) · [Expansión, biocomparables](https://expansion.mx/empresas/2026/11/17/medix-biocomparables-ozempic-precio-mexico) · [Expansión, pharmacy health services](https://expansion.mx/empresas/2026/01/15/farmacias-guadalajara-similares-o-del-ahorro-cual-ofrece-mas-servicios-de-salud) · [Benavides BenaMedic](https://www.benavides.com.mx/benamedic) · [Obesity Solutions](https://obesitysolutions.com.mx/en/sin-cirugia) · [Merca2.0, tirzepatide alert](https://www.merca20.com/?p=12558613)
- Region: [Repositorio Unisanitas, Keralty consensus](https://repositorio.unisanitas.edu.co/bitstreams/3189ccb7-cf1a-4015-ab59-438273ba7871/download) · [Cambio, Colombia](https://cambiocolombia.com/salud-y-bienestar/articulo/2026/10/obesidad-en-colombia-entre-el-estigma-el-subdiagnostico-y-un-tratamiento-que-va-mas-alla-de-la-dieta) · [CNN Chile](https://www.cnnchile.com/servicios/las-nuevas-terapias-para-la-obesidad-el-desafio-sanitario-que-proyecta-14-millones-de-afectados-para-2030/) · [El Cronista, Argentina](https://www.cronista.com/brand-strategy/laboratorio-elea-lanza-la-primera-semaglutida-de-produccion-nacional-y-democratiza-el-acceso-al-tratamiento/) · [PAHO alert, 2026-02-27](https://www.paho.org/sites/default/files/2026/02/2026-feb-27-phe-alerta-agonistas-glp-1-es.pdf)
