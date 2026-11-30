# Milan Juza — Chief Technology Officer — The Gym Group

## Context used
- Angle: technical-integration
- Hook: CTO seat; a new SDK step at the app's onboarding (Account facts use 1)
- Proof point: two photos, 80+ body measurements, SDK and API (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Milan,

The Gym Group app collects goals and motivations at onboarding and keeps workouts in a history. Neither can show the body change behind a goal.

FitXpress adds an SDK capture step to the app: two photos on the member's own phone, pose validation inside the capture layer, and 80+ body measurements with body composition estimates returned as one timestamped record per scan through the API. The result screens follow The Gym Group's design and the company owns the record.

Where in the onboarding flow would a new SDK step enter most cleanly?

Katerina

**Char count:** 564 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Milan,

The SDK with the API is the setup we recommend, and each scan returns one structured record to the member profile. In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR, with a DPA that includes SCCs.

The DPA carries a UK Addendum where UK GDPR applies. Photos are deleted after processing or kept up to 30 days under the customer's policy, with blurring and face obfuscation, and each scan uses a randomly generated identifier.

I would welcome a call, or a pointer to whoever owns the app roadmap if vendor review starts there.
https://meetings.hubspot.com/katerina-galich

Katerina

**Char count:** 664 / 700
