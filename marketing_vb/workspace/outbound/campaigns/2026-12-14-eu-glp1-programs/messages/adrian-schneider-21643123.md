# Adrian Schneider — Chief Information Officer, CIO — TeleClinic

## Context used
- Angle: technical-integration
- Hook: CIO, formerly head of doctor experience; TeleClinic video consultations (Account facts)
- Proof point: two photos, 80+ body measurements, API (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Adrian,

You moved from head of doctor experience to CIO at TeleClinic. TeleClinic offers video consultations with doctors experienced in obesity, and at a repeat visit a typed-in weight is one number with no body measurements behind it.

FitXpress captures two photos with pose and framing guidance and returns 80+ body measurements, with fat and lean mass estimates beside weight. Each scan reaches the platform as one timestamped record through the API.

Where in the repeat-visit flow would that record need to land in TeleClinic's patient record?

Olena

**Char count:** 561 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Adrian,

The recommended setup is the SDK with the API, and pose and framing validation runs in the SDK's capture layer. The record arrives through the API and TeleClinic chooses where it sits in the patient record. In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. A random ID identifies each scan.

The integration summary is at https://3dlook.ai/fitxpress/for-glp-1-programs/ and documents go through legal@3dlook.me

If a call with your team helps, it can be booked at https://meetings.hubspot.com/olena-kudriavtseva

Olena

**Char count:** 603 / 700
