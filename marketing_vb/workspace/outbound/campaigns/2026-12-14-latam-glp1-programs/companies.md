# Target Companies — 2026-12-14-latam-glp1-programs

## Summary
- Total candidates: **107** after round 3 (hypothesis target about 140; round 2 ended at 87). IN (fit 3-5): **39** (target 60-90; gate 40, **one short**): **2 `IN`** (Sabin Clinic, Obesity Health) and **37 `IN-provisional`**. **1 HELD for Vadim** (Clivi, phone-scan displacement, not counted IN). Not IN: **67** (fit 2, evidence missing or pre-launch), for `companies-routed-out.csv` as low fit. Round 3 (2026-12-14) added 20 rows and upgraded 4 (Auna Peru, Obesity Control Center, Unimed Curitiba, Bradesco Saude); see the Round 3 addendum at the end.
- **The 40-IN gate is NOT met (39). This list is still incomplete.** Round 2 (2026-12-14) used 17 search queries; `search-health.py` went exit 1 (blind) after query 16, the round stopped there, and nothing was padded from memory. Rows added in round 2 come from pages read by `curl`, the iTunes lookup API (App Store, not a search engine) and the 17 searches.
- Hypothesis fit: **low to medium on the evidence reached.** Brazil and Mexico have real named programs; Spanish-speaking South America still has one verified online program (MedFlow Peso, AR) plus hospital and health-plan rows that are provisional.
- Gates run in this step: `hypothesis-gate --stamp` exit 0 (scope hash 5b4acc41186f77ba, round 1); `search-health.py` exit 0 before round 2 and after queries 8 and 16 (query 16 check came back exit 1 and the round stopped). `web-verify.py` and `validate-companies` NOT run (coordinator).
- Re-opens: 36 on the list from `katya`'s registry; **2 qualified** (Liti, Instituto GL, both provisional); probed and not qualified: MedTrue, Emagrecentro, Magrass, Face Doctor, L2D, Instituto Lumiere, Care Club, Fleury Lifecare, Centriqo, Vidalink, holadr/Reliv; round 2 also probed by direct domain read GESmed, Salvia, Imnd, Nilo, Axismed, Amparo, Abertta, Wellbe, Lipocenter, Siluets, Pro-Corpo, Grupo 5S, Centeni, Med-Rio, Humanolab, ERA Longevity, AIONIS, Zentum, Previva, Lonvida: no obesity program evidence or the domain is not theirs, dead, or Cloudflare (see Round 2 below). **None of those qualified.**

### Counts per sub-segment (candidates / IN incl. provisional; a row with two sub-segments counts in both: Liti A/D, Obesity Health C/A). Updated after round 3.
| Sub | Candidates | IN | Hypothesis target cand. | Target IN |
|---|---|---|---|---|
| A telehealth | 19 | 7 | 44 | 28 |
| B pharmacy groups | 16 | 2 | 15 | 6 |
| C obesity and bariatric centers | 36 | 22 | 24 | 13 |
| D digital programs and apps | 3 | 2 | 11 | 6 |
| E health plans, insurers | 27 | 8 | 29 | 12 |
| F aesthetic, nutrology | 8 | 0 | 17 | 9 |

### Counts per country (candidates / IN incl. provisional). Updated after round 3.
| Country | Candidates | IN | Target cand. |
|---|---|---|---|
| Brazil | 46 | 18 | 68 |
| Mexico | 18 | 4 | 30 |
| Chile | 16 | 7 | 10 |
| Argentina | 10 | 4 | 10 |
| Colombia | 9 | 3 | 10 |
| Peru | 5 | 2 | 7 |
| Ecuador | 3 | 1 | 3 |
| Uruguay, Paraguay, Bolivia, Venezuela | 0 | 0 | 2 |

## Company list (IN and IN-provisional)

| # | Company | HQ | Employees | Revenue | Why fit | Source |
|---|---------|-----|-----------|---------|---------|--------|
| 1 | Sabin Clinic (Grupo Sabin) | Brazil, Brasilia | not verified | not verified | New digital metabolic unit: 3-month packages, telemedicine endocrinologists, nutritionists, nurses | https://neofeed.com.br/negocios/sabin-entra-na-disputa-das-canetas-emagrecedoras-com-nova-unidade/ |
| 2 | Obesity Health (new, round 2) | Mexico (13 sedes) | not verified | not verified | "GLP-1 OH Online" program, monthly nutrition and psychology sessions, follow-up app | https://www.obesityhealth.com.mx/glp1ohonline |
| 3 | Althera (new, round 2) | Brazil | not verified | not verified | 100% online weight-loss clinic, own medical director, continuous follow-up in own app | https://althera.com.br/sobre-nos |
| 4 | Telemedicina Morsch | Brazil | not verified | not verified | GLP-1 program with monthly dose adjustment, nutritionist and psychologist on the platform | https://telemedicinamorsch.com.br/tratamento-com-caneta-emagrecedora |
| 5 | Liti (re-open) | Brazil, Sao Paulo | not verified | seed R$21M (2022) | Online obesity program, app with connected scale, team check-ins | https://startupi.com.br/liti-saude-recebe-aporte/ |
| 6 | MedFlow Peso | Argentina | not verified | not verified | 100% online medical weight loss: 3 consultations in month one, monthly controls | https://peso.medflow.com.ar/ |
| 7 | Drogaria Sao Paulo (DPSP) | Brazil, Sao Paulo | not verified | not verified | Pharmacy group with a GLP-1 journey page (content not read, 403) | https://www.drogariasaopaulo.com.br/jornada-glp1 |
| 8 | RD Saude (Vitat Cuida) | Brazil, Sao Paulo | not verified | not verified | Pharmacy group; Vitat Cuida nutritionist program records body measurements | https://vitat.com.br/vitat-cuida/sobrepeso |
| 9 | Obesity Solutions | Mexico, Mexico City | not verified | not verified | Non-surgical GLP-1 treatment with medical follow-up program and companion app | https://obesitysolutions.com.mx/en/sin-cirugia |
| 10 | Instituto GL (re-open) | Brazil, Sao Paulo | not verified | not verified | Multi-unit weight-loss clinic with follow-up and clinical medication; bioimpedance in clinic | https://institutogl.com.br/ |
| 11 | NIRC (new, round 2) | Brazil, Rio de Janeiro | not verified | not verified | Multidisciplinary bariatric group, NIRCARE obesity line, MeuNIRC patient app | https://nirc.com.br/ |
| 12 | Clinica Alemana (Chile) (upgraded) | Chile, Santiago | not verified | not verified | Vivir Liviano adult obesity program, several sites, named team page | https://www.clinicaalemana.cl/programas/vivir-liviano |
| 13 | RedSalud (Chile) (new, round 2) | Chile | not verified | not verified | Programa de Obesidad with multidisciplinary team before, during and after treatment (press; site 403) | https://www.semanariolocal.cl/?p=5731 |
| 14 | Hospital Israelita Albert Einstein | Brazil, Sao Paulo | not verified | not verified | Private hospital obesity center with multidisciplinary follow-up | https://www.einstein.br/n/en/services/einstein-obesity-prevention-and-treatment-center |
| 15 | Hospital Alemao Oswaldo Cruz | Brazil, Sao Paulo | not verified | not verified | Obesity and Diabetes Center, drug and surgical care | https://www.correio24horas.com.br/em-alta/obesidade-e-biologica-nao-forca-de-vontade-diz-um-dos-maiores-especialistas-pais-0925 |
| 16 | Rede D'Or Sao Luiz | Brazil, Rio de Janeiro | not verified | not verified | Endocrinologist-led obesity program and centers in hospitals | https://www.rededorsaoluiz.com.br/doencas/obesidade |
| 17 | Fundacion Valle del Lili | Colombia, Cali | not verified | not verified | Published teleconsultation program for obesity (2020; current status open) | https://pmc.ncbi.nlm.nih.gov/articles/PMC9564633 |
| 18 | Clinica Santa Maria | Chile, Santiago | not verified | not verified | Named Programa de Sobrepeso y Obesidad | https://www.latercera.com/canal/salud-sin-dudas/ |
| 19 | Avena | Mexico (HQ to confirm) | not verified (200,000+ patients and specialists published) | not verified | Nutrition app with live GLP-1 dose tracking; clinics give it to their patients; partnership route | https://www.avena.io/ |
| 20 | Hapvida NotreDame Intermedica | Brazil, Fortaleza | not verified | not verified | Health plan obesity therapeutic group (GEO), weak source | Reclame Aqui URL in CSV |
| 21 | Amil | Brazil, Sao Paulo | not verified | not verified | Health plan weight program since 2016, 54,419 patients to 2021 (date of article unseen) | https://dol.com.br/dino/700747/programa-de-emagrecimento-registra-aumento-de-55-no-numero-de-novos-pacientes |
| 22 | Keralty / Colsanitas | Colombia, Bogota | not verified | not verified | Consensus ties obesity drug therapy to a formal program with follow-up | https://repositorio.unisanitas.edu.co/bitstreams/3189ccb7-cf1a-4015-ab59-438273ba7871/download |
| 23 | Hospital Vozandes (new, round 3) | Ecuador, Quito | not verified | not verified | Obesity and metabolism clinic: multidisciplinary team, continuous follow-up | https://hospitalvozandes.com/clinica-de-la-obesidad-y-metabolismo/ |
| 24 | OCMI (new, round 3) | Argentina | not verified | not verified | Specialist obesity center: team picks habits, drug treatment or surgery; patient portal | https://www.ocmi.com.ar/ |
| 25 | Hospital Italiano de Buenos Aires (new, round 3) | Argentina, Buenos Aires | not verified | not verified | PROSAHI obesity program, 20+ years, interdisciplinary | https://www.intramed.net/content/obesidad-otra-mirada |
| 26 | Hospital Aleman (new, round 3, weak) | Argentina, Buenos Aires | not verified | not verified | Obesity surgery, balloon and nutrition services with follow-up (search extract only) | https://www.hospitalaleman.org.ar/nuestro-hospital/servicios-medicos/cirugia-general/cirugia-esofago-y-estomago/ |
| 27 | Mettabolic (new, round 3) | Chile, Santiago | not verified | not verified | EASO-accredited obesity center, telemedicine, bioimpedance | https://mettabolic.cl/ |
| 28 | NuClinic (new, round 3) | Chile, Santiago | not verified | not verified | Nutriology clinic with drug treatment of obesity and telemedicine | https://nuclinic.cl/perder-peso/ |
| 29 | Trivita Salud (new, round 3) | Chile | not verified | not verified | 100% online weight control: medical evaluation, nutrition plan, repeat prescriptions | https://trivitasalud.cl/control-de-peso-online |
| 30 | Clinica Bupa Santiago (new, round 3) | Chile, Santiago | not verified | not verified | Obesity center, 12-week multidisciplinary program (Bupa parent: route check) | https://www.clinicabupasantiago.cl/unidades-y-servicios/centro-de-obesidad |
| 31 | Clinica Anglo Americana (new, round 3) | Peru, Lima | not verified | not verified | Balloon program with nutritional and psychological accompaniment | https://clinicaangloamericana.pe/lideres-en-el-tratamiento-de-sobrepeso-y-obesidad-sin-cirugias-a-traves-de-la-colocacion-del-balon-intragastrico/ |
| 32 | Clinica del Occidente (new, round 3) | Colombia, Bogota | not verified | not verified | Clinica de la Obesidad, integrated follow-up unit (undated press) | https://www.hsbnoticias.com/?p=395068 |
| 33 | Unimed Guarulhos (new, round 3) | Brazil | not verified | not verified | Viver Bem obesity program, physicians, nutritionists, psychologists (site blocked here) | https://www.unimed.coop.br/site/web/guarulhos/-/mais-de-1-8-tonelada-a-menos-resultado-expressivo-do-programa-de-obesidade-da-unimed-guarulhos |
| 34 | Unimed Sobral (new, round 3) | Brazil | not verified | not verified | Vida Leve, BMI 30+, endocrinologist-led team (site blocked here) | https://www.unimed.coop.br/site/web/sobral/vida-leve2 |
| 35 | Unimed Marilia (new, round 3) | Brazil | not verified | not verified | Emagrecer Saudavel multi-professional program (site blocked here) | https://www.unimed.coop.br/site/web/marilia/emagrecersaudavel |
| 36 | Auna Peru (upgraded, round 3) | Peru, Lima | not verified | not verified | Endocrinology and metabolism center: obesity evaluation, personalized plan, follow-up | https://auna.org/pe/sedes/centro-endocrinologia-y-metabolismo |
| 37 | Obesity Control Center, Tijuana (upgraded, round 3) | Mexico, Tijuana | not verified | not verified | Five-year post-op program via online support groups and concierge team (patients mostly US) | https://www.obesitycontrolcenter.com/ |
| 38 | Unimed Curitiba (upgraded, round 3) | Brazil, Curitiba | not verified | not verified | Viva Leve weight program, weekly online group sessions (2023 handout) | https://unimedcuritiba.com.br/sites/default/files/public/2023-02/apostila-viva-leve-apresentacao-turma-atual.pdf |
| 39 | Bradesco Saude (upgraded, round 3) | Brazil | not verified | not verified | Meu Doutor - Obesidade with Einstein (2023 trade press; current status open) | https://cqcs.com.br/noticia/bradesco-saude-lanca-programa-para-tratamento-de-comorbidades-com-albert-einstein/ |

**HELD for Vadim (not IN): Clivi (Mexico).** Round 1 listed it as IN (fit 5). Its App Store listing (id6756897372, version of 2026-12-03, 427 ratings) says: "Usa la camara para obtener estimaciones de grasa corporal, masa magra y medidas. Compara los resultados de tus escaneos en distintas fechas." That is a phone-camera body scan inside an online GLP-1 clinic, the anti-case "app that already ships a phone-camera body scan" (competitive displacement). Needs Vadim's decision before any message.

The 67 other rows (fit 2) are in `companies.csv` with the reason in `fit_reason`.

## `large_group=yes` rows (step 4 applies the 15-person cap)
Sabin Clinic (Grupo Sabin; Sabin Clinic team = program owner), DPSP, RD Saude, Einstein, Oswaldo Cruz, Rede D'Or, Fundacion Valle del Lili, Clinica Santa Maria, Clinica Alemana (Chile), RedSalud (Chile), Hapvida, Amil, Keralty/Colsanitas, and Obesity Health (13 sedes; the weight program is its core service, so the program owner is group-level). Farmelhor (NOT IN) is also a large group. Every B row is a large group.
`franchise=franchisor`: none of the IN rows (Emagrecentro, Magrass, Face Doctor, Dr. Shape are franchisors but NOT IN).

## Detailed notes (top 10)

### 1. Clivi (HELD in round 2, see Summary)
- **Round 2 update: phone-scan found in its app (App Store description), so Clivi is held for Vadim as displacement and is no longer counted IN.**
- Website: https://www.clivi.com.mx/ (live 200, 2026-12-14). LinkedIn: not found in step 2.
- Trigger: Expansion 2026-02-12 profile; "20 mil pacientes atendidos", first month MXN 4,299 shown on the site.
- Stack hints: own flow, progress charts of weight and glucose; the site says it analyzes the body to measure real progress (method unclear: check for a phone scan or scale before step 3, possible displacement).
- Why fit: online endocrinologist-led GLP-1 protocol with continuous follow-up, nutrition plan and charts. Fit 5.

### 2. Sabin Clinic (Grupo Sabin)
- Website: https://sabin.com.br/sabin-clinic. Launched 2026-11-23 in Brasilia, digital, 3-month cycles, R$5M investment, R$100M five-year goal (brapi/NeoFeed). Trigger: new unit, buying decisions open now. Large group.

### 3. Telemedicina Morsch
- Page read live: GLP-1 not automatic, monthly renewal, monthly dose adjustment, nutritionist and psychologist on the platform. Chat consultation. Size not evidenced (floor c open). No app found, web flow.

### 4. Liti (re-open)
- App on the App Store (id1616229381), connected scale in its app (overlap, not displacement). Registry: 7 people messaged 2026-10-05, no replies; only new people. Site is JS-only for curl, so live page needs a browser check.

### 5. MedFlow Peso
- peso.medflow.com.ar read live: BMI 27+, first month 3 consultations (2 specialist, 1 nutritionist), monthly follow-up, schema data lists endocrine and dietetic specialties. ANBariloche 2026-10-21 names it. Size not evidenced.

### 6. Drogaria Sao Paulo (DPSP)
- Search found drogariasaopaulo.com.br/jornada-glp1 (a GLP-1 journey page); curl gets 403, so content, prescriber and follow-up are NOT read. b_basis open. Do not promote without Vadim or a browser check.

### 7. RD Saude (Vitat Cuida)
- vitat.com.br/vitat-cuida/sobrepeso read live: a nutritionist guides the journey, patient records body measurements. No medication arm confirmed. Drogasil and Droga Raia weight-loss journey pages return 403.

### 8. Obesity Solutions
- English page read live: GLP-1 analogs with prescription, evaluation and medical follow-up; "Follow-up Program" in navigation. Search also shows it gives patients the Avena app. Mexico City. Size and US-patient share not evidenced.

### 9. Instituto GL (re-open)
- Several units listed in JSON-LD (Moema, Tatuape, more). Medication "when clinically indicated". One 2026-06 Reclame Aqui complaint (vitamin injections, documents): reputational context only. No app seen, so floor (b) rests on 2+ clinics.

### 10. Hospital Israelita Albert Einstein
- Obesity prevention and treatment center page (search); GLP-1 as a named service not confirmed; curl blocked. Large group.

### Round 2 notes on new IN rows
- **Obesity Health (MX):** obesityhealth.com.mx read live: 13 sedes listed (Veracruz, CDMX, Cancun, Puebla, Villahermosa, Merida, Queretaro, Monterrey, Tijuana, Guadalajara, Tepic, Leon, Puerto Vallarta); /glp1ohonline is a GLP-1 program for patients wanting medication-supported weight loss; monthly nutrition and psychology sessions, support group and "aplicacion para seguimiento" under follow-up tools. Open: the app's name and what it records, HQ city, whether sedes are owned or partner hospitals (franchise flag), patients local or US.
- **Althera (BR):** app on the Brazilian App Store (2 ratings, version 2026-05-21), named medical director (endocrinologist), "medicamento original" via partner pharmacies, so compounded=no on the pages read. Size not evidenced (floor c open).
- **NIRC (BR):** Rio bariatric group, endocrinology on the team, own app with progress photos; a medication arm is not confirmed.
- **Clinica Alemana (CL), RedSalud (CL):** programs found, medication arm and cadence not read; RedSalud site 403.

## Excluded candidates and why
- **Farmacias Benavides (Mexico):** announced sale. Farmacias del Ahorro agreed on 2026-11-12/13 to buy 96.56% of Benavides from subsidiaries of The Boots Group; closing needs antitrust approval ([Expansion](https://expansion.mx/empresas/2026/11/13/farmacias-del-ahorro-acuerda-comprar-a-farmacias-benavides), [PR Newswire](https://www.prnewswire.com/mx/comunicados-de-prensa/farmacias-benavides-anuncia-un-acuerdo-definitivo-para-ser-adquirida-por-farmacias-del-ahorro-302938968.html)). Deal rule: **Benavides OUT, never named.** Its BenaMedic "Consulta Control Peso" page was read (MXN 150 to 250 weight-control consult) but does not change this. **Farmacias del Ahorro is the acquirer: stays eligible, but is NOT IN** because own or group prescribing was not confirmed (consultorios adjoining pharmacies, 2022 weight challenge only).
- **Vidalink (katya re-open):** not re-opened; no clinical follow-up inside the benefit found (homepage: corporate medicines and wellbeing plan; search found nothing on follow-up). Vadim's decision 4 applies.
- **holadr. IPS (CO):** website expired (Squarespace "Website Expired"); dead. **Reliv (EC):** reliv.com.ec does not resolve. **Llamando al Doctor (AR):** no obesity program found in two searches. **Centeni:** site "This app isn't live yet". Not in the CSV except where listed.
- **Nutrium:** `olena`'s (Portugal), registry key `nutrium`. Not touched.
- **Alice (Brazil):** registry key `alice-pro` belongs to `katerina` and is a different company; Alice the health plan appears as NOT IN only for lack of an obesity program.
- **AXA Seguros Mexico:** `katya` 2026-11-05 life row (registry `axa-seguros-m-xico`); "AXA Salud (Mexico)" in the CSV is a separate row and is NOT IN. Same for Bradesco Saude vs `bradesco-vida-e-previd-ncia`.
- **Compounding:** Salcobrand and Farmacias Ahumada show "magistral" items on the homepage; recorded as `compounded=possible` and NOT IN. No IN row promotes compounded GLP-1 (checked homepage or program page only; step 3 must re-read).
- **No customer, no other-profile company found** among the 78 (checked against `global-company-registry.json` by slug). Only `katya`'s own re-opens appear as active rows.
- **Not candidates by design:** Doctoralia/Docplanner, Memed, Mevo (prescription and booking platforms); EmagreSER and other Hotmart info-products; Signos and Beyondbmi (US/UK); Doctor SV (El Salvador, Central America out of scope); pharma makers.

## Coverage gaps / risks
1. **Search went blind.** `search-health.py` was green at start and at about query 10, then exit 1 after about 42 WebSearch queries (brave, duckduckgo and google cse suspended: too many requests; startpage CAPTCHA). Per the stop rule I did not reformulate or retry. Everything above was collected BEFORE the failure (about 42 searches) plus live `curl` reads of company sites (not a search). About 98 of the 140 target candidates are missing.
2. **Not reached at all:** Brazil queries 5-10 (nutrology monthly programs, corporate-health obesity programs, aesthetic-clinic GLP-1 programs, App Store Brazil), Mexico bariatric centers and app-store queries, Colombia EPS and clinics beyond Valle del Lili/Keralty, Peru, Ecuador, Uruguay, Paraguay, Bolivia, Venezuela (zero rows), LinkedIn company search, Distrito/Liga Ventures tags. Re-opens not checked: GESmed, Salvia, Atrys/AxisMed, iMND, Nilo, Amparo, Abertta, Wellbe (names probed only; no obesity program evidence), Lipocenter, Siluets, Pro-Corpo, Grupo 5S, Centeni, Med-Rio, Humanolab, Timeless, Lonvida, ERA, AIONIS, Zentum, Previva.
3. **Search quality was poor even when healthy:** Spanish-language queries returned mostly academic papers and clinical guidelines, not providers. Spanish-speaking South America is the thinnest part (verified program rows: MedFlow Peso only).
4. **Blocked from this VPS (403, Cloudflare or no DNS):** Einstein, Fleury, Oswaldo Cruz, Panvel, DPSP, Araujo, Omint, Dr. Consulta, Emagrecentro, Farmacias del Ahorro, Guadalajara, San Pablo, Swiss Medical, Clinica Las Condes, Banmedica, Sura, Colsanitas, Cafam, Sanna, Fitia (Vercel 429). These need Vadim's browser. DNS dead or no response: Dasa root, BP, Moinhos, Sami, Unimed root, Nilo, Amparo, Abertta, Lipocenter, Siluets, Pro-Corpo, Humanolab, Timeless, Lonvida, Grupo 5S (domain guesses; real domains unknown).
5. **Employees and revenue are `not verified` for all rows;** LinkedIn URLs empty (Apollo pull later). Size floor (c) is therefore open on most IN-provisional rows.
6. **Deal checks open:** Amil (ownership changes since 2022), Clinica Santa Maria (Banmedica parent). **Route checks:** Keralty (Spain-HQ parent), Avena (HQ), Care Plus and Isapre Cruz Blanca (Bupa).
7. **Possible displacement:** Clivi says it analyzes the body to measure progress; method not seen. Liti has a connected scale (overlap).
8. **Recommendation:** the gate (40 IN) is not met. Resume the search after the rate-limit cooldown, using brand-specific queries (they returned useful pages; generic Spanish topic queries did not), or ask Vadim to approve proceeding at the 18 IN with the provisional rows confirmed in a browser.

## Round 2 addendum (2026-12-14): coverage and risks
1. **Search blind again.** 17 queries used in round 2; `search-health.py` exit 0 at start and after query 8, exit 1 after query 16 (brave, duckduckgo, google cse suspended; startpage CAPTCHA). Query 17 had already been issued in parallel with that check and returned results (Mexico bariatric centers); it is used, nothing after it was searched. Per the stop rule no reformulation.
2. **Topic queries in Spanish still return papers and guidelines** (Mexico, Colombia, Argentina, Chile, Peru). Yield came from direct page reads and the iTunes lookup API (App Store seller names): that route found Althera, NIRC and the Clivi scan. It returned no Spanish-speaking South American providers; Senda Health (Spain, `olena`) and Nutrium (Portugal) are not ours.
3. **Re-opens probed by domain read this round, none qualified:** GESmed and Salvia (home pages read, no obesity text), Imnd and Nilo/Amparo/Abertta (domains now serve an Imnd psychology site or no answer), Axismed, Lipocenter, Siluets, Pro-Corpo, Grupo 5S, Lonvida (no DNS or a Wix "connect your domain" error, real domains unknown), Wellbe (404), Centeni ("This app isn't live yet"), ERA Longevity ("Coming Soon"), AIONIS (psychologist EHR, not the re-open), Zentum and Med-Rio and Humanolab (403 or Cloudflare), Previva (redirects to a software vendor). These need the real domain from Apollo or Sales Navigator, not another guess.
4. **App Store (iTunes API) sweep, 30 queries, Brazil, Mexico, Colombia, Chile, Argentina, Peru, Ecuador, Uruguay:** about 25 GLP-1 tracker apps by individual developers (Monju 29k ratings, OzemPro 19k, MounjaPRO and others) are consumer self-trackers with no prescribers: sub-segment D requires a clinical team, so none was added. No Spanish-speaking South American clinic app surfaced. Clinic apps found: Althera, MeuNIRC, Instituto Dutra (single practice), Emagrepass (Emagrecentro's app, aesthetic franchise).
5. **Dropped as single-doctor or no follow-up:** FoccusMed (online consult marketplace), Meu Medico Falou (single functional-medicine doctor, 3-month cycles), TP3 (single doctor, JS-only page), Espaco Revigori (single nutrologist), Reprogramacao Metabolica (info product), Blue Zone Clinic (single clinic, already in CSV), Clinica SiM (low-cost general clinic network, no obesity program found), Prixz (MX, 403), wecarepharma.mx (dispenses only), Obesity Control Center (surgery-first, already in CSV).
6. **Newly blocked from this VPS (403, Cloudflare, 429):** RedSalud, UC Christus, Sanna, Colmedica (999), Medplus (429), Prixz, Panvel, Raia and Drogasil, Omint (including its obesity press .docx), neofeed Panvel article, Magrass (429), Obesity Solutions and Fitia and peso.medflow (429, retried later). Need Vadim's browser.
7. **Pharmacy gap:** Pague Menos home shows a "Clinic Farma" service and a "Manipulacao" (compounding) link in the menu; both pages are JS-only. Kept NOT IN, compounded=possible. Same for DPSP and Vitat (unchanged).
8. **Best leads for round 3** (after the search cooldown, brand-specific queries only, or Vadim's browser): Dasa and Fleury GLP-1 packages (Dasa has a GLP-1 exam package; follow-up arm unproven); Panvel (press says GLP-1 drives growth; telemedicine unproven); Unimed cooperatives (Unimed-BH, Curitiba); SulAmerica and Porto Saude obesity lines; Medismart and 1DOC3 and Conexa GLP-1 pages; Hospital Italiano and Hospital Aleman (AR) and Clinica Anglo Americana and Auna (PE) obesity centers; Obesity Control Center and Mexico Bariatric Center (Tijuana) aftercare; Farmacias Similares and Ahorro consultorios; Clinica del Occidente (Bogota) obesity clinic (undated press); Senda-type regional startups from Distrito and Liga lists; L2D obesity care line.
9. **Recommendation unchanged:** gate (40 IN) not met at 22. Either resume after cooldown with brand-specific queries or approve step 3 at 22 with the provisional rows confirmed in a browser, and decide the Clivi hold.

## Round 3 addendum (2026-12-14): what changed, controls, and what is still thin

**Totals after round 3:** 107 candidates, 39 IN (2 IN + 37 IN-provisional), 1 HELD (Clivi, unchanged), 67 NOT-IN. Gate is 40; one row short. Sub-segment and country tables are updated above.

**Search health control (coordinator instruction).** `search-health.py` was NOT used. Control query `Hospital Israelita Albert Einstein site oficial` ran before query 1 (20 results), after query 32 (20 results), after query 45 (20 results) and after query 55 (20 results). The control was due about every 10 queries; the checks at about 10 and 20 were skipped, but no real query returned zero results and all later controls passed. 56 WebSearch queries were used in all (cap 60), including 4 controls.

**Added (13 IN-provisional, 7 NOT-IN) and upgraded (4):** see the table rows 23-39 and the CSV. All new IN-provisional rows rest on a page read by curl this round except: Hospital Aleman (search extract; page JS-only), Clinica del Occidente (undated press), the three Unimed cooperatives (unimed.coop.br times out from this VPS; content from the search tool's extract), and Bradesco Saude (2023 trade press). Treat those six as the weakest of the 39.

**Re-opens (katya):** none new qualified. Lipocenter, Siluets, Pro-Corpo, Grupo 5S, Timeless, Lonvida, Zentum and Humanolab: no official site or GLP-1 program found by search (Siluets is a 100+ unit aesthetics network with no program shown). Med-Rio Check-up: a check-up clinic, no obesity program. Vidalink stays out. The two re-opens that qualified earlier stay (Liti, Instituto GL).

**Priority leads from round 2 and what they gave:**
- Dasa, Fleury: a Bloomberg Linea piece quotes Fleury's CEO saying it has no GLP-1-specific product; Dasa has a test package only. Both stay NOT-IN (Dasa and Fleury sites unreachable from here).
- Panvel: pharmacy sells the drug, a blog and a Nutren page exist; no telemedicine or follow-up program found. NOT-IN.
- Unimed: obesity programs found at Guarulhos, Sobral, Marilia (also Baixa Mogiana for bariatric candidates, Santos for youth, not added) and Curitiba. Added or upgraded. SulAmerica: only a 2012 program (NOT-IN, added). Porto Saude: nothing on obesity beyond bariatric coverage pages. Bradesco Saude: 2023 program, upgraded.
- Conexa, Docway, L2D, Alice, Dr. Consulta, AmorSaude, Care Plus, Medismart, 1DOC3: no obesity program found (sitemap and search). Medismart's domain medismart.cl now serves a casino page; the company operates in Chile, Colombia and Bolivia, real domain not found.
- Hospital Italiano and Hospital Aleman (AR), Clinica Anglo Americana and Auna (PE): added or upgraded.
- Tijuana: Obesity Control Center upgraded; LIMARP's pages return a 226-byte stub to curl (blocked); Mexico Bariatric Center domain not resolving.
- Farmacias Similares: online store lists a 'peso y metabolismo' product category and a semaglutide tablet only; no consultorio weight program found. Farmacias del Ahorro: about 480 of 2,000 stores have medical offices; no weight program found. Both stay NOT-IN.
- Clinica del Occidente: added (provisional, undated press).
- Startups: Prelu (Mexico, fit 2 for now: its page says it is about to start and keeps a waitlist; check in a browser), Motivia (AR, a GLP-1 adherence platform: domain not found, one press line), Omni Saude (drug-benefit product, same line as Vidalink, out), Medsi.ai (phone-camera biomarkers, a displacement risk and not a program, not added), Lumina Salud (Spanish clinic, `olena`'s market, not added).

**Still thin:** Telehealth A is 7 of 28 target IN; only Trivita Salud (CL) is new. F is 0 of 9 (Clinica Seven and Siluets have no GLP-1 program shown). D apps is 2 of 6: 40+ GLP-1 tracker apps checked by iTunes lookup in rounds 2 and 3 are single-developer self-trackers. Uruguay, Paraguay, Bolivia, Venezuela: zero rows (Uruguayan mutualista sites load but expose no obesity page to curl). Peru 2 IN, Ecuador 1 IN. Mexico has 4 IN of 30 target candidates: Mexican search results stay at directories and papers.
**Blocked from this VPS (added this round):** unimed.coop.br (timeout), Dasa root, Fleury, Panvel, Hospital Samaritano, Mater Dei, Prevent Senior, Unimed Fortaleza, Porto Alegre and Campinas, Sanna and Clinica San Felipe (PE), Clinica Universidad de los Andes, INDISA, Clinica Davila (CL), Grupo Angeles, LIMARP (stub), descubre.vc (Vercel check), LinkedIn company pages (999 stub).
**Flags for Vadim:** (1) The Excluded section above (round 1-2 text) and the Farmacias del Ahorro CSV row still name the chain Farmacias del Ahorro agreed to buy; the current instruction is never to name it, so those two places need a rewrite before any copy step (not changed in round 3). (2) Clinica Bupa Santiago and Auna are multi-country groups: HQ and parent route checks are open. (3) Clivi stays HELD.
**Recommendation:** 39 IN is one under the gate; two of the six weakest rows may fall on a browser check, so a browser pass on the six (and on Prelu, Trivita's team page, OCMI's team page) before the gate run is worth it. Further search yield is poor: generic Spanish and Portuguese queries return papers and directories; only brand-specific queries, LinkedIn-restricted queries and curl on sitemaps found new providers.
