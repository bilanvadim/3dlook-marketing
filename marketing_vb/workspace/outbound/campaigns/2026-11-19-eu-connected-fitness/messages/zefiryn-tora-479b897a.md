# Zefiryn Tora — Dyrektor IT ds. Technologii Online — Benefit Systems SA

## Context used
- Angle: technical-integration
- Hook: Zdrofit+ club pass and QR flow, online store and POS rollout at NEONET
- Proof point: SDK, API, two photos, 80+ body measurements

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Zefiryn,

Zdrofit+ allows members to buy a club pass and open the gates by QR code. A scan step in the same flow would be one more onboarding step to place.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress as an SDK for that. Two photos return 80+ body measurements and body composition estimates, and one timestamped record per scan goes back through the API.

Where would an SDK step sit in the Zdrofit+ onboarding, before or after the first workout is chosen?

Olena

**Char count:** 527 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Zefiryn,

Either position works with the SDK and API setup we recommend. Pose validation runs in the SDK's capture layer, and each scan uses a randomly generated identifier.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. Photos are deleted after processing or kept up to 30 days under the company's policy.

More at https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/ and a short call can settle the details. Or you can point me to whoever reviews new app vendors.
https://meetings.hubspot.com/olena-kudriavtseva

Olena

**Char count:** 610 / 700
