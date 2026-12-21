# Sales Navigator pull — 2026-12-21-us-glp1-provider-map

Profile: **hlib** · generated 2026-12-21 from the hypothesis (```titles block).

**Pull by TITLE inside the company list, never by company alone.** A company-only
pull returns whole staff lists: 276 of 321 people (86%) on the 2026-09-28 EU export
and 72 of 98 on the UK one were never candidates, and the real buyers (CPO, Head of
Product, brand GMs) were missing from both.

## 1. Current company (58)

- Belle
- Mochi Health
- Fridays
- EOS
- FuturHealth
- Zealthy
- Remedy
- Mevo Health
- MyStart
- Pallas
- yourEra
- Ozari
- Clume Health
- Fierce Health
- Claya
- HealthiCare
- ElixaMD
- Bon Health
- Corsica Health
- Harbor (Arbor Health)
- Newself
- Calibrate
- Found
- Ivim Health
- Pomegranate Health
- Fitish (Fitish RX)
- Amble
- Ondra
- Sunlight
- Rixa
- Brello
- Alan
- Trimi
- TrimRx
- Willow
- Gala
- CoreAge Rx
- Polly
- ReadyRx
- Novi
- Nolu
- FormBlends
- Factor Health MD
- Nucore Health
- BloomMD
- beyondMD
- Cabana
- Heros Health
- Henry Meds
- OrderlyMeds
- Yucca
- Fifty410
- Coby
- Good Life
- Ivy
- Sprout
- Wellorithm
- Measured

## 2. Current job title (45 titles)

Paste into «Current job title» (Boolean):

```
"Founder" OR "Co-Founder" OR "Chief Executive Officer" OR "President" OR "Chief Medical Officer" OR "Medical Director" OR "Associate Medical Director" OR "Chief Clinical Officer" OR "Lead Physician" OR "Obesity Medicine Physician" OR "Lead Nurse Practitioner" OR "VP of Clinical Operations" OR "Director of Clinical Operations" OR "Head of Clinical Operations" OR "Clinical Operations Manager" OR "Director of Clinical Programs" OR "Clinical Program Manager" OR "Head of Clinical" OR "Head of Patient Care" OR "Director of Patient Care" OR "Head of Care Delivery" OR "Director of Care Delivery" OR "Head of Weight Management" OR "Director of Weight Management" OR "General Manager" OR "Head of Nutrition" OR "Director of Nutrition" OR "Lead Dietitian" OR "Head of Coaching" OR "Director of Health Coaching" OR "Coaching Manager" OR "Chief Operating Officer" OR "Chief Product Officer" OR "VP of Product" OR "Head of Product" OR "Director of Product" OR "Product Lead" OR "VP of Partnerships" OR "Head of Partnerships" OR "Director of Partnerships" OR "Head of Business Development" OR "Director of Business Development" OR "Head of Provider Network" OR "Chief Technology Officer" OR "Head of Engineering"
```

Exclude:

```
NOT ("Engineer" OR "Developer" OR "Designer" OR "Recruiter" OR "Accountant" OR "Support" OR "Intern" OR "Assistant" OR "Scrum Master" OR "QA")
```

## 3. Export

Save the CSV into `workspace/outbound/campaigns/2026-12-21-us-glp1-provider-map/sales-nav-raw/`, then:

```
scripts/outbound_pack.py next --campaign 2026-12-21-us-glp1-provider-map
```
