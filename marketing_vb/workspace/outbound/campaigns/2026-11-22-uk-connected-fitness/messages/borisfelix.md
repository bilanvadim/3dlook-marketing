# Boris FELIX — Director of Engineering — EvolveYou

## Context used
- Angle: technical-integration
- Hook: adding an SDK step to the live EvolveYou app and the path of a record
- Proof point: SDK and API, 80+ body measurements, two photos (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Boris,

The EvolveYou app shows progress photos beside rep and workout history. A photo carries no measurement, and a typed entry depends on the member filling it in.

FitXpress ships as an SDK with an API. The scan runs on the member's phone, two photos return 80+ body measurements and body composition estimates, and one timestamped record per scan arrives in the member profile. The member chooses to take it.

How would a new SDK step enter onboarding in a live app like EvolveYou?

Katerina

**Char count:** 499 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Boris,

The recommended setup is the SDK with the API, and pose validation runs in the SDK's capture layer. In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR, with a DPA that includes SCCs.

Photos are deleted after processing or retained for up to 30 days under the customer's policy, with blurring and face obfuscation, and each scan carries a randomly generated identifier. Documents go through legal@3dlook.me.

I can cover the rest on a call, or you could point me to whoever runs the app's onboarding. My calendar is below.
https://meetings.hubspot.com/katerina-galich

Katerina

**Char count:** 659 / 700
