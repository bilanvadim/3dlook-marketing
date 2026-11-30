# Peter Williams — Chief Technology Officer — AICE Technology

## Context used
- Angle: technical-integration
- Hook: a phone camera already sits in one 10XU product; the WithU plan-end check-in as the entry point
- Proof point: two photos, 80+ body measurements, SDK and API (proof-points.md); GDPR line (compliance.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Peter,

A phone camera is already part of one 10XU product, which makes a scan step in the WithU app familiar ground. A lift log and a plan-end check-in hold training data and questionnaire answers, and body data would be a new structured record.

FitXpress is an SDK with an API. The member takes two photos in the capture step, pose validation runs in the capture layer, and a record with 80+ body measurements and body composition estimates returns to the member profile.

Which route would a structured record take to the member profile in the WithU app?

Katerina

**Char count:** 571 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Peter,

For the WithU app the setup we recommend is the SDK with the API. Every scan returns one structured record under a randomly generated identifier, and photos are deleted after processing or kept for up to 30 days under the customer's policy.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR, with a DPA that includes SCCs. The DPA carries a UK Addendum where UK GDPR applies, and documents go through legal@3dlook.me.

I can walk through the flow on a call, or you could point me to whoever owns the member app.
https://meetings.hubspot.com/katerina-galich

Katerina

**Char count:** 650 / 700
