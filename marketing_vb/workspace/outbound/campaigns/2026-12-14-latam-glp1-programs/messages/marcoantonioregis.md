# Marco Antônio Regis — CTO - Telemedicina Morsch — Telemedicina Morsch

## Context used
- Angle: technical-integration
- Hook: Telemedicina Morsch runs its GLP-1 service on the web; CTO and telemedicine software specialist (account facts, profile)
- Proof point: two photos, 80+ body measurements, API and SDK (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Marco Antônio,

Telemedicina Morsch runs its GLP-1 service on the web, with monthly online follow-up. In that follow-up, a weight the patient types in is the only structured number, and it says nothing about fat or lean mass.

FitXpress fits there as a web SDK: two photos with pose and framing guidance, then 80+ body measurements and fat and lean mass estimates back through the API. Each scan arrives as one timestamped record with a random identifier, which the platform links to its own patient record. No scanning hardware is involved.

Which part of your web stack would the capture step touch first, and where would the record land?

Kateryna

**Char count:** 653 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Marco Antônio,

On integration, the recommended setup is the SDK with the API. Photos are deleted after processing or retained for up to 30 days under the customer's policy, with blurring and face obfuscation. Documents go through legal@3dlook.me.

FitXpress supports remote progress tracking and clinician review; treatment decisions remain with the care team.

For a web flow like yours, the SDK sits in the capture step and the API returns the record. FitXpress has a page for GLP-1 programs at https://3dlook.ai/fitxpress/for-glp-1-programs/

Would a short call help? Calendar: https://meetings.hubspot.com/kateryna-boichuk

Kateryna

**Char count:** 640 / 700
