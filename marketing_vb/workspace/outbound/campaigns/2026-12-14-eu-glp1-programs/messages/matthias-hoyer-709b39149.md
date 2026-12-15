# Matthias Hoyer — Chief Technology Officer — TeleClinic

## Context used
- Angle: technical-integration
- Hook: moved from VP of Engineering to CTO at TeleClinic; video consultations and prescriptions in the app
- Proof point: two photos, 80+ body measurements, speed sentence (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Matthias,

You moved from VP of Engineering to CTO at TeleClinic, where video consultations run in the app. In any video consultation, body data beyond typed-in weight needs a capture step in that app.

FitXpress is a guided two-photo scan. It returns 80+ body measurements, under 45 seconds from the photos to structured results. Fat and lean mass estimates arrive beside weight, as one timestamped record per scan.

How does TeleClinic review a new data processor before it goes into the app?

Olena

**Char count:** 504 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Matthias,

The review pack covers the SDK with the API, and pose and framing validation runs in the SDK's capture layer. In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. Photos are deleted after processing or kept up to 30 days under the customer's policy.

The overview is at https://3dlook.ai/fitxpress/for-glp-1-programs/ and documents come from legal@3dlook.me

A call with your engineers can be booked at https://meetings.hubspot.com/olena-kudriavtseva

Olena

**Char count:** 541 / 700
