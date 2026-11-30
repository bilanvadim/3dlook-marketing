# Clive Baker — Chief Technology Officer — Fitr

## Context used
- Angle: technical-integration
- Hook: SDK step entering the Fitr Client app and the custom builds
- Proof point: two photos, 80+ body measurements, SDK and API (proof-points.md); GDPR line (compliance.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Clive,

The Fitr Client app takes weight or measurements that a client types in, and a structured body record from a scan would be a new data type beside them.

FitXpress is an SDK with an API. The client takes two photos in the capture step, pose validation runs in the SDK's capture layer, and a record with 80+ body measurements and body composition estimates returns to the app.

How would a new SDK step enter the Fitr Client app and the Custom App builds?

Katerina

**Char count:** 474 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Clive,

The setup we recommend for the Fitr Client app and the custom builds is the SDK with the API. A scan carries a randomly generated identifier, and photos are deleted after processing or kept for up to 30 days under the customer's policy.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR, with a DPA that includes SCCs. Documents for review go through legal@3dlook.me.

I can walk through it on a call, or you could point me to the product owner of the client app.
https://meetings.hubspot.com/katerina-galich

Katerina

**Char count:** 602 / 700
