# Nandy Rubí Merino Amaral — Jefe de Desarrollo Prestacional - TI — Clinica Anglo Americana (Peru)

## Context used
- Angle: technical-integration
- Hook: head of care-services IT development at Clinica Anglo Americana, beside the deputy GM
- Proof point: 80+ body measurements, API (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Nandy Rubí,

At Clinica Anglo Americana, a weight typed at a remote follow-up gives the patient file one number and no body composition. A scan step fixes that if its data reaches the file in a usable form.

FitXpress returns one timestamped record per scan through the API, with 80+ body measurements and fat and lean mass estimates from two photos. The clinic links each record to its own file. Web and mobile SDKs cover the capture screen, with pose and framing guidance during capture.

Which system at the clinic would receive a scan record first, and who maps its fields?

Kateryna

**Char count:** 590 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Nandy Rubí,

The SDK with the API is the setup we recommend, and the record keeps a random identifier instead of a patient name. Photos are deleted after processing or kept up to 30 days under the client's policy, with blurring and face obfuscation. Every scan record gets a random ID.

FitXpress supports remote progress tracking and clinician review; treatment decisions remain with the care team.

Our GLP-1 programs page is at https://3dlook.ai/fitxpress/for-glp-1-programs/

If a technical call helps, pick a slot: https://meetings.hubspot.com/kateryna-boichuk

Kateryna

**Char count:** 578 / 700
