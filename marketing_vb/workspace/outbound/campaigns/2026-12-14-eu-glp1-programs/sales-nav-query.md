# Sales Navigator pull — 2026-12-14-eu-glp1-programs

Profile: **olena** · generated 2026-12-14 from the hypothesis (```titles block).

**Pull by TITLE inside the company list, never by company alone.** A company-only
pull returns whole staff lists: 276 of 321 people (86%) on the 2026-09-28 EU export
and 72 of 98 on the UK one were never candidates, and the real buyers (CPO, Head of
Product, brand GMs) were missing from both.

## 1. Current company (58)

- Wellster Healthtech (GoLighter)
- TeleClinic
- Supernormal
- Digidoktor
- DrVikt
- Lipio
- Min Doktor
- Kry (Sweden / Norway)
- Sundly
- Viktenheten
- Modulate
- VIV-IQ
- MedFacilis
- Vikto
- Dr Alette
- ReceptOnline
- Dr.Dropin
- FIT for LIVET
- Endolet
- Embla
- Goodweigh (Fellos)
- Wellis
- Weight Doctors Nederland (Quole)
- Qare (Qare Shape)
- Holifya
- Oladoctor
- SaludOnNet
- Lumina Salud
- Balance (Metodo Balance)
- Webdoctor.ie
- SmartScripts
- myBMI
- Healthwave
- HealthHero Ireland
- Medilux
- DocMorris
- McCabes Pharmacy
- Boots Ireland
- The Body Clinic (NL)
- Confido (Estonia)
- Medon (Latvia)
- CUF
- Clinica Universidad de Navarra
- Quironsalud
- Medicover (Poland obesity clinic)
- EUC Klinika
- Aleris
- MedLife
- Capio (Sweden)
- Annette
- Holi
- Sidekick Health (incl. zanadio) — https://www.linkedin.com/company/sidekick-health
- Irish Life Health
- LUX MED
- Sanitas (Metodo Drop)
- Mehilainen (Eat Lighter program)
- Clinicas Dorsia
- De Gezichtskliniek

## 2. Current job title (55 titles)

Paste into «Current job title» (Boolean):

```
"Chief Executive Officer" OR "Founder" OR "Co-Founder" OR "Managing Director" OR "General Manager" OR "Country Manager" OR "Geschäftsführer" OR "Chief Medical Officer" OR "Medical Director" OR "Ärztlicher Leiter" OR "Directeur Médical" OR "Director Médico" OR "Direttore Sanitario" OR "Medisinsk direktør" OR "Medisch Directeur" OR "Dyrektor Medyczny" OR "Medicinsk chef" OR "Lääketieteellinen johtaja" OR "Chief Clinical Officer" OR "Clinical Director" OR "Head of Clinical Operations" OR "Director of Clinical Operations" OR "Head of Medical Operations" OR "Head of Clinical Services" OR "Head of Care" OR "Head of Patient Care" OR "Lead Physician" OR "Head of Obesity" OR "Head of Weight Management" OR "Head of Metabolic Health" OR "Head of Nutrition" OR "Lead Dietitian" OR "Head of Dietetics" OR "Head of Coaching" OR "Head of Health Coaching" OR "Head of Patient Experience" OR "Chief Product Officer" OR "Head of Product" OR "VP Product" OR "Product Director" OR "Product Lead" OR "Chief Digital Officer" OR "Head of Digital" OR "Head of Digital Health" OR "Head of Telemedicine" OR "Superintendent Pharmacist" OR "Chief Pharmacist" OR "Head of Pharmacy" OR "Head of Clinical Governance" OR "Chief Operating Officer" OR "Head of Partnerships" OR "Partnerships Director" OR "Head of Business Development" OR "Chief Technology Officer" OR "Head of Engineering"
```

Exclude:

```
NOT ("Engineer" OR "Developer" OR "Designer" OR "Recruiter" OR "Accountant" OR "Support" OR "Intern" OR "Assistant" OR "Scrum Master" OR "QA")
```

## 3. Export

Save the CSV into `workspace/outbound/campaigns/2026-12-14-eu-glp1-programs/sales-nav-raw/`, then:

```
scripts/outbound_pack.py next --campaign 2026-12-14-eu-glp1-programs
```
