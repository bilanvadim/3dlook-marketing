# Colm Campbell — Head of Engineering — The Gym Group

## Context used
- Angle: technical-integration
- Hook: head of engineering seat; a structured record reaching the member profile
- Proof point: two photos, 80+ body measurements, SDK and API (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Colm,

A member profile in The Gym Group app is built from goals and workouts, and those cannot show body change.

FitXpress fills that with an SDK capture step and the API: two photos on the member's own phone, pose validation inside the capture layer, and 80+ body measurements with body composition estimates returned as one timestamped record per scan. The company owns the record and designs the result screens.

Which service in the app's backend would take a new structured record per scan?

Katerina

**Char count:** 510 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Colm,

Each scan returns one structured record with a random identifier, ready for the member profile through the API, which is the recommended setup with the SDK. In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR, with a DPA that includes SCCs.

Photos are deleted after processing or kept up to 30 days under the customer's policy, with blurring and face obfuscation. Documents for review go through legal@3dlook.me.

I would welcome a call, or a pointer to whoever reviews new app vendors.
https://meetings.hubspot.com/katerina-galich

Katerina

**Char count:** 622 / 700
