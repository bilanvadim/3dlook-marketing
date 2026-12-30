---
product: fitxpress
profile: katerina
market: global (CES 2027 attendees)
geo: any
created: 2026-12-29
status: approved
approved: 2026-12-29
flow: signal
rules: [common]
use_case: fx-wellness-rewards
cap_per_group: 50
message_max_chars: 900/600
referral_call: yes
calendar_link: https://3dlook.ai/meet-us/
learnings: 2026-10-30
people_source: CES app attendee lists of 2026-12-21 and 2026-12-28 (Asel), picks by the coordinator (strict pass and wide pass of 2026-12-29), LinkedIn URLs by Hlib (12-21 batch) and from Apollo name + company match (12-28 batch), Apollo data 2026-12-29
sibling_campaign: 2026-12-29-uk-ces-2027-app-mt
event: CES 2027, Las Vegas, January 6 to 9, 2027; 3DLOOK booth 55630, Digital Health area, Venetian Expo; everyone on this list is a registered attendee, none is an exhibitor
banned_terms: [UK Meds, UK-Meds, Yazen, Healthyr, Safariland, Burlington Medical, Jim's Formal Wear, Generation Tux, Tailoor, Redthread, Zing Coach, Verv, Erakulis, Novem Studio, Prism, Prism Labs, Bodygram, Size Stream, Fit:match, Mirrorsize, Bodd, Spren, ZOZOFIT, Styku, Fit3D, InBody, Evolt, Tanita, seca, Boditrax, Withings, Renpho, Oura, IDEASCANNER, NuraLogix, Resmed, ResMed, Respironics, recall, Wellhub, Therabody, Lemonaid, TTAM, bankruptcy, breach, Ronaldo, Metsera, Novo Nordisk, Mounjaro, Zepbound, Wegovy, Ozempic, Saxenda, Rybelsus, Victoza, semaglutide, tirzepatide, liraglutide, orforglipron, retatrutide, survodutide, compounded, GLP-1, obesity, obese, weight loss, weight-loss, lose weight, fat loss, muscle, sarcopenia, visceral, DEXA, DXA, BIA, bioimpedance, MRI, blood pressure, cholesterol, dialysis, kidney, CKD, children, child, kids, pediatric, reimbursement, reimbursable, CPT, Whitney, wrist, wrists, finger, fingers, ring, rings, ring size, smart ring, jewelry, watch band, screening, diagnose, diagnoses, diagnosis, diagnostic, detect, detects, detection, clinical-grade, medical-grade, clinically validated, clinically proven, sleep apnea, apnea, OSA, STOP-Bang, CPAP, mask, masks, snoring, snore, neck, FDA, HIPAA, SOC 2, compliant, certified, certification, accredited, guarantee, guaranteed, 100% accurate, accuracy, accurate, 3.5%, mean absolute error, MAE, fraud, fraudulent, anti-fraud, liveness, cheat, cheating, clothing detection, free trial, trial period, pilot, ECCwnRxn, churn, retention, ROI, before and after, before-and-after, transformation, anonymous, anonymized, not stored, no personal data, positioned as, AI-powered, CES app, attendee list, attendees list, list of attendees, networking list, registration, registered, your badge, your booth, saw you, noticed you, next week, tomorrow, this week, Christmas, New Year, holidays, conference, keynote, London, Circling back, Following up, Saw your post, I wanted to reach out, as discussed, we spoke, we discussed, our conversation, our call, reconnect, Thanks for connecting, thank you for connecting, for accepting, my name is, let me introduce, introduce myself]
sequence: single message (connection request with no note, one message on acceptance, no Message 2); Vadim 2026-12-29
base_hypothesis: 2026-12-22-uk-ces-2027-app-fx
---

# Outbound Hypothesis: 2026-12-29, CES 2027 attendees, third list: one message from Katerina (FitXpress)

- **Campaign:** `2026-12-29-uk-ces-2027-app-fx`; sibling `2026-12-29-uk-ces-2027-app-mt`. `-uk-` is only the profile label (`geo: any`).
- **Sender:** Katerina Galich, CEO (`katerina`). **Status:** approved 2026-12-29 (Vadim launched it); his checkpoint is the texts, before the import.
- **Base:** `2026-12-22-uk-ces-2027-app-fx/hypothesis.md`. Its Signal, lanes, boundaries, booth facts and banned terms all apply. This file holds only what differs.

> **Read this first.** Same people source and frame as the 12-22 campaign, with ONE change: there is a single message. CES opens on January 6, so a question first and an invitation two days later no longer fits. The one message carries the CES link, the pain and the fix for the person's segment, the booth invitation, the call alternative and the booking link.

## Vadim's decisions 2026-12-29

- «подивись чи аселя новий список під це збирала і якщо так давай запустимо все»: Asel's list of 28.12 is screened and the ready people go into campaigns now.
- «давай кампанії тепер з 1 одного повідомлення так як часу вже нема»: one message per person, no Message 2.
- «а може розширомо список»: a second, wider pass over the whole list added people from adjacent segments (rows marked "Wide pass 29.12" in the outreach sheet).
- Standing: other profiles' coverage is no reason to drop a CES attendee (2026-12-17); restricted accounts, existing customers and people Katerina already wrote to stay out.

## The single message

Built by `build_single.py` in the FX folder from one template per segment; nobody writes texts per person. Each template is the approved CES app text of 2026-12-22 (`messages/app-text.md`, variant A or B; the Mobile Tailor text for the MT sibling) with the generic product sentence replaced by that segment's pain and fix, in the words of the 12-22 lanes.

- Order: greeting; that we will both be at CES 2027 and the company's name; the pain (about the method) and the fix (mechanism and what the buyer gets); the booth question (the only question mark); the call alternative; https://3dlook.ai/meet-us/ alone; `Katerina`.
- Never how we know they attend. No drug, therapy area or weight-loss wording, no wrist or finger wording, no client names, no accuracy figures, no prices.
- Up to 900 characters (Vadim 2026-11-18 allows a raised cap per campaign).
- People who accept on or after January 8 get the call-only version (no booth sentence); the builder writes it as a second file for Hlib.

## People

`app-attendees.csv` (the outreach sheet's rows) and `sales-nav-raw/apollo-ces-app-2026-12-29.csv`. Decisions with one-line reasons: `decisions-single.md`. The mechanical gate and the validator agent of the two-message flow were not run: `outbound_pack.py check-messages` requires Message 1 and Message 2. The builder runs its own checks (length, banned terms, link last, one question mark, slots filled).
