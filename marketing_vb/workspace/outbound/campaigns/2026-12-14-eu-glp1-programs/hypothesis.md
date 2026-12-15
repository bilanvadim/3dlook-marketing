---
product: fitxpress
profile: olena
market: Continental Europe (EU, EEA, Switzerland; UK excluded)
created: 2026-12-14
status: approved
approved: 2026-12-14
amended: 2026-12-15
use_case: fx-telehealth-weight-loss
angle_source: https://3dlook.ai/fitxpress/for-glp-1-programs/
cap_per_group: 50
message_max_chars: 900/700
referral_call: yes
banned_terms: [Yazen, UK Meds, UK-Meds, Healthyr, Erakulis, Zing Coach, Verv, Safariland, Burlington, Jim's Formal Wear, Generation Tux, Tailoor, Redthread, Prism, Size Stream, Fit:match, Bodygram, Mirrorsize, Bodd, Spren, InBody, Tanita, Withings, seca, Omron, Evolt, Styku, Fit3D, Boditrax, Hims, ZAVA, Juniper, Eucalyptus, Oviva, Noom, Ozempic, Wegovy, Mounjaro, Zepbound, Saxenda, Rybelsus, Foundayo, semaglutide, tirzepatide, liraglutide, orforglipron, retatrutide, Novo Nordisk, Lilly, SURMOUNT, Verbraucherzentrale, Stiftung Warentest, ABDA, BfArM, G-BA, Swissmedic, TLV, Assurance Maladie, GPhC, MHRA, EMA, IGJ, DiGA, receptomat, test purchase, reimbursed, reimbursement, HIPAA, SOC 2, FDA, AWS, US-West, data residency, AI Act, CE mark, MDR, compliant, certified, certification, accredited, clinically validated, clinically proven, medical-grade, accuracy, accurate, 3.5%, mean absolute error, MAE, verify, verified, verification, eligibility, eligible, mismatch, fraud, fraudulent, fraudster, cheat, cheating, liar, lying, fake, faked, manipulate, manipulated, AI-generated, DEXA, DXA, BIA, bioimpedance, impedance, MRI, visceral, muscle, sarcopenia, retention, churn, obese, before and after, before-and-after, bikini, summer body, burn fat, fat loss, cellulite, anti-aging, cure, reversal, guarantee, guaranteed, ROI, free trial, trial, anonymous, not stored, no personal data, positioned as, selfie, selfies, funding, investor, investors, valuation, acquisition, acquired, merger, IPO, writer note, never a promise, not a promise, context only, generic figure, Circling back, Following up, Saw your post]
learnings: 2026-10-30
---

# Outbound Hypothesis: 2026-12-14, body composition between clinic visits for Continental European GLP-1 and medical weight-loss programs (Olena)

- **Campaign:** `2026-12-14-eu-glp1-programs`. Sender: Olena Kudryavtseva, profile `olena`, Continental Europe, UK excluded (UK is `katerina`). Geography is `PROFILE_GEO["olena"]` in `scripts/outbound-pipeline.py`, limited by Vadim's brief to the EU, the EEA (Norway, Iceland, Liechtenstein) and Switzerland. English only. `Olena` alone on the last line; calendar link https://meetings.hubspot.com/olena-kudriavtseva in every Message 2.
- **Angle source, cited for every product claim:** the live use-case page https://3dlook.ai/fitxpress/for-glp-1-programs/ (H1 "FitXpress for GLP-1 programs: body composition tracking between clinic visits"). Fetched with curl on 2026-12-14: HTTP 200, no redirect, "Last updated: December 2026"; its text matches the capture of record `workspace/pages/for-glp-1-programs/published-live-2026-12-10.md` on every claim this file uses (checked string by string). This page is the one content link in the messages, as plain text, no UTM.
- **ICP:** `icp-detail.md` §1 (Telehealth & GLP-1 / Weight Loss Programs) is the core. §2 (Online Pharmacies / Digital Prescribers), §5 (Bariatric / Metabolic Clinics) and §4 (Health Plans / Employer Wellness) are the nearest sections for sub-segments B, C and E, and each is used with a departure listed in Learnings applied (B: Continental pharmacies that prescribe or run follow-up, with no compliance lead; C: remote follow-up in place of pre-qualification; E: obesity programs in place of wellness rewards and verification). Use-case file `fx-telehealth-weight-loss` (the card loads it); its hero line, its "Smart Scales detects self-reported weight mismatch" framing and its KPI list are not copy (Rules).
- **Registry, checked 2026-12-14** (`outbound-registry.py status`, `global-company-registry.json`, `olena-registry.json`): `olena` holds 153 companies from seven campaigns; about 25 of them touch this thesis and come back as re-opens with their history (table below). Customers out: Yazen, UK Meds, Healthyr, Erakulis, Zing Coach, Verv and the Mobile Tailor accounts. UK-HQ GLP-1 sellers with EU arms are registered to `katerina` (Juniper, Voy, Numan, HeliosX, Second Nature, Simple Online Pharmacy, Medino and others) and stay there, their EU business included (Vadim 2026-12-14). No `nick`, `katya` or `vadim` company sits in this geography.

> **Read this first.**
> 1. **One idea, taken from the page.** A GLP-1 program follows patients between clinic visits mostly by scale weight. Weight shows how much a patient lost, not how much of the loss was fat and how much lean mass. FitXpress adds a guided two-photo scan to the program's own app at intake and at each scheduled check-in: 80+ body measurements, fat and lean mass estimates beside weight, one timestamped record per scan for the care team, dated progress views for the patient. Clinic assessments stay wherever the protocol requires them.
> 2. **Broad on purpose (Vadim 2026-12-14: as many companies as possible).** Six sub-segments, every organization type that runs or supports a GLP-1 or medical weight-loss program in Continental Europe: telehealth prescribers (A), pharmacies that prescribe through their own online doctors or run a weight-loss program with follow-up (B, narrowed by Vadim 2026-12-14), private obesity and metabolic clinics (C), digital obesity programs and GLP-1 companion apps (D), corporate-health, employer and insurer obesity programs (E), multi-site medical-aesthetic and longevity chains with a supervised GLP-1 program (F, medium fit). About 110 candidates in 20+ countries; expected 65-80 IN; step 2 proceeds at 40 (step 2 found 58 IN; 57 after Boots Ireland left on 2026-12-15). Large multi-site health groups work under the same 50 cap as everyone, and heads of their individual clinics, hospitals and regions are in as route-ins (Vadim 2026-12-15).
> 3. **What is new against Olena's earlier campaigns.** 2026-07-21 pitched "verified BMI" and "objective" data to general telehealth; 2026-10-07 went to nutrition and coaching networks with no medication; 2026-10-19 to longevity memberships. This campaign is the first `olena` campaign on the GLP-1 page, the first to include prescribing pharmacies, clinic chains, corporate-health providers and GLP-1 companion apps, and the first with the page's pilot design. About 25 companies return with a new angle and their history shown; only people `olena` never messaged are invited.
> 4. **Two hard lines in every message.** The scan never decides or supports a decision on prescribing, eligibility, dosing, reimbursement or continuation, and copy never cites a regulator, a payer, a test purchase or the press. Weight-loss medication appears only as "GLP-1" or "weight-loss medication": no drug, molecule or manufacturer name.
> 5. **No European weight-management client can be named.** Proof is the page's anonymized lines and 3DLOOK-wide scale (Rules).

---

## Vadim's direction 2026-12-14 (relayed by the coordinator)

1. Geography: Europe (continental EU, EEA, Switzerland). UK out because `katerina` runs it (confirmed on 2026-12-14, see Vadim's decisions 2026-12-14).
2. Sender: `olena`.
3. Product: FitXpress, built on https://3dlook.ai/fitxpress/for-glp-1-programs/: pains, value arguments and wording come from the live page, and the page is the one link in the messages (plain, no UTM).
4. As many companies as possible: a broad segment split into clear sub-segments, a list well above the usual 20-30, targets per sub-segment and per country, search queries per country and language, a size floor low enough not to cut the list while ICP fit stays honest.
5. Olena's earlier EU campaigns are skimmed for coverage; the hypothesis says how this one differs and how overlap is handled. The registry dedups people; non-customers may be re-opened with a new angle; only contract customers are excluded.
6. Standing message rules: Message 1 is a question that explains the pain and the fix (never just "two photos"); Message 2 asks for a call; no client names; no accuracy claims beyond approved proof points; no "HIPAA compliant" style claims; GDPR only in the approved compliance wording.

## Vadim's decisions 2026-12-14 (answers to the open questions; hypothesis approved the same day)

1. **UK stays out,** including the EU business of UK-HQ sellers (Juniper, Voy, Numan, HeliosX, Second Nature, Simple Online Pharmacy, Medino and the rest of `katerina`'s registry). They stay with `katerina`.
2. **The other proposed defaults stand:** the evidence floor in place of $2M+ revenue; re-opened companies with new people only; people who accepted in July and stayed silent are not re-invited; Yazen's direct competitors stay in, with Yazen never named or hinted at; sub-segment F stays in; English only; no currency figure in any message, "No integration fee" at most once, in Message 2; `900/700`; the page link in every Message 2; the page's lean-mass figure (about 25% of weight lost) stays out of every message.
3. **Large health groups:** replaced on 2026-12-15 (see Vadim's decisions 2026-12-15).
4. **Sub-segment B narrowed:** only pharmacies that prescribe through their own or their group's online doctors, or that run a weight-loss program with follow-up. Retail and mail-order chains that fill prescriptions written elsewhere are out. Target lowered to about 10 candidates and 5 IN.
5. **The 34,000-scan line is not used for Yazen's direct competitors in Yazen's markets.** Those companies get the 112,100 line only (Rules).

## Vadim's decisions 2026-12-15 (validation checkpoint; replace item 3 of 2026-12-14)

1. **`cap_per_group: 50` at every company, large health groups included** ("50 на групу"). It is the only cap, and the code enforces it at `promote` and `build-import`.
2. **Heads of individual units at large groups are in** ("давай окремих керівників також візьмемо"): heads of single clinics, hospitals, health centers, regions and sites (CEO, VD, verksamhetschef, clinic or hospital director, regional head), heads of divisions or business areas that run related care, site-level clinical leads in weight-adjacent specialties, and country heads outside the group's home market. Lane: `referral` by default, where the ask is who owns the group's weight program or an introduction to them; `clinical` (the validator may tag it `retention`) where the person runs a weight-adjacent clinical unit. They do not own the group's program, and no message suggests they do (Rules: unit heads at large groups). Still out at large groups: heads of unrelated divisions and units (elderly care, labs, dental, psychiatry, eye clinics, divisions that run a single public-sector contract), M&A-only roles unless they are group business development, engineering beyond two per account, rank-and-file clinicians, store-level pharmacists.
3. **The home market counts as group level.** Central roles of the group's home-country business (Capio Sweden, Aleris Sweden, Kry Sweden and the like) are group-level roles.
4. **People located in the UK are out (FAIL), whatever the company.**
5. **Boots Ireland is out of the campaign** (UK parent; a possible `katerina` account).
6. **Clínica Universidad de Navarra, SaludOnNet and Medon stay in.**
7. **More than 50 PASS at one group:** program owners and group-level roles first, then heads of weight-adjacent clinical units, then other unit heads by size of unit; the overflow is WEAK with the reason "cap 50".

## Vertical

Continental European organizations that run, prescribe for, dispense to or fund a GLP-1 or medical weight-loss program in which patients are followed over months, mostly remotely, between clinic visits.

## Sub-segment

Product decisions in the EU, EEA or Switzerland. Named leads below come from a desk pass on 2026-12-14 and from `olena`'s registry; step 2 verifies every one, and none is imported unchanged.

**Size floor (a departure from the `icp-detail.md` §1/§2 $2M+ revenue floor; accepted by Vadim 2026-12-14).** No headcount floor (Vadim 2026-09-29). Revenue is rarely disclosed by private European providers, so a company is IN when it shows all three of: (a) a live, paid GLP-1 or medical weight-loss program with follow-up beyond the first prescription (repeat check-ins, refill reviews, coaching or clinic visits over at least three months); (b) a patient-facing channel it controls (its own app, a patient portal, a web flow) or a network of two or more clinics; (c) evidence of scale: 10+ employees on LinkedIn, two or more sites, or a published revenue or patient figure. Revenue of $2M+ (or a published patient base) scores fit 4-5; the three conditions without it score fit 3. Single-doctor practices, single-site clinics with no digital channel and sellers with no follow-up fail.

**A. GLP-1 telehealth and online-doctor programs (core; `program`, `clinical`, `pharmacy` lanes).** Online clinics and telemedicine platforms that prescribe GLP-1 medication and follow patients with check-ins, refills or coaching. The page's own audience.
- Desk leads: Wellster Healthtech / GoLighter (DE, re-open), Apomeds (DE), Fernarzt (DE; route check, see Anti-cases), DoktorABC (DE; route check), TeleClinic (DE, DocMorris group), Medgate (CH, re-open), Supernormal, Digidoktor, DrVikt, Friska (SE; [varden.se](https://www.varden.se/behandling/61613-supernormal/28432-viktminskning-med-medicin)), Doktor.se, Min Doktor, Doktor24 (SE, re-open), Kry (SE), Dr.Dropin (NO, re-open), Goodweigh, Wellis (NL; [Dutch Review](https://dutchreview.com/expat/how-to-get-weight-loss-medication-in-the-netherlands/)), Weight Doctors Nederland / Quole (NL, re-open), Qare (FR, re-open), Holifya (IT; [tech.eu 2026-09-01](https://tech.eu/2026/09/01/italian-obesity-digital-clinic-holifya-raises-eur2m-to-scale-ai-supported-glp-1-care/)), MediQuo (ES, re-open), Oladoctor (ES/PT/IT/PL; IN only if it runs its own program; a doctor listing alone fails), Webdoctor, SmartScripts, myBMI, Healthwave (IE; [Irish search pass](https://webdoctor.ie/weight-loss-services/weight-loss-consultation/)).
- **Target: 40 candidates, about 30 IN.**

**B. Pharmacies that prescribe through their own online doctors or run a weight-loss program with follow-up (`pharmacy`, `program` lanes; narrowed by Vadim 2026-12-14).** A pharmacy or pharmacy group is IN only with (a) GLP-1 prescribing through its own or its group's online-doctor service or employed prescribers, or (b) its own weight-loss program with scheduled follow-up consultations, in the pharmacy or remote. Retail and mail-order chains that only fill prescriptions written elsewhere fail, whatever their size. The pain is their own follow-up review: at a scheduled follow-up or a repeat prescription, the pharmacy's prescriber or pharmacist works from a weight the patient entered, at best a photo with no standard pose, and little between pharmacy visits. The page's FAQ: Smart Scales gives a weight estimate the care team compares with the entered weight against thresholds the program sets; prescription decisions stay with the prescriber.
- Desk leads: DocMorris with its sister online-doctor service TeleClinic (CH/DE/NL; the pharmacy refers weight-loss patients to TeleClinic or a GP, [apotheke adhoc](https://www.apotheke-adhoc.de/nachrichten/detail/markt/docmorris-mit-spickzettel-zur-abnehmspritze/); one group with TeleClinic in A), Dokteronline (NL; online consultations with prescribing doctors), McCabes Pharmacy (IE; an online doctor consultation, then follow-up weight-management consultations in its pharmacies, [McCabes](https://www.mccabespharmacy.com/pages/medicated-weight-management-service)), Lloyds Online Doctor Ireland (owner check), Apotek Hjärtat (SE; step 2 checks any link to an online-doctor service). IN only if step 2 finds (a) or (b): Redcare Pharmacy (NL/DE), Kronans Apotek (SE), Apotek 1 and Vitusapotek (NO), Yliopiston Apteekki (FI), Galenica (CH), other Irish pharmacy groups from the Ireland query. Dropped as dispensers with no own prescribing or program found in the desk pass: Apotea, Meds (SE), Dr. Max (CZ and CEE), Gemini and DOZ (PL); step 2 restores one only with evidence of (a) or (b).
- **Target: 10 candidates, about 5 IN.** The first draft's 12 IN counted retail chains; few Continental pharmacies prescribe themselves, and most German and Dutch online-doctor services sit outside the pharmacy.

**C. Private obesity, metabolic and bariatric clinics and clinic chains with remote follow-up (`clinical`, `program` lanes).** Multi-site or specialist obesity centers that combine medication, surgery or both with follow-up between visits.
- Desk leads: Nederlandse Obesitas Kliniek and The Body Clinic (NL, re-open), Swiss Medical Network and Hirslanden obesity centers (CH; Hirslanden owner check), Schön Klinik (DE), Aleris (NO/SE/DK), Centro Medico Santagostino (IT), CUF (PT), private obesity units in Spain, Poland and Czechia from the country queries.
- **Target: 15 candidates, about 10 IN.** Clinical obesity care has the fewest positive replies in the pooled data (3/87, HYP-4 `[watch]`): kept, not expanded.

**D. Digital obesity programs and GLP-1 companion apps (`program`, `clinical`, `partnership` lanes).** Coaching programs, digital therapeutics and nutrition apps that run a medication-supported program or a dedicated GLP-1 product, with or without their own prescribers.
- Desk leads: Annette (FR, re-open; [€2M, December 2025](https://startuprise.co.uk/french-medtech-startup-annette-raises-e2m-to-provide-structured-glp-1-obesity-care-across-europe/)), Holi (PL, re-open), Sidekick Health incl. zanadio (IS/DE, re-open), Liva Healthcare and LevaHealth (DK, re-open), FitForMe (NL, re-open: supplements and the BariBuddy app for people after surgery and on weight-loss medication), Yazio (DE, re-open: a separate GLP-1 app noted in `2026-11-19-eu-connected-fitness`), Lifesum, Fastic and Kilo Health (re-open only if a GLP-1 product exists), NUTRIADAPT (CZ) and Nutrimed (GR) (re-open only if they now run a medication program).
- **Target: 18 candidates, about 13 IN.**

**E. Corporate-health, employer and insurer obesity programs (`program`, `clinical`, `partnership` lanes).** Private healthcare and occupational-health groups that run a weight or obesity program for employers or members, and insurers or insurtechs with their own care team running one. Underwriting is not the use here (that was `2026-10-29-eu-insurance-underwriting`).
- Desk leads: Medicover (SE/PL), LUX MED and Enel-Med (PL), MedLife and Regina Maria (RO), Mehiläinen, Terveystalo, Pihlajalinna (FI; the first two re-open), Capio (SE, re-open), Falck (DK), Avonova and Feelgood (SE), Medbase (CH), Alan (FR), ottonova (DE), Irish Life Health (IE; a GLP-1 specialist weight-loss support program for members since 1 April 2026, [Irish Life](https://www.irishlife.ie/blog/irish-life-health-glp-1-treatment-specialist-weight-loss-support-programme/)). Most E leads are large health groups (below).
- **Target: 13 candidates, about 7 IN.**

**F. Multi-site medical-aesthetic and longevity clinic chains that sell a doctor-supervised GLP-1 program (medium fit; `program`, `clinical` lanes).** IN only with a structured program of several months with follow-up visits or remote check-ins; one-off injection sales fail.
- Desk leads: De Gezichtskliniek (NL; online ordering for weight-loss injections), M1 Med Beauty (DE), Clínicas Dorsia (ES), others from the country queries. Longevity memberships from `2026-10-19-eu-everlab-similar` re-open only where they now run a GLP-1 program.
- **Target: 12 candidates, about 7 IN** (in, Vadim 2026-12-14).

**Large health groups (Vadim 2026-12-14).** Terveystalo, Mehiläinen, Medicover, LUX MED, Aleris, Capio and every similar group: a private healthcare, occupational-health or pharmacy group with five or more hospitals, clinics, health centers or pharmacies, where the weight program is one service among many. In this list that also means Pihlajalinna, Enel-Med, MedLife, Regina Maria, Falck, Avonova, Feelgood, Medbase, Swiss Medical Network, Hirslanden, Schön Klinik, Centro Medico Santagostino and CUF where they are IN, and any other company that meets the definition. Step 2 marks them `large_group=yes`. The 50 cap applies to them as to every company; step 4 takes program owners, group-level roles (the home-country business included) and heads of individual units, and ranks them above 50 (Target buyer persona, Vadim 2026-12-15).

**Totals:** about 108 candidates (A 40, B 10, C 15, D 18, E 13, F 12), expected **65-80 IN** (about A 30, B 5, C 10, D 13, E 7, F 7) including about 20 re-opens. Step 2 proceeds at 40 verified IN. Step 2 (2026-12-14) found 90 candidates and 58 IN; Boots Ireland left on 2026-12-15, which leaves 57.

### Per-country targets (candidates)

| Market | Candidates | Sub-segments that carry it |
|---|---|---|
| Germany | 19 | A (cash-pay online prescribers), B (pharmacy groups with own prescribing), C, D, E, F |
| Austria | 4 | A, C, E |
| Switzerland | 7 | A, B, C, E |
| Netherlands | 9 | A, B, C, D, F |
| Belgium, Luxembourg | 4 | A, B, C |
| Sweden | 8 | A, B, E |
| Norway | 5 | A, B, C |
| Denmark | 4 | D, E |
| Finland | 5 | B, E |
| Iceland | 1 | D |
| France | 7 | A, D, E |
| Spain | 7 | A, C, F |
| Portugal | 3 | C, E |
| Italy | 6 | A, C, D |
| Poland | 4 | A, D, E |
| Czechia, Slovakia | 2 | C, D |
| Romania, Bulgaria | 2 | E |
| Greece, Cyprus | 2 | C, D |
| Hungary, Croatia, Slovenia | 1 | C |
| Baltics | 2 | D |
| Ireland | 7 | A, B, E |
| **Total** | **about 109** | |

Ukraine sits in `PROFILE_GEO["olena"]` but outside Vadim's brief: not searched.

### Search queries for step 2 (country and language)

| Market | Queries (company-researcher adds the obvious variants) |
|---|---|
| Germany, Austria | "Abnehmspritze online Rezept Arzt"; "medizinisches Abnehmprogramm GLP-1 Begleitung"; "Telemedizin Abnehmspritze Programm"; "Online-Apotheke Abnehmspritze Rezept"; "Adipositas-Zentrum privat Nachsorge App"; "Abnehmspritze Österreich online Arzt" |
| Switzerland | "Abnehmspritze Schweiz Programm online"; "Adipositaszentrum Schweiz GLP-1 Begleitung"; "programme perte de poids GLP-1 Suisse"; "programma dimagrimento GLP-1 Ticino" |
| Netherlands, Belgium | "afvalspuit online arts"; "afvallen met medicatie programma"; "obesitaskliniek begeleiding online"; "afslankspuit online arts België"; "programme perte de poids médicament Belgique" |
| France | "programme obésité GLP-1 en ligne"; "téléconsultation obésité suivi"; "centre obésité suivi à distance application"; "parcours obésité accompagnement GLP-1" |
| Spain, Portugal | "programa pérdida de peso con medicación online"; "clínica obesidad tratamiento GLP-1 seguimiento"; "unidad de obesidad privada"; "programa perda de peso medicação online Portugal"; "consulta obesidade GLP-1 online" |
| Italy | "programma dimagrimento farmaci GLP-1 online"; "clinica obesità percorso GLP-1"; "telemedicina obesità programma" |
| Sweden | "medicinsk viktminskning digital"; "viktminskning läkemedel onlineläkare"; "viktklinik GLP-1" |
| Norway | "medisinsk vektreduksjon digital"; "vektklinikk GLP-1 oppfølging" |
| Denmark | "vægttab medicin online læge"; "vægtklinik GLP-1 forløb" |
| Finland | "painonhallinta lääkehoito etävastaanotto"; "laihdutuslääke verkkovastaanotto ohjelma" |
| Poland | "leczenie otyłości online GLP-1"; "program odchudzania z lekiem"; "poradnia leczenia otyłości prywatna" |
| Czechia, Slovakia | "léčba obezity online GLP-1"; "hubnutí s lékem program"; "liečba obezity program" |
| Romania, Bulgaria | "tratament obezitate GLP-1 program"; "clinica obezitate monitorizare"; "лечение на затлъстяване програма GLP-1" |
| Greece, Cyprus | "πρόγραμμα απώλειας βάρους GLP-1"; "ιατρείο παχυσαρκίας" |
| Hungary, Croatia, Slovenia | "fogyás GLP-1 orvosi program"; "liječenje pretilosti program"; "zdravljenje debelosti program" |
| Baltics | "svorio metimas GLP-1 programa" (LT); "kaalulangetus GLP-1 kliinik" (EE); "svara samazināšana GLP-1 programma" (LV) |
| Ireland | "weight loss injections online doctor Ireland"; "medical weight loss clinic Ireland GLP-1 program" |
| Every market | LinkedIn company search: "GLP-1", "obesity care", "medical weight loss", "weight management clinic", "Adipositas", "obesitas", "obésité", "obesidad"; App Store and Google Play: GLP-1 companion and medical weight-loss apps with an EU publisher; the national online-pharmacy registers behind the EU common logo; Dealroom or Crunchbase tags "obesity", "GLP-1", "metabolic health" with an EU HQ |

### Re-contact history (`olena`, no contract; re-open at company level, new people only)

Counts are people in `olena-registry.json` (2026-12-14), not confirmed sends. A company returns only if step 2 confirms it runs a GLP-1 or medical weight-loss program today; Vadim waives it in `check --waive-companies` (re-opens accepted by Vadim 2026-12-14: new people only; July's accepted-but-silent people are not re-invited).

| Company | Sub-segment | Earlier campaign | People in registry | Replies on file |
|---|---|---|---|---|
| Wellster Healthtech (GoLighter) | A | 2026-07-21 | 9 | none |
| Doktor.se | A | 2026-07-21 | 13 | none |
| Min Doktor | A | 2026-07-21 | 6 | none |
| Doktor24 | A | 2026-07-21 | 2 | none |
| Dr.Dropin | A | 2026-07-21 | 9 | none |
| Qare (incl. Access Santé) | A | 2026-07-21 | 14 | none |
| Medgate | A | 2026-07-21 | 10 | none |
| MediQuo | A | 2026-07-21 | 1 | none |
| Weight Doctors Nederland (Quole) | A | 2026-07-21 | 1 | none |
| Nederlandse Obesitas Kliniek | C | 2026-07-21 | 5 | none |
| The Body Clinic (NL) | C | 2026-07-21 | 7 | none |
| Annette | D | 2026-07-21 | 1 | none |
| Holi | D | 2026-07-21 | 2 | none |
| Sidekick Health | D | 2026-07-21, 2026-10-07 | 30 | 1 departure notice (not a product signal) |
| Liva Healthcare | D | 2026-07-21, 2026-10-07 | 11 | none |
| LevaHealth | D | 2026-07-21 | 1 | none |
| FitForMe | D | 2026-10-07 | 9 | none |
| Yazio | D | 2026-09-14, 2026-11-19 | 23 | none |
| Lifesum | D | 2026-09-14, 2026-11-19 | 10 | 1 maybe-later (that person stays out) |
| Kilo Health, Fastic | D | 2026-09-14 (Fastic also 11-19) | 8, 3 | none |
| NUTRIADAPT, Nutrimed | D | 2026-10-07 | 6, 1 | none |
| Mehiläinen | E | 2026-07-21 | 1 | none |
| Terveystalo | E | 2026-07-21 | 120+ (several entity spellings) | 1 decline, 1 maybe-later (both stay out as people) |
| Capio | E | 2026-07-21 | 1 | none |

Not re-opened: **Oviva** (declined 2026-08-27; out until at least February 2027, Vadim 2026-10-07); **Mavie Work** (an interested reply on 2026-10-19 is an open warm thread for the reply kit, not a cold re-invite); nutrition networks with no medication (RNPC, Dietplus, Naturhouse, Metabolic Balance, Het 1 op 1 Dieet), unless step 2 finds a medical arm.

Terveystalo, Mehiläinen and Capio return as large health groups under the 50 cap, unit heads included (Vadim 2026-12-15); only people `olena` never messaged. Terveystalo took 39% of July's sends, so the share of the largest group is reported (Success metrics).

## Feature screen (step 2 writes it into `notes` on every row)

- `sub=A|B|C|D|E|F`
- `program=` what the company runs, with the URL that shows it (GLP-1 program, refill service, obesity clinic pathway, companion app)
- `rx=own-prescribers|partner-prescribers|none`
- `follow_up=` cadence and form (monthly check-in, refill review, coaching calls, clinic visits)
- `channel=app|portal|web|clinic-only` and `app=` store URL where there is one
- `body_metrics=none|entered-weight|scale-photo|connected-scale|in-clinic-device|phone-scan` (`phone-scan` is held for Vadim as competitive displacement)
- `size=` the evidence for the floor (LinkedIn headcount, sites, published figure) and `revenue_estimate`
- `parent=` and `deal=` (role and date where there is one)
- `history=` campaign and date for re-opens
- `route=` for any row whose parent or HQ may belong to another profile
- `large_group=yes|no`: yes for a private healthcare, occupational-health or pharmacy group with five or more hospitals, clinics, health centers or pharmacies where the weight program is one service among many (Terveystalo, Mehiläinen, Medicover, LUX MED, Aleris, Capio and similar); step 4 applies the large-group rule (Target buyer persona) to these rows under the 50 cap
- `yazen_market=yes|no`: yes when the company's weight program serves patients in Sweden, Norway, Denmark, the Netherlands, Spain or Germany; these companies never get the 34,000 line (Rules)
- `b_basis=own-prescribing|group-prescribing|follow-up-program` on every B row, with the URL that shows it

## Use case (1 sentence)

A Continental European GLP-1 or medical weight-loss program adds a guided two-photo FitXpress scan to its own app or web flow at intake and at each scheduled check-in, so its care team reviews 80+ body measurements and fat and lean mass estimates beside weight at every remote follow-up and the patient sees dated progress in the program's app, while prescribers can also compare a Smart Scales weight estimate with the weight the patient entered against review thresholds the program sets, with every clinical and prescribing decision left to the care team.

## Why this is plausible (3 reasons grounded in evidence)

1. **GLP-1 treatment in Europe is growing fast and moving to private and online care.** Context for the hypothesis; none of these figures goes into copy.
   - Sweden: use of weight-loss medicines rose 351% in five years ([Socialstyrelsen 2026](https://www.socialstyrelsen.se/contentassets/aec64ade7a8b4c3d990b78aba9d98252/2026-4-10197.pdf)); over 60% of prescriptions come from private providers ([Läkartidningen debate](https://lakartidningen.se/opinion/debatt/fokus-pa-business-hor-inte-hemma-i-varden/)); in Region Kalmar about half of its 3,000+ patients on these drugs were prescribed by online doctors, and TLV kept them out of the drug benefit in February 2026 ([Region Kalmar, Läkemedelsnytt 2026 nr 2](https://vardgivare.regionkalmar.se/globalassets/vard-och-behandling/lakemedel/lakemedelsnytt/2026/lakemedelsnytt-2026-nr-2---obesitas.pdf)).
   - Switzerland: about 75,000 people took a weight-loss injection in 2025, against about 8,000 in 2020 ([Helsana drug report 2026](https://www.helsana.ch/en/helsana-group/media-publications/communications/arzneimittelreport-2026.html)).
   - France reimburses two GLP-1 medicines for severe obesity from 15 June 2026, under BMI criteria and specialist initiation ([service-public.gouv.fr](https://www.service-public.gouv.fr/particuliers/actualites/A18932)). In Germany statutory insurance excludes medicines used mainly for weight reduction, which keeps the market cash-pay and online; the oral GLP-1 tablet reached German pharmacies on 1 September 2026 after EU approval in July ([Euronews](https://de.euronews.com/2026/09/01/abnehm-pille-wegovy-ab-september-apotheken), [FoodNavigator](https://www.foodnavigator.com/Article/2026/08/06/germany-first-to-launch-wegovy-pill/)) and reaches Ireland in January 2027 ([Irish Times, 2026-12-06](https://irishtimes.com/health/2026/12/06/wegovy-weight-loss-tablets-to-be-available-in-ireland-from-january/)). In the Netherlands hundreds of thousands use these drugs for weight loss, a third without a prescription ([NL Times, 2026-06-24](https://nltimes.nl/2026/06/24/hundreds-thousands-dutch-use-ozempic-lose-weight-third-without-prescription)).
   - US capital is buying in: Hims & Hers bought ZAVA (UK, Germany, France, Ireland; [Business Wire, 2025-06-03](https://www.businesswire.com/news/home/20250603806947/en/Hims-Hers-Announces-Plans-to-Acquire-ZAVA-Accelerating-Major-European-Growth-Across-the-UK-Germany-France-and-Ireland)) and completed the Eucalyptus purchase, Juniper's parent, with Germany one of its largest markets ([Barchart, June 2026](https://www.barchart.com/story/news/2251469/hims-hers-completes-acquisition-of-eucalyptus-expanding-access-to-comprehensive-clinically-backed-weight-management-care-in-germany)). Both groups are out of this list (Anti-cases).
2. **The follow-up these programs run is thin exactly where the page points.**
   - **Weight-only check-ins.** The page: "Scale weight shows how much a patient lost. It does not show how much of that loss was fat and how much was lean mass." A 2026 European consensus paper recommends regular monitoring of body composition and physical function during drug-based obesity treatment ([MedUni Wien, July 2026](https://www.meduniwien.ac.at/web/en/about-us/news/2026/news-in-july-2026/supportive-measures-are-crucial-in-drug-based-obesity-treatment/)), with a pragmatic target of about 3 kg of fat for every 4 kg lost where body composition can be tracked ([epocrates summary](https://www.epocrates.com/online/article/european-obesity-guideline-pair-glp-1s-with-nutrition-muscle-mental-health); primary text not read). EASO's position on older adults says BMI alone is insufficient and body composition belongs in the assessment ([EASO 2025](https://easo.org/wp-content/uploads/2026/01/Obesity-in-older-adults_v3.pdf)). Clinic methods exist, but between clinic visits a remote program has weight and little else.
   - **Remote checks of the declared weight are weak.** In test purchases on 2-11 March 2026, consumer advocates found 10 German-language telemedicine platforms; 4 asked for ID and were not tested; of the other 6, 4 asked for no proof of identity or weight, 2 asked for photos (a full-body photo and a photo of the scale) and one of them accepted an AI-generated image; 5 issued the prescription once the questionnaire weight was raised to the required BMI ([Verbraucherzentrale NRW](https://www.verbraucherzentrale.nrw/pressemeldungen/gesundheit-pflege/wegovy-co-missbrauch-leicht-gemacht-118602)). The German pharmacists' association warned against online offers for the tablet ([Euronews](https://de.euronews.com/2026/09/01/abnehm-pille-wegovy-ab-september-apotheken)); Poland's Patient Ombudsman has fined online prescription services ([wartowiedziec.pl](https://wartowiedziec.pl/polityka-zdrowotna/79181-pol-miliona-zlotych-kar-dla-tzw-receptomatow)). Prescribers who want a better record than a scale photo have a reason to look now.
   - **Payers tie treatment to documented progress.** Swiss basic insurance reimburses under a limitation that requires dietary counseling alongside the drug ([SVDE and ALLOB position paper, January 2026](https://svde-asdd.ch/wp-content/uploads/2026/02/2026_01_28_Positionspapier-Wegovy-Mounjaro.pdf)) and, per a 2025 summary not checked against the current text, set weight-loss thresholds at 16 weeks and six months for continuation ([AGLA summary](https://rosenfluh.ch/congressselection-2025-02/agla-empfehlungen-zur-adipositas-kombinationen-sind-aussichtsreicher)). Programs document progress at fixed points. Context only: the scan is never offered as evidence for continuation or reimbursement (Rules).
3. **FitXpress covers this as the live page describes it.**
   - Mechanism (page): web and mobile SDKs, including supported iOS and Android integrations, embed guided capture in the program's app; a baseline at intake after the program's consent flow, then repeat scans on the program's check-in schedule; Real-Time Pose Validation gives pose and framing guidance for the front and side photos; recommended setup is SDK with API. Each scan returns a timestamped record through the API; the program links scan identifiers to its patient records in date order.
   - Outputs (page): 80+ body measurements (waist, hip, chest, thigh, calf); body composition estimates, fat and lean mass beside weight, with the care team deciding whether further assessment is needed; a Smart Scales weight estimate that cross-checks the entered weight against review thresholds the program sets; BMI and BMR calculated; 3D Body Progress and 3D Goal Visualization on the Pro plan. Clinic BIA, DXA and calibrated scales stay wherever the protocol requires them.
   - Pilot (page): a selected patient cohort, a comparable cohort on the usual check-in flow, an observation period agreed before start; measures: scan completion at each scheduled check-in, data completeness and usefulness for care-team review, care-team review time per record, patient use of progress views, continued program participation against the comparable cohort.
   - Proof without names (`proof-points.md`; the page carries only the clients line): one weight-management platform ran 34,000 scans in 2025, never for companies in Yazen's markets (Rules); 112,100 scans in 2025 across all 3DLOOK customers; "3DLOOK has worked with 100+ clients", the page adding "since 2016, including weight management programs".
   - EU fit: "FitXpress is not a medical device." (independent assessment under EU MDR, `compliance.md` §1); GDPR roles in the canonical sentence (`compliance.md` §2) with a DPA that includes SCCs; photos deleted after processing or kept up to 30 days, blurred, faces obfuscated at capture; no production customer data used for model training.
   - **Limits.** No European weight-management client can be named. Lean mass is not a measurement of muscle (page FAQ), and body composition values are estimates from internal validation that is not peer-reviewed (page). Data is hosted on AWS in US-West-2 and partly US-East-1 (`compliance.md`): the first procurement question from an EU health provider, answered on reply only. Anti-fraud live human validation runs in the iOS and Android SDKs only (`roadmap.md`) and stays out of cold copy here (Rules). Prism (office in Austria, a GLP-1 story and a pharma partner listing) and Size Stream Health target the same buyers (`competitors.md`): this campaign leads with two-photo remote capture inside the program's own app, the cross-check and white-label data ownership, never with accuracy.

## What earlier campaigns teach this one

- **`2026-07-21-eu-telehealth-weightloss`**: 0 of 307 first messages carried a product specific; 39% of sends went to one account (Terveystalo); Oviva's Head of Privacy answered a compliance-led message with "Not interested". Here: the Message 1 gate holds, the cap is 50 per company with lanes ranked, large groups included (Vadim 2026-12-15), the share of the largest group is reported, and no privacy or legal staff are contacted.
- **`2026-10-07-eu-weight-loss-nutrition`**: the two interested replies came from center owners who already had an in-center body-composition device and a weekly review, and one asked in French. MSG-4 is central here; English only stands (Vadim 2026-12-14).
- **`2026-11-19-eu-connected-fitness`**: Vadim's process for `olena` (Apollo first by titles, Hlib's Sales Navigator pull added; his checkpoints are the hypothesis and the messages), the 900/700 cap, "no integration fee" once in Message 2, and repeats at one company when they fit (Vadim 2026-11-20).
- **Vadim, 2026-11-18:** Message 1 explains the pain, how FitXpress fixes it and what the buyer gets, never only "two photos".

## Target buyer persona

**Who buys:** the owner of the GLP-1 program and the patient app it runs in. At small and mid-size providers (A, D, F) that is the founder, CEO or managing director, the CMO or medical director, and the head of product or digital. At pharmacies that prescribe or run a follow-up program (B) it is the head of the pharmacy's online-doctor or telemedicine service, the head of pharmacy or chief pharmacist at group level (the superintendent pharmacist in Ireland), and the head of digital or product for the weight-loss line. At clinic chains (C) it is the medical director or head of the obesity center and the director of clinical operations. At corporate-health groups and insurers (E) it is the head of the weight or obesity program, the group medical director and the group head of digital health. At large health groups program owners and group-level roles buy; heads of individual units route (rule below).

**Who routes (PPL-1, PPL-4):** every IN account gets at least one person below C-level where the export has one: the clinical operations lead, the lead dietitian or head of nutrition, the head of coaching or care team, the obesity physician who leads the program, the head of pharmacy operations. Practitioner and clinical-program titles gave most of the positive replies in the pooled data (PPL-4). At large health groups heads of individual clinics, hospitals and regions are route-ins too (rule below).

- **Why these titles, not others:** the decision is "a new step in our patients' check-ins", which the program owner and the clinical lead make together; prescribing-side review belongs to the pharmacist or prescribing lead. Partnerships and business development replied most often of any function (PPL-3) and carry the vendor and platform conversations in D and E.
- **What they care about:** what the care team has at each remote check-in; patients staying in the program past the first months; time clinicians and pharmacists spend per review; a consistent, dated record of each check-in for the care team to review; patient-facing progress inside their own brand; no hardware to ship.
- **Likely objections and the honest answer:**
  - "We already weigh patients / they send a scale photo / we have a device in the clinic." It stays. The scan adds body measurements and fat and lean mass estimates at the remote check-ins between clinic visits, in the program's app (page comparison table). Never suggest their current method is wrong.
  - "Is this muscle?" No: lean mass includes organs, bone and water along with muscle, and FitXpress does not measure muscle or muscle loss (page FAQ). The care team decides whether further assessment is needed. Replies only; copy does not raise muscle.
  - "Does it replace DXA or a clinic check?" No (page FAQ): clinic methods stay wherever the protocol requires them.
  - "Can it confirm BMI for prescribing?" The care team compares the Smart Scales estimate with the entered weight against thresholds the program sets; prescription decisions stay with the prescriber (page FAQ). FitXpress does not determine eligibility (`compliance.md` §10).
  - "Accuracy?" On reply only: the repeatability sentence (`accuracy-formulations.md` §1.2) and the page's note that figures come from internal validation, with methodology under NDA.
  - "GDPR, health data, hosting, AI Act?" The GDPR sentence and DPA with SCCs; everything else from `compliance.md` §10 on reply, documents through legal@3dlook.me.
  - "Price?" The call. Plans and request volumes are on the pricing page.
- **CTO, Head of Engineering, Head of Mobile:** `technical-integration`, at most two per company, never the only person at an account (engineering 1/90, PPL-3).
- **C-level at groups over about 500 staff (CEO, CFO, COO of a hospital group, pharmacy chain or corporate-health group):** `referral`, never P1 for title alone (PPL-1).
- **Freelance or contracted prescribers on a telehealth platform** (profiles that name the platform as one of several engagements): `referral`, after the account's buyers, at most five per company.
- **Large health groups (Vadim 2026-12-14, amended 2026-12-15).** A large group is a private healthcare, occupational-health or pharmacy group with five or more hospitals, clinics, health centers or pharmacies, where the weight program is one service among many: Terveystalo, Mehiläinen, Medicover, LUX MED, Aleris, Capio and every similar group (step 2 marks them `large_group=yes` in `notes`). `cap_per_group: 50` applies to them as to every company. Every row of one group carries the same company name.
  - **PASS (a), program owners:** owners of the group's weight or obesity program, including the physician, dietitian or coach who leads it.
  - **PASS (b), group-level roles:** group CMO or medical director, group clinical operations, group product, digital, digital health or telemedicine, group partnerships or business development, group C-level as `referral`, at most two engineering leads per account as `technical-integration`. Central roles of the group's home-country business count as group level: Capio, Aleris and Kry in Sweden; Mehiläinen and Terveystalo in Finland; LUX MED in Poland; CUF in Portugal; Sanitas and Quirónsalud in Spain. Where the home market is unclear (Medicover), group central functions are group level and country businesses are units.
  - **PASS (c), heads of individual units:** heads of single clinics, hospitals, health centers, regions and sites (CEO, VD, verksamhetschef, clinic or hospital director, regional head); heads of divisions or business areas that run related care (primary care, occupational health, digital care, specialist outpatient care); site-level clinical leads in weight-adjacent specialties (obesity, bariatric surgery, metabolic medicine, diabetes, endocrinology, nutrition and dietetics, lifestyle medicine); country heads outside the home market. Lane `referral` by default; `clinical` (the validator may tag it `retention`) when the person runs a weight-adjacent clinical unit.
  - **FAIL at a large group:** heads of unrelated divisions and units (elderly care, labs, dental, psychiatry, eye clinics, divisions that run a single public-sector contract such as a contracted emergency hospital); M&A-only roles unless they are group business development; engineering beyond two per account; rank-and-file clinicians; store-level pharmacists; anyone located in the UK.
  - **Above 50 PASS at one group:** rank (a) and (b) first, then heads of weight-adjacent clinical units, then other unit heads by size of unit (hospital or region before a single clinic or center). The overflow becomes WEAK with the reason "cap 50".
- **Head of Compliance & Risk and other compliance titles** (`icp-detail.md` §2 lists Head of Compliance & Risk as a pharmacy buyer): not pulled by title. §2 leads with compliance and defensibility; this campaign's No decision support rule removes that lead, and a compliance-led message in 2026-07-21 drew "Not interested" from a privacy head. A compliance or risk lead the export brings at an A or B account is `referral` PASS, routed to the head of pharmacy or prescribing review. Clinical governance leads stay in the titles block as the nearest buyer.
- **Not the buyer:** marketing, brand, content, social and PR; CRM, retention, lifecycle and growth marketing (PPL-3 0/44, HYP-6); performance marketing and user acquisition; sales reps and account executives below head level; customer service; non-clinical operations and facilities (PPL-3 0/55); finance below the CFO; HR; legal, privacy and data-protection counsel (2026-07-21 lesson); engineers below lead; pharmacists, nurses and doctors in branches, stores or wards with no program role (at large health groups: rank-and-file clinicians and store pharmacists; heads of individual units are in, rule above); investors and board members.

### Target buyer persona: Sales Navigator pull for step 3

**Pull by title filter inside the approved company list, never by company alone.** Geography: people located in the EU, EEA or Switzerland; people located in the UK FAIL, whatever the company (Vadim 2026-12-15). Order (as in 2026-11-19): Apollo first by these titles on every IN account; Hlib's Sales Navigator title pull is added when it arrives. Only people `olena` has never messaged.

```titles
Chief Executive Officer
Founder
Co-Founder
Managing Director
General Manager
Country Manager
Geschäftsführer
Chief Medical Officer
Medical Director
Ärztlicher Leiter
Directeur Médical
Director Médico
Direttore Sanitario
Medisinsk direktør
Medisch Directeur
Dyrektor Medyczny
Medicinsk chef
Lääketieteellinen johtaja
Chief Clinical Officer
Clinical Director
Head of Clinical Operations
Director of Clinical Operations
Head of Medical Operations
Head of Clinical Services
Verksamhetschef
Klinikchef
Head of Care
Head of Patient Care
Lead Physician
Head of Obesity
Head of Weight Management
Head of Metabolic Health
Head of Nutrition
Lead Dietitian
Head of Dietetics
Head of Coaching
Head of Health Coaching
Head of Patient Experience
Chief Product Officer
Head of Product
VP Product
Product Director
Product Lead
Chief Digital Officer
Head of Digital
Head of Digital Health
Head of Telemedicine
Superintendent Pharmacist
Chief Pharmacist
Head of Pharmacy
Head of Clinical Governance
Chief Operating Officer
Head of Partnerships
Partnerships Director
Head of Business Development
Chief Technology Officer
Head of Engineering
```

**`cap_per_group: 50`** (default for every campaign; only Vadim changes it; the only cap the code reads), large health groups included (Vadim 2026-12-15). At large groups the title filter also returns heads of single clinics, hospitals and regions: step 4 keeps them as unit heads under the large-group rule above and fails unrelated divisions and rank-and-file staff. Above 50 at a large group the validator ranks as that rule says; at other long accounts (DocMorris, Redcare) it ranks by lane (program owners, clinical leads and pharmacy leads first). The overflow is WEAK with the reason "cap 50" and Vadim decides. Continental pharmacy license titles (Apothekenleiter, beherend apotheker, läkemedelsansvarig, apotekschef) are store-level and are not pulled; Superintendent Pharmacist is the Irish company-level role. Localized medical-director titles cover DE, FR, ES, IT, NO, NL, PL, SE and FI; elsewhere the English titles are used.

## Message angle: lanes and account facts

Every person gets exactly one lane. Lane notes are instructions to the writer; none of their sentences goes into a message.

**The angle, for every lane (a target; each writer finds new words for each person):** how this company follows patients between clinic visits today (scale weight entered by the patient, a scale photo, a clinic device at some visits) and what a guided phone scan adds at each remote check-in inside the company's own app or web flow: what comes back, who reviews it and what the patient sees. Facts about the company come only from Account facts.

**Lanes:**
- **`program`** Target: the remote check-in the program already runs and the place a guided scan would take in it (intake baseline, scheduled check-ins, the progress view in the app). Founders, CEOs and managing directors of small and mid-size providers, product and digital heads, country managers (at large groups only the home market's; other country heads are unit heads in `referral`), heads of patient experience. Question targets: what the care team has at a remote check-in besides weight; where a scan would sit between intake and the scheduled check-ins; the progress views the app shows patients today; how the program would judge a new check-in step. Message 2 value: the pilot design in its parts (Rules), continued program participation counted against the comparable cohort and never promised.
- **`clinical`** Target: what clinicians, dietitians and coaches review at a remote check-in, and fat and lean mass estimates beside weight between clinic visits, with the team deciding whether further assessment is needed. CMOs, medical and clinical directors, clinical operations, obesity physicians who lead a program, lead dietitians, heads of nutrition, coaching and care, and at large groups heads of weight-adjacent clinical units (Rules: unit heads at large groups). Question targets: how lean mass change is followed between clinic visits; what a dietitian or coach has in front of them at a remote check-in; when the protocol sends a patient for an in-clinic assessment; how body measurements enter coaching conversations. Message 2 value: one dated record per check-in that clinicians, dietitians and coaches review, and the medical-device line (Rules).
- **`pharmacy`** Target (B, and prescribing leads at A): the follow-up review the pharmacy's own prescribers or pharmacists run at a scheduled follow-up or a repeat prescription, and what they have there: standardized front and side photos taken with pose and framing guidance, 80+ body measurements and fat and lean mass estimates beside weight, and a Smart Scales weight estimate the team compares with the entered weight against thresholds the pharmacy or program sets; the prescriber decides. Heads of the pharmacy's online-doctor or telemedicine service, heads of pharmacy and chief pharmacists at group level, superintendent pharmacists (Ireland), clinical governance leads, prescribing leads at A. Question targets: what a reviewer has at a scheduled follow-up besides the entered weight; how consistent the photo sets are from one follow-up to the next; how review thresholds are set and who sets them; what the team sees between in-pharmacy weight checks. Message 2 value: the two integration options (the capture SDK alone, the pharmacy keeping the photos, or the full FitXpress record; `fx-online-pharmacy-bmi.md`, Vadim 2026-12-03) and the medical-device line.
- **`partnership`** Target (D and E vendors, platforms and pharmacy groups that serve many prescribers, clinics or employers): one integration their client programs could switch on under their own brand. Question targets: how client programs request new check-in features; what employers or partner clinics ask for beyond weight; how add-on features are packaged for partners. Message 2 value: web and mobile SDKs and the API, one record per scan back to the platform under each client's brand, the pilot design for one client cohort, the GDPR sentence.
- **`technical-integration`** Target: integration and vendor review, technical tone. Question targets: how a new SDK step enters the intake flow; how a structured record reaches the patient record; how a new data processor is reviewed. Message 2 value: SDK with API as the recommended setup (pose and framing validation runs in the SDK's capture layer), the GDPR sentence, photo handling and random identifiers in `compliance.md` forms; documents through legal@3dlook.me.
- **`referral`** Target: what the scan is and why it matters for this company's program, then one question about the person's own work. Unit heads at large groups follow the Rules' unit-head rule and their group's topic bank. Question targets: the person's own work where it touches remote follow-up, built from their title. Message 2 value: a line that continues their question, the call offer with the calendar link, and an easy out pointing to one of five targets: the owner of the weight-loss program; the clinical lead for remote follow-up; the head of pharmacy or prescribing review; whoever reviews new patient-app vendors; the partnerships owner. Pick the target that fits the person; the same target may repeat at one company (Vadim 2026-11-20).

**Question discipline at one company.** Each person's question is built from their own title and fits that person. Pains, questions, value points, easy-out targets and wording may repeat at one company when they fit each person (Vadim 2026-11-20).

**Angle tags from step 4.** The validator tags people with its default angles. Read them as lanes: `product` is `program`; `retention` is `clinical` (`pharmacy` for pharmacists and prescribing-review roles in B); `referral` and `technical-integration` as named; partnerships and business development titles take `partnership` whatever their tag. `retention` is only a tag here: the word and a retention angle stay out of every message (HYP-6, banned terms).

### Unit-head topics at large groups (writer notes)

Heads of individual units at large groups do not own the group's weight program. Each gets one question about their own unit, built from a topic below and their own title and unit, and in Message 2 an easy out toward whoever owns the group's weight program or digital care. The topics are targets, never sentences to copy; each names a point where a guided phone scan plugs into the unit's work. A unit's name, town or specialty comes only from the person's profile line and Account facts; no message states what a unit offers unless one of them says so.

**Quota.** A topic may repeat for at most about a fifth of a group's unit heads. Sentences may repeat between colleagues when they fit (Vadim 2026-11-20); the whole skeleton may not: no two unit heads at one group get the same opener, question form and closer in the same order.

**Capio** (the largest pool; home market Sweden; Capio Sweden's central roles are group level). Unit types in the export: primary care health centers, specialist clinics, regions, hospitals, the national primary-care division.
- Health-center heads: how the center follows a patient with obesity between doctor and nurse visits, and what the nurse has besides weight at a follow-up.
- Health-center heads: patients who started weight-loss medication with another provider and come to the center for other care, and what the center sees of their progress.
- Health-center heads: lifestyle counseling at the center (nurses, dietitians, physiotherapists), and how change in waist and body shape is followed between sessions.
- Region heads: whether follow-up of patients with obesity runs the same way across the region's centers, and how a new remote step would be tried at a few centers first.
- Hospital and specialist-clinic heads in weight-adjacent care (diabetes, endocrinology, obesity surgery): what the clinic has between visits for a patient whose care depends on weight and body composition change.
- Division heads (primary care, digital care): how a remote follow-up step would move from a few units to the whole division.
- Never: the 34,000 line (Yazen market); a Capio service the person's profile or Account facts do not name; public funding, the region's rules, prescribing or eligibility.

**Aleris** (home market Sweden; country heads in Norway and Denmark are unit heads). Unit types in the export: specialist clinics, business areas, rehabilitation clinics.
- Specialist-clinic heads in weight-adjacent care: what the clinic has between visits besides weight.
- Rehabilitation-clinic heads, where weight or body measurements are part of the program: how a patient's progress is followed between sessions.
- Business-area heads: how a new remote follow-up step would be tried in one clinic before the whole business area.
- Country heads in Norway and Denmark: how the country business chooses and tries a new remote follow-up step.
- Never: the 34,000 line (Yazen market); psychiatry, senior care or labs; an Aleris service the person's profile or Account facts do not name.

**Mehiläinen and Terveystalo** (home market Finland). Unit chief physicians and unit medical directors: how their unit follows patients in obesity care between visits. Occupational-health unit heads: what an employer weight program at their unit has besides weight at a follow-up.

**Kry** (home market Sweden). Health-center and business-area heads: how a digital-first provider's own health centers follow a patient between video and in-person visits. Never: the 34,000 line (Yazen market).

**CUF, Sanitas, Quirónsalud, LUX MED, Medicover, MedLife, EUC Klinika, Clínicas Dorsia and every other large group.** Hospital and clinic heads and site clinical leads: the unit's follow-up between visits for patients in obesity, metabolic or nutrition care. Country heads outside the home market: how the country business picks a new remote follow-up step. The Yazen-market rule applies wherever Account facts mark it; Clínicas Dorsia keeps the body-promise bans.

### Account facts

Not written yet. Before step 5 a fresh hypothesis-generator round writes one bullet per company with people to send, in the form used since 2026-11-05 (company name in bold followed by a colon, dated facts with URLs, then "Use:" and "Never:"), and a web check that P1 people are still in post. `card --for messages` will not build while this section holds no company bullets.

## Outreach language

English only, every country (standing decision for `olena`, 2026-09-14). US spelling in our own text (program, organization, anonymized; `terminology-guardrails.md` §1.11). Readers are German, Dutch, Nordic, French, Spanish, Italian and Polish clinicians, pharmacists and founders reading in a second language: short sentences, one idea each, plain words, no idioms. A reply in another language is answered in English or handed to Vadim (Vadim 2026-12-14).

## Rules for steps 3-5

- **Sender and format.** Olena, English only. Connection request with no note. `message_max_chars: 900/700`: Message 1 up to 900 characters, Message 2 up to 700. Both are ceilings; a message ends when the pain, the fix and the question are in. `Olena` alone on the last line.
- **Message 1, in this order (Vadim 2026-11-18).** A line that could only be written to this company (from Account facts). The pain, about the method, never about the company's patients, clinicians or app. How FitXpress fixes it, as a mechanism, and what the company gets. One question. No call ask, no link, no price.
- **The pain (topics; the writer picks one per person and finds the words).** Weight-only follow-up between clinic visits: a scale shows how much was lost; it does not show how much of the loss was fat and how much lean mass. A body composition baseline at intake that remote check-ins cannot follow without a clinic visit. Weight entered by the patient at a remote check-in. Progress photos or scale photos with no measurement and no standard pose. Progress the patient cannot see in dated form. For `pharmacy`: the follow-up review the pharmacy's own prescribers or pharmacists run at a scheduled follow-up or a repeat prescription, built on a weight the patient entered and photos that differ in pose, framing and distance from one review to the next. Never say or imply that patients lie, cheat, misreport or quit; never criticize the company's clinicians, prescribers, app or clinics; never cite a regulator, payer, consumer test, court or press story.
- **The fix: mechanism and what they get (topics; vary per person).** Every Message 1 carries at least two mechanism items: a guided two-photo scan in the program's own app at intake and at each scheduled check-in; 80+ body measurements (waist, hip, chest, thigh, calf); fat and lean mass estimates beside weight; one timestamped record per scan through the API, linked by the program to the patient record; the care team (clinicians, dietitians, coaches) reviewing the dated check-ins; dated progress the patient sees in the program's app. Writers then add from: pose and framing guidance during capture; a Smart Scales weight estimate cross-checked against the program's own thresholds (`pharmacy` and `clinical` only); 3D Body Progress and 3D Goal Visualization on the Pro plan; web and mobile SDKs with supported iOS and Android integrations; no scanning hardware. What the company gets, one topic per person in its own terms: body composition between clinic visits without hardware; structured data for care-team review; progress views under its own brand; the record in its own patient files. A single clause naming only the input ("two photos") never passes.
- **"Check-in" means a scheduled remote check-in or follow-up** in the program, never a clinic visit itself.
- **The clinic method stays (MSG-4).** Where the company runs clinic assessments or a device, the message says once what the phone scan adds between them, in the page's terms: clinic methods stay wherever the protocol requires them. Never name a device, a maker or a measuring method (no DXA, BIA or scale brand), and never suggest the clinic method is wrong or should go.
- **Lean mass, precisely.** "Fat and lean mass estimates" or "body composition estimates" only. Never muscle, muscle loss, muscle preservation or sarcopenia; never imply the scan shows whether treatment protects muscle; never say GLP-1 medication causes lean mass loss. The page's lean-mass figure stays out of every message (Vadim 2026-12-14).
- **No decision support.** The scan never decides, supports or documents a decision on prescribing, eligibility, dosing, reimbursement or continuation. The Smart Scales cross-check is described only as the care team comparing the estimate with the entered weight against thresholds the program sets, with the decision staying with the prescriber or care team. Never say or imply that a scan meets, counts as or replaces any regulator's, professional body's or payer's requirement.
- **Medication wording.** "GLP-1", "GLP-1 program" and "weight-loss medication" only. No drug, brand, molecule or manufacturer name, no trial name. Person-first: "people living with obesity", never "obese patients".
- **Message 2.** A value line that continues Message 1's question. In `program` and `partnership`, the pilot design in its parts (next rule); in other lanes, the lane's Message 2 value. Then the compliance line, then the page URL https://3dlook.ai/fitxpress/for-glp-1-programs/ as plain text with a sentence around it that differs each time, then the call offer with https://meetings.hubspot.com/olena-kudriavtseva as plain text, last before `Olena`. Referral included. No call length or minutes. Up to 700 characters.
- **The pilot design in its parts, one goal, inside the 700 cap.** At most two short sentences, about 250 characters, naming four parts from the page. Who: a selected patient cohort, scanning at intake and at the scheduled check-ins. Against what: a comparable cohort that keeps the usual check-in flow, over an observation period agreed before the start. What is counted: two or three of scan completion at each check-in, data completeness and usefulness for care-team review, care-team review time per record, patient use of progress views, continued program participation against the comparable cohort; in `program`, continued participation is always one of them (the HYP-6 test). The decision: the agreed measures are reviewed together and the next deployment scope set from them. The pilot measures the effect: no message claims or implies that scanning raises participation, engagement or results. Never call it a trial, never imply it is free.
- **Continued participation: a marked test of HYP-6.** It appears only as a pilot measure in Message 2, against a comparison cohort. Never in Message 1, never as the pain, never as a promise, never as a statistic. The words retention and churn are banned.
- **Numbers only from this list.** "two photos" or "2 photos"; "80+ body measurements"; speed only as "under 45 seconds from the photos to structured results", as its own sentence where speed is the point; repeatability only as "For most evaluated measurements, repeated scans showed typical scan-to-scan differences of less than 1 cm.", at most once per pair, in `clinical` and `technical-integration`; "3DLOOK has worked with 100+ clients since 2016, including weight management programs."; "112,100 scans in 2025 across all 3DLOOK customers" as its own sentence; "One weight-management platform ran 34,000 scans in 2025." with no country, region or language attached, and never to a company in Yazen's markets (rule below). No accuracy percentage, error figure or weight-estimate figure; no lean-mass, market, prescription, reimbursement or medication figures; no integration time; no figures about the prospect (patients, clinics, revenue, downloads).
- **Prices.** No currency amount, plan or tier price in any message. "No integration fee" may appear once per pair, in Message 2 only (page). The Pro plan may be named only as where 3D Body Progress sits. A price question goes to the call.
- **Compliance line: exactly one per pair, in Message 2, never in Message 1.** By lane, verbatim:
  - `program`, `clinical`, `pharmacy`, `referral`: "FitXpress is not a medical device." It may be followed by the page's sentence "It supports remote progress tracking and clinician review; treatment decisions remain with the care team."
  - `partnership`, `technical-integration`: "In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR." `technical-integration` may add, as their own sentences, that 3DLOOK provides a DPA with Standard Contractual Clauses, that photos are deleted after processing or retained for up to 30 days under the customer's policy with blurring and face obfuscation, and that each scan uses a randomly generated identifier.
  The page's own GDPR wording ("customers are typically controllers") is never used. Nothing on hosting, transfers, encryption standards, the AI Act, health-data classification, HIPAA, SOC 2 or FDA in cold copy; replies use `compliance.md` §10 and legal@3dlook.me.
- **Data handling.** The program chooses which scans to compare and which views patients and the care team see; each scan comes back as a record the program owns and links to its own patient file. Never write or imply that FitXpress or 3DLOOK tracks, monitors or follows patients.
- **Out of cold copy:** anti-fraud live human validation (iOS and Android SDK only; its public name carries a word this campaign bans; replies only), real-time voice guidance (native apps in testing, `roadmap.md`), clothing detection, any 2027 feature.
- **Proof without names.** No 3DLOOK client is named, and nothing implies that any company on this list, or any competitor of theirs, uses FitXpress. The 34,000 line never carries a country, a region or "European".
- **The 34,000 line and Yazen's markets (Vadim 2026-12-14).** No message to a company whose weight program serves patients in Sweden, Norway, Denmark, the Netherlands, Spain or Germany carries the 34,000 line, in any lane or sub-segment. Those companies get "112,100 scans in 2025 across all 3DLOOK customers" as their scale proof. Step 2 marks them `yazen_market=yes`, and their Account facts bullets carry "Never: the 34,000 line".
- **Several people at one company.** Name the company in every Message 1. Never mention colleagues, other teams, a sister brand or a conversation that did not happen. Pains, questions, value points, easy outs and whole sentences may repeat between colleagues when they fit each person (Vadim 2026-11-20); at large groups the topic bank's quota applies to unit heads (Message angle). Identical Message 2 sentences at two different companies stay a hard gate check.
- **Unit heads at large groups (Vadim 2026-12-15).** They run one clinic, hospital, health center, region or site, or a country business outside the group's home market, and do not own the group's weight program. Message 1: the company named; one line on what a guided phone scan adds to remote follow-up in a weight program like the group's; one question about the person's own unit from the group's topic bank, never a bare question about who owns something. Message 2: a value line that continues that question and an easy out toward whoever owns the group's weight program or digital care, worded fresh for each person, then the compliance line, the page link and the call offer as the Message 2 rule orders them. Never suggest the person can buy, approve or roll out anything for the group; never suggest the group runs or plans a weight program at their unit, or that anyone at the group knows about the message; never describe their unit beyond their own profile line and Account facts. Heads of weight-adjacent clinical units in `clinical` keep this framing with that lane's question targets.
- **Never name one prospect in another prospect's copy.** A company's own brand and app may be named in its own copy.
- **Only new people.** Nobody `olena` has messaged before is in this campaign. At re-opened companies, copy never refers to earlier messages to the company or its people.
- **Owners, deals and figures.** Never mention funding, investors, owners, parents, acquisitions, mergers, revenue, patient numbers, clinic counts or ratings, for any company.
- **No body promises.** No appearance, shape or weight-loss promise, no before-and-after, no "results".
- **Former employers** may be named unless they are an account in this campaign, a competitor, a device maker, a pharma company or a banned term.
- **The use-case file is background.** Its hero line ("prove program ROI"), its "Smart Scales detects self-reported weight mismatch" line and its KPI list are not copy.
- **Word traps.** Never "objective" about our data (standardized, timestamped, structured, repeatable); no em or en dash; no "plus" as a connector; no "so" introducing a benefit; no corrective "X, not Y"; none of the hard-bans card words.
- **Writer notes and card instructions are not copy.** Lane notes, targets and rule sentences are never pasted; the quoted lines in these Rules are the only verbatim copy.
- **Message 1 gate.** Every message 1 carries at least one product specific from `proof-points.md` and one line that could only have been written to that company; each pair of messages cites at least one number. The gate recognizes "two photos", "2 photos", "body measurements", "body composition", "lean mass", "fat mass", "3D progress", "API" and "SDK" as product specifics, and "80+ body measurements", "2 photos", "two photos", "under 45" and "112,100 scans" as numbers. Referral people included.

## Anti-cases (where it does NOT work)

- **Customers with a contract:** Yazen, UK Meds, Healthyr, Erakulis, Zing Coach, Verv and the Mobile Tailor accounts (registry `existing_customer_excluded`), and any HubSpot closed-won account. Never targeted, never named.
- **Oviva:** declined 2026-08-27; out until at least February 2027 (Vadim 2026-10-07).
- **Hims & Hers group:** ZAVA (Germany, France, Ireland) and Juniper Germany (Eucalyptus purchase completed June 2026). US parent and a deal in the last 12 months. Any other target of a deal since about December 2025 is out too; acquirers stay in and their deals are never mentioned. Step 2 checks every row.
- **UK-HQ GLP-1 sellers with EU operations stay with `katerina`** (one company, one profile): Juniper, Voy, Numan, HeliosX (MedExpress Germany; it hires Spain-based doctors for its EU service, [job listing](https://www.jobera.com/job/heliosx-eu-telemedicine-doctor-german-speaking-bf3afd7f/)), Second Nature, Simple Online Pharmacy, Medino and the rest of `katerina`'s registry, their EU business included (Vadim 2026-12-14). **Route checks:** DoktorABC (operator may be UK-registered), Fernarzt (owner may be HealthHero, which `olena` holds from 2026-07-21; if so it stays here), Hirslanden (parent Mediclinic), LUX MED and Sanitas (parent Bupa): the row stays on `olena` where product decisions sit in Continental Europe.
- **Warm threads:** Mavie Work (interested reply 2026-10-19) goes to the reply kit, never a cold re-invite. People who declined or said maybe-later to `olena` stay out as people.
- **Pharma manufacturers and their affiliates:** out; they belong to a partner or clinical-trial conversation. **CROs and trial sites:** `fx-clinical-trials`.
- **Pharmacies that only dispense** (Vadim 2026-12-14): retail and mail-order chains that fill GLP-1 prescriptions written elsewhere, with no own or group prescribing and no follow-up program (Apotea, Meds, Dr. Max, Gemini, DOZ and similar), unless step 2 finds either.
- **At large health groups:** heads of unrelated divisions and units, M&A-only roles outside group business development, rank-and-file clinicians and store-level pharmacists FAIL; heads of individual units are in (Target buyer persona, Vadim 2026-12-15).
- **Boots Ireland** (UK parent; a possible `katerina` account): out of this campaign (Vadim 2026-12-15).
- **People located in the UK:** FAIL, whatever the company (Vadim 2026-12-15).
- **Compounding pharmacies, grey-market and "research peptide" sellers, and any site without an imprint, a named prescriber or a licensed pharmacy.**
- **Doctor marketplaces and booking platforms with no program of their own** (Doctolib, Docplanner and its brands such as Doctoralia, Jameda, ZnanyLekarz). Oladoctor is IN only if step 2 shows its own program with follow-up. SaludOnNet and Medon stay in (Vadim 2026-12-15).
- **Single-doctor practices, single-site clinics with no digital channel, franchise unit owners.**
- **Public hospitals, university clinics and public health services:** procurement cycle; private hospital groups' obesity centers stay in C. Clínica Universidad de Navarra, a private university clinic, stays in (Vadim 2026-12-15).
- **Any program or app that already ships a phone-camera body scan or has announced a scanning partner:** held for Vadim as competitive displacement.
- **Makers and distributors of scales, body-composition devices and imaging; DXA scan providers.**
- **Nutrition and coaching programs with no medication arm** (2026-10-07 territory), unless step 2 finds a GLP-1 program.
- **Insurers in an underwriting role** (2026-10-29 territory); only obesity programs run or funded by insurers are in E.
- **Programs for children or adolescents, pregnancy and postnatal programs.**
- **People and product decisions outside the EU, EEA and Switzerland;** Russia and Belarus excluded; Ukraine not in this brief.

## Vadim's standing decisions (already applied above)

1. **No headcount floor** (2026-09-29); the revenue floor is replaced for this campaign by the evidence floor in Sub-segment (accepted by Vadim 2026-12-14).
2. **`cap_per_group: 50` for every campaign, no waves** (2026-09-29): one closely.io import file. Large health groups included (Vadim 2026-12-15).
3. **A lane for every relevant function at an IN company** (2026-09-29); FAIL only for the wrong company, people who left, identity collisions and duplicates, along with this campaign's location and function rules.
4. **Former employers may be named; live 3DLOOK pages may be linked as they are** (2026-09-29), within the Rules' limits.
5. **No 3DLOOK client is named;** 112,100 scans as 3DLOOK-wide scale (2026-09-29); "3DLOOK has worked with 100+ clients" (2026-09-30).
6. **Message 1 asks, Message 2 calls,** every lane, referral included (2026-10-07).
7. **`olena`: English only, every country** (2026-09-14); `Olena` alone on the last line; calendar link in every Message 2.
8. **Companies without a contract may be re-contacted,** listed with their history; only customers with a contract stay out (2026-11-17).
9. **Message 1 explains the pain, the mechanism and what the buyer gets** (2026-11-18).
10. **Only new people for `olena`** (2026-11-19); repeats at one company allowed when they fit (2026-11-20).
11. **Plain links, no UTM, in messages** (2026-12-07).

## Validation criteria (Step 2 will check)

- **List size, one gate.** At least 40 companies verified IN → proceed to step 3. Fewer than 40 → stop and report to Vadim with `companies.csv`. Target 65-80 IN from about 110 candidates, across at least five sub-segments and 12 countries. Do not pad with single sites, marketplaces, grey-market sellers, device makers or nutrition programs without medication.
- **Each IN row shows:** product decisions in the EU, EEA or Switzerland; the three-part size floor (Sub-segment) with its evidence; a live GLP-1 or medical weight-loss program with follow-up beyond the first prescription (URL); not a customer; not a deal target since about December 2025; no phone-camera scan; not routed to another profile; `large_group` and `yazen_market` marked. A B row also shows own or group prescribing, or its own weight-loss program with follow-up (`b_basis`, with the URL); a pharmacy that only dispenses is OUT.
- **Row schema:** `company_name, website, linkedin_url, hq_country, hq_city, employees, revenue_estimate, fit_score_1_to_5, fit_reason, source_url, notes`, with `notes` carrying every Feature screen key.
- **Fit scores:** 5 = own GLP-1 program with own app or portal and a care team running repeat check-ins; 4 = online prescriber or pharmacy with refill reviews, or a clinic chain with remote follow-up; 3 = companion app without prescribing, corporate-health program, aesthetic or longevity chain with a structured program, or the size floor without $2M+ evidence.
- **Routing:** `validate-companies --campaign 2026-12-14-eu-glp1-programs --profile olena --write-routed` exits 0, and every "maps to no profile" warning is resolved in `companies.md`.
- **Registry and CRM:** `outbound-registry.py check --profile olena`, with `--waive-companies` only for the re-opens Vadim approves; HubSpot checked for closed-won (out) and open deals (shown with stage and owner).
- **People reachable:** each IN account has a program owner, clinical lead or pharmacy lead in Apollo or Sales Navigator; at least 200 people reach PASS across 40+ companies. Only people `olena` has never messaged count.
- **Relevant case:** the anonymized 34,000-scan weight-management line (never for `yazen_market=yes` companies) and the page's "including weight management programs". No nameable European reference; if a discovery call asks for one, that gap goes back to Vadim.
- **Large groups:** step 2 lists every `large_group=yes` row in `companies.md`; step 4 applies the large-group rule (Target buyer persona) under the 50 cap.
- **Hypothesis gate:** Vadim approved on 2026-12-14; the coordinator runs `hypothesis-gate --campaign 2026-12-14-eu-glp1-programs --stamp` before the list is built.

## Success metrics for this campaign

Baselines are `olena`'s own (`learnings.md` HYP-2); HYP-1 says a new angle alone does not promise more.

| Metric | Target | Basis |
|---|---|---|
| IN companies | 57 (58 verified at step 2, Boots Ireland out 2026-12-15); the plan was 65-80 | step-2 gate of 40 passed |
| Invites sent | about 220-260 (floor 200) | 146 PASS at the first validation (2026-12-15), plus about 75-110 heads of individual units at large groups under the 2026-12-15 decisions (most at Capio and Aleris); Capio may reach the cap of 50, about a fifth of all sends |
| Acceptance | ≥ 27.0% | `olena` 256/948 |
| Replied / accepted | ≥ 8.6% (about 5-6 replies on about 60-70 accepted) | `olena` 22/256 |
| Positive replies | ≥ 1 (stretch 3) | `olena` 2/157 = 1.3%, which predicts about 1 on 60-70 accepted |
| Qualified leads | ≥ 1 discovery call (stretch 2 at different accounts) | |
| Unit heads at large groups (test of Vadim 2026-12-15) | replied/accepted and positive/accepted for unit heads at large groups, each with its denominator, next to the other `referral` people | PPL-2: `referral` 21/475 replied |
| Concentration | share of sends at the largest group, reported | July: Terveystalo 39% of sends |
| Per sub-segment read | replied/accepted and positive/accepted for A-F, each with its denominator (B is about 5 companies, too few for a verdict) | HYP-4: no segment choice from past rates; clinical obesity care (C) is `[watch]` at 3/87 positive |
| HYP-6 test | `program` lane: replies that arrive after Message 2, over `program` Message 2s sent; ≥ 1 per 25 keeps the pilot-measure framing; 0 of 25+ adds it to HYP-6; under 25 sent, no read | Message 2 replied/sent 8/192 = 4.2% in pipeline v2 (MSG-1) |
| HYP-7 read | acceptance reported separately for invites sent after `olena`'s 2026-10-30 profile fix | |

## Learnings applied

- HYP-1: no target above `olena`'s baseline on the strength of the new page or the broader list.
- HYP-2: baseline for sender `olena` is accepted 256/948 (27.0%), replied 22/256 (8.6%), positive 2/157 (1.3%); every target above comes from it.
- HYP-4: sub-segments were not chosen or dropped on past reply rates (GLP-1 telehealth 72/576, online pharmacy 19/123, clinical obesity care 8/87 overlap); clinical obesity care stays at its share and is read separately as `[watch]`.
- HYP-6 (departure, marked test): no `weight-management`, `retention` or `virtual-care` lane; the new `program` lane is built on the page's check-in workflow. Continued program participation appears only as a pilot measure in Message 2 against a comparison cohort, read on `program` replies after Message 2.
- HYP-7: the campaign sends after `olena`'s 2026-10-30 profile fix; its acceptance is part of that read.
- HYP-3, HYP-5: not applicable (Australia, LatAm).
- PPL-1: every IN account gets a route-in below C-level (clinical operations, lead dietitian, coaching lead, obesity physician, pharmacy lead); C-level at groups over about 500 staff is `referral`, never P1 for title alone.
- PPL-2: non-buyers in relevant functions at IN accounts are `referral` PASS with an easy out picked from five targets. Heads of individual units at large groups are `referral` route-ins (Vadim 2026-12-15); their replies are read separately (Success metrics).
- PPL-3: no marketing, CRM, retention, growth or non-clinical operations; engineering only as `technical-integration`, at most two per company; partnerships and BD carry D and E.
- PPL-4: the titles block leads with the practitioner and clinical-program roles that gave most positive replies (dietitian, coaching lead, obesity physician, clinical operations, director of clinical programs).
- PPL-5 [watch]: no stale-contact filter; the Account facts round before step 5 re-checks that P1 people are in post.
- MSG-1: the strongest specifics (guided scan in their app, 80+ body measurements, fat and lean mass estimates, timestamped record) and a number go in Message 1.
- MSG-2 [watch]: the call ask stays in Message 2.
- MSG-3: `900/700` as in 2026-11-19, a ceiling with room for pain, mechanism and outcome.
- MSG-4: central here: the clinic method and the scale stay, answered once on the page's terms, never naming a device, maker or method.
- MSG-5 [watch]: the page URL in Message 2 is the forwardable item; the 2-pager stays in replies.
- MSG-6: compliance and platform questions are answered from `compliance.md`, never improvised.
- MSG-7: openers come from dated Account facts; no opener from a template that fits any provider. With 40-50 unit heads possible at Capio and Aleris, a topic bank per group with a quota keeps them off one skeleton (the lesson of the large referral pools in 2026-10-06 UK weight management and 2026-10-11 AU sport).
- HYP-6: `retention` is only the validator's tag for `clinical` people; no message takes a retention angle or uses the word.
- Departure from `icp-detail.md` §1/§2: the $2M+ revenue floor is replaced by an evidence floor (accepted by Vadim 2026-12-14), and retention, growth and member-engagement titles from §1 are not pulled (PPL-3, HYP-6).
- Departure from `icp-detail.md` §2 positioning: §2 is UK-priority BMI verification led through compliance and defensibility. Sub-segment B here is Continental pharmacies that prescribe through their own or their group's online doctors or run a follow-up program (Vadim 2026-12-14), approached through their follow-up review, with no compliance or defensibility lead (No decision support rule). §2's buyer Head of Compliance & Risk is not pulled by title; one found at an A or B account is `referral` (Target buyer persona gives the reason).
- Departure from `icp-detail.md` §5: §5 is pre-qualification at bariatric and metabolic clinics. Sub-segment C reuses its clinic types for remote follow-up between visits; pre-qualification is not offered.
- Departure from `icp-detail.md` §4: §4 is wellness rewards and verification at $5M+ health plans and employers. Sub-segment E reuses its organization types for corporate-health and insurer obesity programs, under the evidence floor in place of $5M+, with no rewards or verification angle.

## Open questions for Vadim (answered 2026-12-14)

1. **UK:** out, the EU business of UK-HQ sellers included; they stay with `katerina`.
2. **Size floor:** the evidence floor, accepted.
3. **Re-opens:** accepted; new people only, July's accepted-but-silent people not re-invited, Oviva and Mavie Work out. Terveystalo, Mehiläinen and Capio come back under the 50 cap, unit heads included (Vadim 2026-12-15).
4. **Yazen's markets:** its direct competitors stay in; the 34,000 line is not used for them (Rules).
5. **Sub-segment F:** in, under the body-promise bans.
6. **Language:** English only; non-English replies answered in English or handed to Vadim.
7. **Prices:** no currency figure; "No integration fee" at most once, in Message 2.
8. **Length:** `900/700`.
9. **The page link:** in every Message 2.
10. **The page's lean-mass figure:** out of copy.
11. **Page fixes (GDPR variant, encryption at rest):** not blocking; copy uses `compliance.md`. Whether they join the page-fix list is outside this campaign.

**Interpretations made in the 2026-12-14 revision (Vadim may narrow them; none blocks step 2):**
- The 34,000 rule covers every company whose program serves patients in Yazen's six markets, in every sub-segment, which keeps the call mechanical: no writer has to judge whether a clinic or employer program is a "direct" competitor.
- The large-group definition includes pharmacy chains with five or more pharmacies; their store pharmacists stay out.

**Interpretations made in the 2026-12-15 revision (Vadim may narrow them):**
- Heads of divisions or business areas that run related care (primary care, occupational health, digital care, specialist outpatient care) count as unit heads; heads of unrelated divisions stay out.
- "Public-sector contracts" means a division that runs a single public-sector contract (a contracted emergency hospital, for example). Primary care centers in a regional patient-choice system are units and stay in.
- Medicover's home market is unclear: its central functions are group level and its country businesses are units.

## Coordinator notes (outside every card)

- Of the WebSearch calls in step 1, 16 were used, and 3 more in the 2026-12-14 revision (sub-segment B and Irish programs). Every market figure above is context for the hypothesis and is banned or excluded from copy by the Rules.
- Desk leads in Sub-segment are unverified except where a source is cited; step 2 verifies every row and finds the rest from the country queries.
- The `### Account facts` placeholder is deliberate: a fresh round fills it before step 5, including "Never: the 34,000 line" on every `yazen_market=yes` company.
- Revision 2026-12-14: Vadim's decisions and the QC fixes from `workspace/_quality/outbound/2026-12-14-hypothesis-generator-eu-glp1-programs.md` applied; status approved.
- Revision 2026-12-15: Vadim's validation-checkpoint decisions applied (cap 50 at large groups, unit heads in, home market as group level, UK-located people out, Boots Ireland out, three companies kept); status stays approved (amended 2026-12-15). The scope hash changed, so the list needs a fresh stamp before re-validation.

## Sources

- Live page, fetched 2026-12-14 (HTTP 200, no redirect): https://3dlook.ai/fitxpress/for-glp-1-programs/; capture of record `workspace/pages/for-glp-1-programs/published-live-2026-12-10.md`; figures behind its problem block `workspace/pages/for-glp-1-programs/sources-problem-block.md`.
- Internal: `learnings.md` (2026-10-30), `CLAUDE.md`, `icp-detail.md` §1, §2, §4, §5, `fx-telehealth-weight-loss.md`, `fx-online-pharmacy-bmi.md`, `proof-points.md`, `accuracy-formulations.md` §1.2, `compliance.md` §1, §2, §9, §10, `competitors.md`, `roadmap.md`; the hypotheses of 2026-07-21, 07-22, 09-14, 10-07, 10-19, 11-19 (`olena`) and 2026-11-17 (`katerina`); `responses-summary.md` of 2026-07-21 and 2026-10-07; `olena-registry.json` and `global-company-registry.json` (2026-12-14).
- [Verbraucherzentrale NRW, test purchases 2-11 March 2026](https://www.verbraucherzentrale.nrw/pressemeldungen/gesundheit-pflege/wegovy-co-missbrauch-leicht-gemacht-118602)
- [Euronews, oral GLP-1 in German pharmacies from 1 September 2026](https://de.euronews.com/2026/09/01/abnehm-pille-wegovy-ab-september-apotheken) · [FoodNavigator, Germany first EU launch](https://www.foodnavigator.com/Article/2026/08/06/germany-first-to-launch-wegovy-pill/) · [Irish Times, 2026-12-06](https://irishtimes.com/health/2026/12/06/wegovy-weight-loss-tablets-to-be-available-in-ireland-from-january/)
- [service-public.gouv.fr, French reimbursement from 15 June 2026](https://www.service-public.gouv.fr/particuliers/actualites/A18932)
- [Helsana drug report 2026](https://www.helsana.ch/en/helsana-group/media-publications/communications/arzneimittelreport-2026.html) · [SVDE and ALLOB position paper, January 2026](https://svde-asdd.ch/wp-content/uploads/2026/02/2026_01_28_Positionspapier-Wegovy-Mounjaro.pdf) · [AGLA summary 2025 (Rosenfluh)](https://rosenfluh.ch/congressselection-2025-02/agla-empfehlungen-zur-adipositas-kombinationen-sind-aussichtsreicher)
- [Socialstyrelsen 2026](https://www.socialstyrelsen.se/contentassets/aec64ade7a8b4c3d990b78aba9d98252/2026-4-10197.pdf) · [Läkartidningen debate](https://lakartidningen.se/opinion/debatt/fokus-pa-business-hor-inte-hemma-i-varden/) · [Region Kalmar, Läkemedelsnytt 2026 nr 2](https://vardgivare.regionkalmar.se/globalassets/vard-och-behandling/lakemedel/lakemedelsnytt/2026/lakemedelsnytt-2026-nr-2---obesitas.pdf) · [varden.se, Supernormal](https://www.varden.se/behandling/61613-supernormal/28432-viktminskning-med-medicin) · [varden.se, Digidoktor](https://www.varden.se/behandling/61577-digidoktor/28425-medicinsk-viktminskning)
- [NL Times, 2026-06-24](https://nltimes.nl/2026/06/24/hundreds-thousands-dutch-use-ozempic-lose-weight-third-without-prescription) · [Dutch Review, weight-loss medication in the Netherlands](https://dutchreview.com/expat/how-to-get-weight-loss-medication-in-the-netherlands/)
- [Business Wire, Hims & Hers to acquire ZAVA (2025-06-03)](https://www.businesswire.com/news/home/20250603806947/en/Hims-Hers-Announces-Plans-to-Acquire-ZAVA-Accelerating-Major-European-Growth-Across-the-UK-Germany-France-and-Ireland) · [Barchart, Hims & Hers completes Eucalyptus acquisition](https://www.barchart.com/story/news/2251469/hims-hers-completes-acquisition-of-eucalyptus-expanding-access-to-comprehensive-clinically-backed-weight-management-care-in-germany)
- [MedUni Wien, July 2026](https://www.meduniwien.ac.at/web/en/about-us/news/2026/news-in-july-2026/supportive-measures-are-crucial-in-drug-based-obesity-treatment/) · [epocrates summary](https://www.epocrates.com/online/article/european-obesity-guideline-pair-glp-1s-with-nutrition-muscle-mental-health) · [EASO, obesity in older adults](https://easo.org/wp-content/uploads/2026/01/Obesity-in-older-adults_v3.pdf)
- [wartowiedziec.pl, Patient Ombudsman fines on online prescription services](https://wartowiedziec.pl/polityka-zdrowotna/79181-pol-miliona-zlotych-kar-dla-tzw-receptomatow)
- [Startuprise, Annette €2M](https://startuprise.co.uk/french-medtech-startup-annette-raises-e2m-to-provide-structured-glp-1-obesity-care-across-europe/) · [tech.eu, Holifya €2M](https://tech.eu/2026/09/01/italian-obesity-digital-clinic-holifya-raises-eur2m-to-scale-ai-supported-glp-1-care/) · [Sacra, Yazen](https://sacra.com/c/yazen)
- [apotheke adhoc, DocMorris and TeleClinic on weight-loss prescriptions](https://www.apotheke-adhoc.de/nachrichten/detail/markt/docmorris-mit-spickzettel-zur-abnehmspritze/) · [McCabes Pharmacy, medicated weight management service](https://www.mccabespharmacy.com/pages/medicated-weight-management-service) · [Irish Life Health, GLP-1 specialist weight-loss support program](https://www.irishlife.ie/blog/irish-life-health-glp-1-treatment-specialist-weight-loss-support-programme/)
- [Oladoctor](https://oladoctor.com/servico/tratamento-glp1-emagrecer) · [HeliosX EU doctor listing](https://www.jobera.com/job/heliosx-eu-telemedicine-doctor-german-speaking-bf3afd7f/) · [Webdoctor Ireland](https://webdoctor.ie/weight-loss-services/weight-loss-consultation/) · [SmartScripts](https://smartscripts.ie) · [myBMI](https://my-bmi.ie/treatment-plan) · [Lloyds Online Doctor Ireland](https://lloydsonlinedoctor.ie/pages/weight-loss)
