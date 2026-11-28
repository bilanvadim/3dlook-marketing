# Alba Chamizo Herrero — Head of IT Project Management Office — VivaGym

## Context used
- Angle: technical-integration
- Hook: VivaGym app plans by goal; Head of IT Project Management Office reviewing a new component
- Proof point: two photos, 80+ body measurements, API and SDK (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Alba,

The VivaGym app holds training plans by goal and intensity. A typed weight or a loose photo has no fixed structure, which makes it hard to receive as data. FitXpress is built as an SDK with an API.

The member takes two photos on their own phone and gets 80+ body measurements and body composition estimates. Each scan returns one timestamped record through the API, in the same structure every time.

Which review steps would a new SDK step in the VivaGym app go through on the IT side?

Olena

**Char count:** 504 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Alba,

For the review: the SDK with the API is the recommended setup. Pose validation runs in the SDK's capture layer, and the record returns through the API.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. For VivaGym's review, 3DLOOK provides a DPA with Standard Contractual Clauses. Documents go through legal@3dlook.me.

Would a call help? Or you can point me to whoever reviews new app vendors.
https://meetings.hubspot.com/olena-kudriavtseva

Olena

**Char count:** 533 / 700
