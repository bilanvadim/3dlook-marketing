# Bernardo Hernandez Bolano — Cofounder | CTO — Trainingym

## Context used
- Angle: technical-integration
- Hook: co-founder and CTO; Trainingym Manager modules reach the member app automatically
- Proof point: two photos, 80+ body measurements, SDK and API (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Bernardo,

In Trainingym, what a club sets in Manager reaches the member app automatically, and Manager already holds a body composition and physical-study record per member. A scan could add to that record.

FitXpress is an SDK step with an API. The member takes two photos on their own phone and gets 80+ body measurements and body composition estimates. Each scan returns one timestamped record through the API, in the same structure every time.

Where would a structured body record from a scan land in a member profile in Manager?

Olena

**Char count:** 545 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Bernardo,

On the build: we recommend the SDK together with the API. Pose validation runs in the SDK's capture layer, and the record returns to Manager through the API.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. For Trainingym's review, 3DLOOK provides a DPA with Standard Contractual Clauses. On 3DLOOK's side, each scan uses a randomly generated identifier.

Would a call on the integration make sense?
https://meetings.hubspot.com/olena-kudriavtseva

Olena

**Char count:** 543 / 700
