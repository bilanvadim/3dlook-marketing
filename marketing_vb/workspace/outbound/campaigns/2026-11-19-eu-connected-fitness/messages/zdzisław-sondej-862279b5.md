# Zdzisław Sondej — Wicedyrektor IT ds Technologii — Benefit Systems SA

## Context used
- Angle: technical-integration
- Hook: Zdrofit+ redesign, enterprise architecture and cloud focus
- Proof point: SDK, API, two photos, 80+ body measurements

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Zdzisław,

The Zdrofit+ app was redesigned in November, with simpler access to workouts and the calendar. For enterprise architecture, a new step in it raises the question of where the logic lives.

A typed weight or an unmeasured photo cannot show where the body changed. At 3DLOOK we built FitXpress to add a scan. Two photos from the member's phone return 80+ body measurements and body composition estimates. The SDK runs inside the app, and the API returns one timestamped record per scan to Benefit Systems.

Would you place such a step through the SDK in the app, or through the API from the backend?

Olena

**Char count:** 617 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Zdzisław,

We recommend both: the SDK in the app and the API for the record. Pose validation runs in the SDK's capture layer.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. 3DLOOK provides a DPA with Standard Contractual Clauses.

I can go through the architecture on a short call. Or you can point me to whoever reviews new app vendors.
https://meetings.hubspot.com/olena-kudriavtseva

Olena

**Char count:** 472 / 700
