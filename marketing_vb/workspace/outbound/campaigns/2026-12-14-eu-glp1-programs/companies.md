# Target Companies — 2026-12-14-eu-glp1-programs

## Summary
- Total candidates: **90** (hypothesis target about 108). IN (fit 3-5, proceed to step 3): **58** (hypothesis target 65-80; gate 40). Not IN (fit 2, evidence missing, written to `companies-routed-out.csv` as low fit): **32**.
- Of the 58 IN rows, **26 are `IN`** (live program page with follow-up read, plus channel and a size signal) and **32 are `IN-provisional`** (program page exists and was read, but follow-up cadence or the size floor (c), 10+ employees / 2+ sites / published figure, is not yet evidenced; step 3 confirms headcount on LinkedIn). Both count for the 40 gate; the split is in `notes` as `status=`.
- Hypothesis fit: **medium**. Sub-segments A (telehealth) and the Swedish, Dutch, Irish and Spanish markets are well covered. B (pharmacies), D (companion apps), E (corporate health and insurers) and F fall far below target because no verifiable follow-up evidence was found; they are not padded.
- Gates run in this step: `hypothesis-gate` scope unchanged (stamp 2026-12-14T17:25:13Z); `search-health.py` exit 0 before searching; `web-verify.py verify` done (85 verified-live, 4 blocked, 1 dead); `validate-companies --write-routed` **exit 0** (58 proceed, 32 low-fit routed out, 0 routed to another profile, 0 errors, 5 warnings); `sales-nav-query` written (58 companies x 55 titles).

### Counts per sub-segment (candidates / IN / hypothesis target candidates / IN)
| Sub | Candidates | IN | Target cand. | Target IN |
|---|---|---|---|---|
| A telehealth | 41 | 35 | 40 | 30 |
| B pharmacies | 6 | 3 | 10 | 5 |
| C clinics | 16 | 11 | 15 | 10 |
| D digital programs | 11 | 3 | 18 | 13 |
| E corporate health / insurers | 12 | 4 | 13 | 7 |
| F aesthetic / longevity | 4 | 2 | 12 | 7 |
| **Total** | **90** | **58** | 108 | 65-80 |

### Counts per country (candidates / IN)
| Country | Candidates | IN |
|---|---|---|
| Austria | 2 | 0 |
| Czechia | 2 | 1 |
| Denmark | 5 | 3 |
| Estonia | 1 | 1 |
| Finland | 4 | 2 |
| France | 3 | 2 |
| Germany | 8 | 2 |
| Greece | 1 | 0 |
| Iceland | 1 | 1 |
| Ireland | 11 | 8 |
| Italy | 2 | 1 |
| Latvia | 1 | 1 |
| Lithuania | 1 | 0 |
| Netherlands | 8 | 5 |
| Norway | 1 | 1 |
| Poland | 3 | 3 |
| Portugal | 1 | 1 |
| Romania | 2 | 1 |
| Spain | 8 | 8 |
| Sweden | 19 | 16 |
| Switzerland | 6 | 1 |
| **Total (21 countries; 18 with an IN row)** | 90 | 58 |

Not covered at all: Belgium, Luxembourg, Hungary, Croatia, Slovenia, Slovakia, Bulgaria, Cyprus, Malta, Liechtenstein. No verifiable obesity-program provider surfaced in those markets in this run.

### `yazen_market=yes` on 37 of 58 IN rows. Step 5 never uses the 34,000 line for them.

## Large groups (`large_group=yes|unverified`)
Step 4 applies the 15-person cap and the group-level rule to these. IN groups (13):
- **Boots Ireland** (Ireland), large_group=yes, sub=B, status=IN-provisional
- **Medon (Latvia)** (Latvia), large_group=unverified (confirm site count), sub=C, status=IN-provisional
- **CUF** (Portugal), large_group=yes, sub=C, status=IN-provisional
- **Quironsalud** (Spain), large_group=yes, sub=C, status=IN-provisional
- **Medicover (Poland obesity clinic)** (Poland), large_group=yes, sub=C, status=IN-provisional
- **EUC Klinika** (Czechia), large_group=yes, sub=C, status=IN-provisional
- **Aleris** (Sweden), large_group=yes, sub=C, status=IN-provisional
- **MedLife** (Romania), large_group=yes, sub=C, status=IN-provisional
- **Capio (Sweden)** (Sweden), large_group=yes, sub=C, status=IN-provisional
- **LUX MED** (Poland), large_group=yes, sub=E, status=IN-provisional
- **Sanitas (Metodo Drop)** (Spain), large_group=yes, sub=E, status=IN
- **Mehilainen (Eat Lighter program)** (Finland), large_group=yes, sub=E, status=IN-provisional
- **Clinicas Dorsia** (Spain), large_group=unverified (confirm site count), sub=F, status=IN-provisional

Large groups among not-IN candidates (9; they become IN only if a program is found, then the same rule applies): Swiss Medical Network, Hirslanden, Schon Klinik, Centro Medico Santagostino, Terveystalo, Pihlajalinna, Regina Maria, Falck, Medbase.

Two rows carry `unverified (confirm site count)`: Medon and Clinicas Dorsia. Kry is marked `no` (digital only, no sites) and is borderline; Vadim to confirm.

## Company list: IN (fit 3-5)

| # | Company | HQ | Employees | Revenue | Fit | Sub | Status | Why fit | Source |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Wellster Healthtech (GoLighter) | Germany | not verified | not verified | 4 | A | IN | Doctor-led GLP-1 platform with medical follow-up; Weight Watchers coaching tie-up from September 2026; expanded to Sweden and France. | https://www.golighter.de/ |
| 2 | TeleClinic | Germany | not verified | not verified | 4 | A | IN | Online-doctor service with a long-term obesity pathway and apps on both stores; DocMorris group company. | https://www.teleclinic.com/ |
| 3 | Supernormal | Sweden | not verified | not verified | 5 | A | IN | Swedish digital clinic: medication-based weight program with follow-up, fully in its own app; 10,000+ users stated. | https://supernormal.health/ |
| 4 | Digidoktor | Sweden | not verified | not verified | 5 | A | IN | Doctor-led digital weight-loss program with an individual plan, free follow-ups and constant doctor chat; app on both stores. | https://digidoktor.se/ |
| 5 | DrVikt | Sweden | not verified | not verified | 4 | A | IN | Digital medication-based weight program built on regular follow-up; apps on the stores. | https://www.drvikt.se/ |
| 6 | Lipio | Sweden | not verified | not verified | 4 | A | IN | Digital specialist clinic for weight loss with GLP-1 treatment, a separate follow-up service and apps. | https://lipio.se/ |
| 7 | Min Doktor | Sweden | not verified | not verified | 4 | A | IN | Swedish digital care provider with a dedicated weight-loss service, dietitian contact and continuous follow-up. | https://www.mindoktor.se/hjalp-med-viktnedgang/ |
| 8 | Kry (Sweden / Norway) | Sweden | not verified | not verified | 4 | A | IN | Digital care provider with a weight-loss pathway: medical assessment, digital follow-ups, multi-professional team, Sweden and Norway. | https://www.kry.se/ |
| 9 | Sundly | Sweden | not verified | not verified | 3 | A | IN-provisional | Online weight-medication service: doctor review within 24 hours, then regular follow-up through health forms and doctor chat. | https://www.sundly.se/ |
| 10 | Viktenheten | Sweden | not verified | not verified | 3 | A | IN-provisional | Doctor, dietitian and physiotherapist weight program, 449 kr/month, follow-up by video or chat. | https://viktenheten.se/ |
| 11 | Modulate | Sweden | not verified | not verified | 4 | A | IN | Digital weight-loss program with doctor-led medication, dietitian follow-up and a connected Withings scale included. | https://www.modulate.se/ |
| 12 | VIV-IQ | Sweden | not verified | not verified | 3 | A | IN-provisional | Online weight-treatment plans with chat contact to the doctor for follow-up and dose adjustment. | https://www.viviq.se/ |
| 13 | MedFacilis | Sweden | not verified | not verified | 4 | A | IN-provisional | Swedish online weight-loss clinic with a weight program and apps; named by Läkartidningen among new Swedish online weight-loss companies. | https://www.medfacilis.se/ |
| 14 | Vikto | Sweden | not verified | not verified | 3 | A | IN-provisional | Prescription-based medical weight loss with regular follow-ups and support to keep the weight off. | https://vikto.se/ |
| 15 | Dr Alette | Sweden | not verified | not verified | 3 | A | IN-provisional | Medical weight program with continuous follow-up and support from staff who made the journey themselves. | https://www.dralette.se/ |
| 16 | ReceptOnline | Sweden | not verified | not verified | 3 | A | IN-provisional | Online doctor service with a weight-medicine program: doctor and health coach around the clock plus regular follow-up. | https://www.receptonline.se/ |
| 17 | Dr.Dropin | Norway, Oslo | 49 to 250 (sources disagree) | not verified | 4 | A | IN | Doctor-led medical weight loss with follow-up and a multidisciplinary team; also a nutrition add-on subscription. | https://www.drdropin.no/en/medical-weightloss |
| 18 | FIT for LIVET | Denmark | not verified | not verified | 4 | A | IN | One of Denmark's largest online medical weight-loss clinics: 39,000+ patient courses and regular follow-up. | https://fitforlivet.dk/ |
| 19 | Endolet | Denmark, Risskov | not verified | not verified | 3 | A | IN-provisional | Specialist-physician weight clinic in Risskov with online consultations, subscription and a client portal. | https://www.endolet.dk/ |
| 20 | Embla | Denmark | not verified | not verified | 4 | A | IN-provisional | Danish 100% online weight-loss clinic with an app; also launched in the UK, where the UK arm stays with katerina. | https://www.joinembla.com/ |
| 21 | Goodweigh (Fellos) | Netherlands | not verified | not verified | 4 | A | IN-provisional | Fellos label that combines medication with online coaching by doctors and lifestyle specialists, fully online. | https://www.goodweigh.nl/ |
| 22 | Wellis | Netherlands | not verified | not verified | 4 | A | IN-provisional | Dutch online treatment provider for weight loss with BIG-registered doctors and nutrition experts. | https://www.getwellis.com/ |
| 23 | Weight Doctors Nederland (Quole) | Netherlands | not verified | not verified | 4 | A | IN | Weight clinic network with a Weight Doctors app, GLP-1 pharmacotherapy and 360 degree nutrition coaching; 23 locations on site. | https://www.weight-doctors.nl/ |
| 24 | Qare (Qare Shape) | France, Paris (unverified) | not verified | not verified | 5 | A | IN | Online weight program compatible with GLP-1 treatment: weight-trained doctors, dietitian, nurse, psychologist, adapted-activity teacher. | https://www.qare.fr/shape |
| 25 | Holifya | Italy, Milan | not verified | not verified | 5 | A | IN | Italian digital obesity clinic since 2023 (doctors, nutritionists, nurses, coaches) that accompanies patients on GLP-1; raised EUR 2M in September 2026. | https://holifya.com/ |
| 26 | Oladoctor | Spain | not verified | not verified | 3 | A | IN-provisional | Telemedicine service with a GLP-1 support program: personalized follow-up and dose adjustment (ES, PT, IT, PL operation). | https://oladoctor.com/servicio/tratamiento-glp1-adelgazar |
| 27 | SaludOnNet | Spain | not verified | not verified | 4 | A | IN | Spanish health marketplace with its own supervised program: GLP-1, e-prescription and 5 months of medical follow-up. | https://www.saludonnet.com/programa-tratamiento-medico/perder-peso |
| 28 | Lumina Salud | Spain, Barcelona | not verified | not verified | 3 | A | IN-provisional | Barcelona online obesity clinic: GLP-1 with endocrinologist and psychologist follow-up, nutrition and exercise plans, app. | https://www.luminasalud.com/ |
| 29 | Balance (Metodo Balance) | Spain | not verified | not verified | 4 | A | IN-provisional | Spanish obesity platform with a clinical program, 20,000+ obesity consultations and a EUR 3M seed round; follow-up through a clinical app. | https://metodobalance.es/ |
| 30 | Webdoctor.ie | Ireland | not verified | not verified | 4 | A | IN | Irish online doctor with follow-up consultations and repeat prescriptions after 12 to 16 weeks. | https://www.webdoctor.ie/weight-management-services/ |
| 31 | SmartScripts | Ireland | not verified | not verified | 4 | A | IN | Irish online doctor with 60,000+ patients treated and doctors available for follow-up. | https://smartscripts.ie/ |
| 32 | myBMI | Ireland | not verified | not verified | 4 | A | IN | Irish weight-loss service with ongoing care: regular progress reviews and doctor and expert check-ins through the account. | https://my-bmi.ie/treatment-plan |
| 33 | Healthwave | Ireland | not verified | not verified | 3 | A | IN-provisional | Irish online pharmacy with managed weight-loss programmes: monthly doctor reviews, dietitian support and check-ins. | https://healthwave.ie/pages/weight-loss |
| 34 | HealthHero Ireland | Ireland | not verified | not verified | 4 | A | IN | Irish online GP service with a weight-management pathway and follow-up consultations at weeks 5 and 12. | https://www.healthhero.ie/patients/weight-management/weight-loss-injections |
| 35 | Medilux | Finland, Helsinki | not verified | not verified | 4 | A | IN-provisional | Finnish digital clinic focused on weight loss; medication always with doctor assessment and monitoring. | https://medilux.fi/lihavuuden-laakehoito/ |
| 36 | DocMorris | Switzerland, Frauenfeld (unverified) | not verified | not verified | 4 | B | IN | Pharmacy group with a Therapiebegleitprogramm for obesity patients and a sister online-doctor service (TeleClinic) that prescribes. | https://www.docmorris.de/ratgeber/adipositas/therapiebegleitprogramm |
| 37 | McCabes Pharmacy | Ireland | not verified | not verified | 4 | B | IN | Irish pharmacy group: online doctor consultation, then booked follow-up consultations in pharmacy (4 weeks, then 8 weeks on maintenance dose). | https://www.mccabespharmacy.com/pages/medicated-weight-management-service |
| 38 | Boots Ireland | Ireland, Dublin (unverified) | not verified | not verified | 3 | B | IN-provisional | Pharmacy chain with a pharmacy-based weight-loss treatment service including weight-check consultations. | https://boots.ie/health-pharmacy-advice/weight-loss-treatment |
| 39 | The Body Clinic (NL) | Netherlands | not verified | not verified | 4 | C | IN | Dutch medical weight-loss clinic chain: doctor and coach guidance online or at 12 clinics, 3,600+ reviews. | https://www.bodyclinic.nl/en/treatments/medical-weight-loss/injections/ |
| 40 | Confido (Estonia) | Estonia, Tallinn | not verified | not verified | 3 | C | IN-provisional | Private health center in Tallinn and Tartu with a weight-management package: monthly doctor follow-ups in the first 3 to 6 months, video consultation. | https://www.confido.ee/en/centres/weight-management/packages/weight-loss-with-medication/ |
| 41 | Medon (Latvia) | Latvia | not verified | not verified | 3 | C | IN-provisional | Latvian clinic network with a medically supervised GLP-1 weight program; doctor reviews habits at every visit. | https://medon.lv/en/svara-samazinasana |
| 42 | CUF | Portugal, Lisbon (unverified) | not verified | not verified | 3 | C | IN-provisional | Large private hospital group with a weight-loss consultation based on GLP-1 treatment and an obesity unit. | https://www.cuf.pt/marcacoes/consultas/medicina-geral-e-familiar-consulta-emagrecimento |
| 43 | Clinica Universidad de Navarra | Spain, Pamplona | not verified | not verified | 3 | C | IN-provisional | Private university clinic with an obesity area, pharmacological treatment and nutritional monitoring. | https://www.cun.es/en/our-professionals/medical-services/obesity-area/pharmacological-treatment |
| 44 | Quironsalud | Spain, Madrid (unverified) | not verified | not verified | 3 | C | IN-provisional | Largest private hospital group in Spain with obesity units; Valencia GLP-1 package includes 6 medical consultations and lab controls. | https://www.quironsalud.com/valencia/en/medical-services/obesity-unit |
| 45 | Medicover (Poland obesity clinic) | Poland, Warsaw | not verified | not verified | 3 | C | IN-provisional | Private health group with an obesity treatment clinic covering conservative and surgical care. | https://www.medicover.pl/szpital/chirurgiczne-leczenie-otylosci/ |
| 46 | EUC Klinika | Czechia, Prague (unverified) | not verified | not verified | 3 | C | IN-provisional | Czech clinic group with a 12-week reduction program and a GLP-1 program run with a doctor and a nutrition therapist. | https://euc.cz/media/6859/letak_dl_redukcni_program_ostrava.pdf |
| 47 | Aleris | Sweden, Stockholm (unverified) | not verified | not verified | 3 | C | IN-provisional | Nordic private health group; Aleris Malmo Arena lists medication-based weight loss. | https://www.varden.se/behandling/62036-aleris-specialistvard-malmo-arena/29181-viktminskning-med-medicin |
| 48 | MedLife | Romania, Bucharest | not verified | not verified | 3 | C | IN-provisional | Large Romanian private health group with an integrated obesity treatment center (bariatric surgeon, nutritionists, psychologists, post-op monitoring). | https://www.medlife.ro/centrul-de-tratament-al-obezitatii |
| 49 | Capio (Sweden) | Sweden | not verified | not verified | 3 | C | IN-provisional | Swedish hospital and clinic group; Capio S:t Göran runs medical lifestyle-based obesity treatment with or without obesity medication. | https://www.capio.se/ |
| 50 | Annette | France, Paris | not verified | not verified | 4 | D | IN | French GLP-1 companion app (AI plus clinicians) raised EUR 2M in December 2025; stores link on site. | https://www.annette.care/ |
| 51 | Holi | Poland, Warsaw | not verified | not verified | 4 | D | IN | Warsaw digital obesity clinic app with a 6-month program, dietitian chat and a EUR 3M seed round. | https://www.klinikaholi.pl/ |
| 52 | Sidekick Health (incl. zanadio) | Iceland, Reykjavik | 209 (LinkedIn) | not verified | 3 | D | IN | Digital therapeutics vendor with GLP-1 solutions and the zanadio obesity app in Germany; 209 staff on LinkedIn in an earlier campaign. | https://www.sidekickhealth.com/ |
| 53 | Irish Life Health | Ireland, Dublin | not verified | not verified | 3 | E | IN-provisional | Irish insurer with a GLP-1 specialist weight-loss support program for members since 1 April 2026 (GP assessment, follow-up care, dietetic support). | https://www.irishlife.ie/blog/irish-life-health-glp-1-treatment-specialist-weight-loss-support-programme/ |
| 54 | LUX MED | Poland, Warsaw | not verified | not verified | 3 | E | IN-provisional | Largest Polish private health group; offers a Program Zapobiegania i Leczenia Otyłości (PZiLO) for members. | https://www.luxmed.pl/ |
| 55 | Sanitas (Metodo Drop) | Spain, Madrid | not verified | not verified | 5 | E | IN | Insurer-hospital group with a 100% online obesity program (Metodo Drop): medical, nutrition, psychology, training; GLP-1 under supervision; usable with or without insurance. | https://www.sanitas.es/tienda-salud/obesidad/metodo-drop |
| 56 | Mehilainen (Eat Lighter program) | Finland, Helsinki | not verified | not verified | 3 | E | IN-provisional | Finnish private health group with a weight-management coaching program in its OmaMehilainen app, offered through occupational health. | https://www.mehilainen.fi/en/coaching-programmes/eat-lighter |
| 57 | Clinicas Dorsia | Spain | not verified | not verified | 3 | F | IN-provisional | Spanish medical-aesthetic and obesity clinic chain with a weight-loss program (injectables, psychological support and follow-up). | https://www.dorsia.es/ |
| 58 | De Gezichtskliniek | Netherlands | not verified | not verified | 3 | F | IN-provisional | Dutch aesthetic clinic chain with online ordering of weight-loss injections and unlimited doctor consultations in flexible plans. | https://www.degezichtskliniek.nl/ |

## Company list: not IN (fit 2, kept for the record; routed out as low fit)

| # | Company | HQ | Employees | Revenue | Fit | Sub | Status | Why fit | Source |
|---|---|---|---|---|---|---|---|---|---|
| 59 | Fernarzt | Germany | not verified | not verified | 2 | A | CANDIDATE | German online doctor; only a generic obesity article found, no weight-program page with follow-up. | https://www.fernarzt.com/ |
| 60 | DoktorABC | Germany | not verified | not verified | 2 | A | CANDIDATE | German online doctor with weight-loss pages; no follow-up program evidenced and the English site mentions London and England. | https://www.doktorabc.com/ |
| 61 | Doktor24 | Sweden | not verified | not verified | 2 | A | CANDIDATE | Swedish digital care with a "Modern medicinsk viktnedgång" page; page text carries no follow-up detail. | https://doktor24.se/digital-vard/viktnedgang/ |
| 62 | Doktor.se | Sweden | not verified | not verified | 2 | A | CANDIDATE | Swedish network with a weight clinic page ("viktmottagning"); follow-up not evidenced. | https://doktor.se/digital-vard/modern-viktnedgang |
| 63 | Medgate | Switzerland, Basel (unverified) | not verified | not verified | 2 | A | CANDIDATE | Swiss telemedicine group; no weight program page found on the live site. | https://www.medgate.ch/de-ch/index.php |
| 64 | Avimedical | Switzerland | not verified | not verified | 2 | A | CANDIDATE | Swiss online provider with a weight-loss injection landing page; site blocked to scripts, program detail not seen. | https://www.avimedical.com/en/services/ |
| 65 | Dokteronline | Netherlands | not verified | not verified | 2 | B | CANDIDATE | Dutch online-consultation service with prescribing doctors and a weight-loss page; no follow-up program evidenced. | https://www.dokteronline.com/ |
| 66 | Lloyds Online Doctor Ireland | Ireland | not verified | not verified | 2 | B | CANDIDATE | Irish online doctor and pharmacy brand with weight-loss tablets and injections; owner and follow-up not confirmed. | https://lloydsonlinedoctor.ie/pages/weight-loss |
| 67 | Inish Pharmacy | Ireland, Donegal (unverified) | not verified | not verified | 2 | B | CANDIDATE | Irish pharmacy with an online doctor consultation; no follow-up program seen. | https://www.inishpharmacy.com/pages/wegovy |
| 68 | Nederlandse Obesitas Kliniek | Netherlands | not verified | not verified | 2 | C | CANDIDATE | Dutch obesity clinic network (re-open); the domain in the registry now resolves to an unrelated Medtronic page, so the live site was not found. | https://nederlandseobesitaskliniek.nl/ |
| 69 | Swiss Medical Network | Switzerland | not verified | not verified | 2 | C | CANDIDATE | Swiss private hospital group with 19 clinics; no obesity program page found. | https://www.swissmedical.net/en |
| 70 | Hirslanden | Switzerland | not verified | not verified | 2 | C | CANDIDATE | Swiss private hospital group; an obesity center draws on the clinic but no GLP-1 program page was found. | https://www.hirslanden.ch/corporate/de/home |
| 71 | Schon Klinik | Germany | not verified | not verified | 2 | C | CANDIDATE | German private clinic group (15 clinics on site); no GLP-1 program page found. | https://www.schoen-klinik.de/ |
| 72 | Centro Medico Santagostino | Italy, Milan | not verified | not verified | 2 | C | CANDIDATE | Italian private outpatient group; no GLP-1 obesity pathway found. | https://www.santagostino.it/it |
| 73 | Liva Healthcare | Denmark, Copenhagen | 174 (LinkedIn) | not verified | 2 | D | CANDIDATE | Danish digital coaching provider; live pages show an NHS program and no GLP-1 product. | https://www.livahealthcare.com/ |
| 74 | FitForMe | Netherlands, Rotterdam | 143 (LinkedIn) | not verified | 2 | D | CANDIDATE | Supplements for bariatric patients; no GLP-1 program found on the live site. | https://fitforme.com/ |
| 75 | Yazio | Germany, Erfurt | 144 (Tracxn, Jun 2026) | not verified | 2 | D | CANDIDATE | Nutrition app; a separate GLP-1 app noted in a prior campaign was not found on the live site. | https://www.yazio.com/en |
| 76 | Lifesum | Sweden, Stockholm | 50-70 | not verified | 2 | D | CANDIDATE | Nutrition app; no GLP-1 product found. | https://lifesum.com/ |
| 77 | Fastic | Germany, Berlin | 51-100 (Startbase) | not verified | 2 | D | CANDIDATE | Fasting and nutrition app; no medication program confirmed. | https://fastic.com/en |
| 78 | Kilo Health | Lithuania, Vilnius | 500+ (group) | not verified | 2 | D | CANDIDATE | Health-app group; no GLP-1 product found on the live site. | https://dofasting.com/ |
| 79 | NUTRIADAPT | Czechia, Prague | 87 (LinkedIn) | not verified | 2 | D | CANDIDATE | Weight management clinic (nutrition); no medication program found. | https://www.nutriadapt.cz/ |
| 80 | Nutrimed | Greece, Athens | 79 (LinkedIn) | not verified | 2 | D | CANDIDATE | Nutrition clinic chain; no medication program found. | https://www.nutrimed.gr/el/ |
| 81 | Terveystalo | Finland, Helsinki | not verified | not verified | 2 | E | CANDIDATE | Largest Finnish private health group; no GLP-1 or weight program found in this run. | https://www.terveystalo.com/ |
| 82 | Pihlajalinna | Finland | not verified | not verified | 2 | E | CANDIDATE | Finnish private health group; no weight program found. | https://www.pihlajalinna.fi/ |
| 83 | Regina Maria | Romania, Bucharest | not verified | not verified | 2 | E | CANDIDATE | Romanian private health network; no weight program found. | https://www.reginamaria.ro/ |
| 84 | Falck | Denmark | not verified | not verified | 2 | E | CANDIDATE | Danish emergency and health group; no weight program found. | https://www.falck.com/ |
| 85 | Medbase | Switzerland | not verified | not verified | 2 | E | CANDIDATE | Swiss medical center group; no weight program found. | https://www.medbase.ch/en/ |
| 86 | Alan | France, Paris | not verified | not verified | 2 | E | CANDIDATE | Digital health insurer; no obesity program found. | https://alan.com/ |
| 87 | ottonova | Germany, Munich | not verified | not verified | 2 | E | CANDIDATE | Digital private health insurer; no obesity program found. | https://www.ottonova.de/ |
| 88 | Vhi | Ireland, Dublin | not verified | not verified | 2 | E | CANDIDATE | Irish insurer with store apps; no obesity program found. | https://www1.vhi.ie/ |
| 89 | Lanserhof (Lans / Sylt) | Austria, Lans | not verified | not verified | 2 | F | CANDIDATE | Medical resort with a residential GLP-1 injection management programme; no remote follow-up evidenced. | https://lanserhof.com/en/lanserhof-lans/medical-programs/weight-loss-injection-programme-lans |
| 90 | Mayrlife | Austria, Altaussee | not verified | not verified | 2 | F | CANDIDATE | Health resort with a GLP-1 and lifestyle integration program; residential, no remote channel evidenced. | https://www.mayrlife.com/en |
## Detailed notes (top 10 by fit and evidence)

Evidence rule: only what was read on the live site (curl, 2026-12-14) or in a cited search result. "Trigger" is a dated public fact usable for Account facts in a later round; none of it goes into copy except as the hypothesis rules allow.

### 1. Supernormal (SE, fit 5, yazen_market=yes)
- Website: https://supernormal.health/ | LinkedIn: not captured (step 3)
- Trigger: none dated found in this run.
- Tech hints: iOS and Android store links on the homepage; "helt digitalt, via appen".
- Why fit: Swedish digital clinic with a medication-based weight program, follow-up built in and its own app. "Över 10.000 har valt oss" gives a published scale. Program owner and clinical lead are clear targets. Sells in Yazen's market: no 34,000 line.

### 2. Digidoktor (SE, fit 5, yazen_market=yes)
- Website: https://www.digidoktor.se/ | Trigger: none found.
- Tech: app on both stores; varden.se lists free follow-ups and chat with the doctor.
- Why fit: doctor-led weight program with plan, follow-up and an app. Obesity is a stated focus. Org number on site.

### 3. Qare Shape (FR, fit 5, re-open)
- Website: https://www.qare.fr/shape | Trigger: Shape program page compatible with GLP-1 treatment (live 2026-12-14).
- Tech: 100% online program; team of weight-trained doctors, dietitian, nurse, psychologist, adapted-activity teacher; 125,000 reviews on the site.
- Why fit: a structured multi-professional remote follow-up is the exact shape of the page's use case. History: 14 people in 2026-07-21 incl. Access Santé, no reply; only new people.

### 4. Holifya (IT, fit 5)
- Website: https://holifya.com/ | Trigger: EUR 2M round announced 2026-09-01 (tech.eu).
- Tech: digital clinic since 2023; doctors, nutritionists, nurses, coaches; biomarker tracking (startupitalia / Forbes IT).
- Why fit: Italy's digital GLP-1 clinic with a team follow-up and fresh funding for scale. web-verify returned title; homepage closes connections to some clients, so re-check in step 3.

### 5. Sanitas Metodo Drop (ES, fit 5, large_group=yes, yazen_market=yes)
- Website: https://www.sanitas.es/tienda-salud/obesidad/metodo-drop | Trigger: Sanitas launched the digital obesity unit (redaccionmedica, date not read).
- Tech: 100% online program, three store links on the page; GLP-1 under medical supervision.
- Why fit: insurer-hospital group, but Drop is a dedicated digital program with its own owner. Parent Bupa (UK HQ): row stays on olena (hypothesis route check). Step 4 treats Drop owners as PASS (a) and branch roles as FAIL.

### 6. Weight Doctors Nederland / Quole (NL, fit 4, re-open, yazen_market=yes)
- Website: https://www.weight-doctors.nl/ | Tech: Weight Doctors app, GLP-1 pharmacotherapy, 360 nutrition coaching, 23 locations.
- Why fit: weight-specific network with an app and long program. Flag: the site names a "Mira 3D Bodyscan". If that is a phone scan it is competitive displacement (held for Vadim); the name suggests an in-clinic scanner. Check before step 5.

### 7. SaludOnNet (ES, fit 4, yazen_market=yes)
- Website: https://www.saludonnet.com/programa-tratamiento-medico/perder-peso
- Why fit: marketplace with its own supervised program: GLP-1, e-prescription, 5 months of medical follow-up, unlimited doctor contact, app link on page.

### 8. Wellster Healthtech / GoLighter (DE, fit 4, re-open, yazen_market=yes)
- Website: https://www.golighter.de/ | Trigger: Weight Watchers coaching partnership from 2026-09-01; expansion to Sweden and France (apotheke-adhoc, startbase).
- Why fit: German cash-pay GLP-1 platform with ongoing medical accompaniment. History: 9 people 2026-07-21, no reply. The group sits behind several brands; keep one company name in every row.

### 9. TeleClinic (DE, fit 4, yazen_market=yes)
- Website: https://www.teleclinic.com/ | Tech: apps on both stores. DocMorris group; DocMorris is B in this list, TeleClinic is its prescribing arm.
- Why fit: long-term obesity pathway wording on the homepage; 100,000+ reviews. Treat DocMorris and TeleClinic as two rows, one group, no duplicate pitch.

### 10. Annette (FR, fit 4, re-open)
- Website: https://www.annette.care/ | Trigger: EUR 2M round, December 2025.
- Tech: GLP-1 companion app, two store links; clinicians plus coaching.
- Why fit: a companion app that already tracks GLP-1 follow-up. History: 1 person, no reply.

## Excluded candidates and why
- Yazen, UK Meds, Healthyr, Erakulis, Zing Coach, Verv: contract customers (registry `existing_customer_excluded`). Not searched or listed.
- Oviva (olena; declined 2026-08-27, out until at least February 2027). Zanadio is covered under Sidekick Health in the list.
- Mavie Work: warm reply thread 2026-10-19, goes to the reply kit.
- Hims & Hers group: ZAVA (DE, FR, IE) and Juniper / Eucalyptus (DE). Not listed.
- UK-HQ sellers with EU arms stay with `katerina` (Vadim 2026-12-14): Juniper, Voy, Numan, HeliosX, Second Nature, Simple Online Pharmacy, Medino. Apomeds: its live FAQ page is UK-based (apomeds.com/uk), no German program found, treated as UK. M1 Med Beauty: UK business (London addresses on Trustpilot).
- Embla: kept (Danish HQ), only the Danish/EU business; its UK arm belongs to katerina.
- WW (Weight Watchers) DE/NL/BE/CH GLP-1 program: US-HQ parent, would belong to `nick`; also no medication of its own. Not listed.
- Pharmacies with no own prescribing and no weight program found (dropped from B, per Vadim 2026-12-14): Apotek Hjärtat (sales figures only), Kronans Apotek, Redcare Pharmacy, Galenica / Amavita, Apotek 1, Vitusapotek, Yliopiston Apteekki, Apotea, Meds, Dr. Max, Gemini, DOZ. Probes of their homepages found no program page; a prescribing arm or program found later would reopen them.
- Doctor marketplaces: Doctolib, Docplanner family: out by hypothesis.
- Not listed, no usable site: Reviderma (DNS dead), Optifit (connection closed), Mawendo (timeout). Doktor-Kliniken: homepage has no weight content. Göteborgskliniken (weight service page, no follow-up read) and Cavalio (bariatric surgery centre) were probed and left out.
- Nutrition-only: Naturhouse, RNPC, Dietplus, Metabolic Balance, Het 1 op 1 Dieet: out by hypothesis.
- Smartpatient: companion app run with a pharma partner (Novo Nordisk); pharma affiliate lane, out.
- LevaHealth: its live site is a chronic-pain clinic, no weight program.
- Clinique La Prairie: no GLP-1 program found.
- Hospital-owned and public obesity centers (University Hospital Zurich, MedUni Wien, Greek Prolamvano program): public, out by hypothesis.

## Coverage gaps / risks
1. **The list is 90 candidates, not 108, and 58 IN, not 65-80.** Sub-segments B, D, E and F are far below target (3, 3, 4 and 2 IN against 5, 13, 7 and 7). The cause is evidence, not search: most large health groups, insurers and nutrition apps showed no weight or GLP-1 program on their live sites, and I did not pad them in. Sub-segment A is the real list: 35 IN.
2. **Concentration.** Sweden has 16 IN rows and all of them are Yazen's direct market (`yazen_market=yes` on 37 of 58 IN). The Swedish rows are small online prescribers; headcount for most is not evidenced yet (`IN-provisional`). Spain 8 and Ireland 8 are next.
3. **32 rows are `IN-provisional`:** a program page was read, but follow-up cadence or the size floor (c) is not yet shown. Step 3 should confirm headcount on LinkedIn for these before they carry many people.
4. **Blocked from this VPS (web-verify):** Boots Ireland (403), EUC Klinika (JS shell), Mehilainen (JS challenge), Lifesum (JS shell). Boots Ireland, EUC and Mehilainen are IN rows resting on search-result evidence; Vadim or a residential check should open them. Embla's home page is also 403 to scripts (it passed web-verify, but the program evidence is from search and the App Store). Nederlandse Obesitas Kliniek: dead (domain now serves a Medtronic page): it is a re-open lead with no live site.
5. **Route and owner checks still open:** DoktorABC (England and London on its English site; not IN), Lloyds Online Doctor Ireland (owner), Boots Ireland (Irish operating company or UK Boots), Hirslanden (Mediclinic), LUX MED and Sanitas (Bupa, stay on olena per hypothesis), Embla (UK arm to katerina), HealthHero group (Fernarzt is part of it and already on olena).
6. **Weight Doctors "Mira 3D Bodyscan"** needs a one-minute check: phone scan means competitive displacement, in-clinic scanner means MSG-4 handling.
7. **Sidekick Health:** the older domain sidekick.health shows "Programs ended"; sidekickhealth.com is live with GLP-1 content. Confirm which entity is the active vendor and that it is not a pharma affiliate.
8. **LinkedIn URLs** are blank for 81 of 90 rows (not guessed). Step 3 pulls by company name; add URLs there.
9. **Account facts, deal check:** `deal=none-seen` only means no acquisition showed up in this run's searches. A fresh round before step 5 must re-check deals since about December 2025 (Hims & Hers precedent).
10. **Re-opens:** 25 companies with `olena` history appear. 12 are IN: Wellster Healthtech (GoLighter), Min Doktor, Dr.Dropin, Weight Doctors Nederland (Quole), Qare (Qare Shape), HealthHero Ireland, The Body Clinic (NL), Capio (Sweden), Annette, Holi, Sidekick Health (incl. zanadio), Mehilainen (Eat Lighter program). 13 are candidates only for now: Doktor24, Doktor.se, Medgate, Nederlandse Obesitas Kliniek, Liva Healthcare, FitForMe, Yazio, Lifesum, Fastic, Kilo Health, NUTRIADAPT, Nutrimed, Terveystalo. MediQuo (1 person in 2026-07-21) and Fernarzt-type brands without a program page were left out. Re-opens need `--waive-companies` at step 3; only people `olena` never messaged.
11. **Registry:** all IN names checked against `global-company-registry.json` and `olena-registry.json`: no other profile holds any of them; no contract customer is in the list. Re-opens need `--waive-companies` at step 3.
12. **Searches:** about 45 WebSearch calls; search-health green at start; no run of three empty results. Search results were summaries, so program evidence for most rows comes from curl on the company's own pages, not from the search text.
