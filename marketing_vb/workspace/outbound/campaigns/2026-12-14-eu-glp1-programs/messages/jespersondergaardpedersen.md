# Jesper Søndergaard Pedersen — Head of Technology — Embla

## Context used
- Angle: technical-integration
- Hook: bio on distributed systems and integrations with national infrastructure; Head of Technology
- Proof point: two photos, 80+ body measurements, speed sentence (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Jesper,

Your bio mentions distributed systems and integrations with national infrastructure. Embla members track meals, weight and mood in the app, and none of those inputs gives body measurements.

The FitXpress scan runs in the app through web and mobile SDKs, from two photos. It returns 80+ body measurements, under 45 seconds from the photos to structured results.

How would a new SDK step enter the Embla app's check-in flow?

Olena

**Char count:** 443 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Jesper,

A new step enters through the SDK with the API as the recommended setup, and pose and framing checks run in the SDK's capture layer. Each scan comes back as one timestamped record through the API. In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR.

The technical summary is at https://3dlook.ai/fitxpress/for-glp-1-programs/ and legal documents come from legal@3dlook.me

If a call with your team is easier, it can be booked at https://meetings.hubspot.com/olena-kudriavtseva

Olena

**Char count:** 566 / 700
