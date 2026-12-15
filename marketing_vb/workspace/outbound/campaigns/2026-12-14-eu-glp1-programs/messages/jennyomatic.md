# Jenny Håkansson — Director of Engineering — Min Doktor

## Context used
- Angle: technical-integration
- Hook: moved from senior software engineer to Director of Engineering at Min Doktor; app is where patients meet the treatment team
- Proof point: two photos, 80+ body measurements, under 45 seconds from the photos to structured results (Facts you may cite)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Jenny,

You grew from senior software engineer to Director of Engineering, and the Min Doktor app is where patients and the treatment team meet.

A weight typed in by the patient gives a new check-in step little structured data. Photos with no standard pose cannot be compared between visits.

FitXpress is an SDK with an API. A guided two-photo capture with pose and framing guidance gives one timestamped record per scan for the app to link to the patient record. It returns 80+ body measurements, under 45 seconds from the photos to structured results.

How would a new capture step enter the digital return visit flow in your app?

Olena

**Char count:** 644 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Jenny,

The recommended setup is the SDK with the API, and pose and framing validation runs in the SDK's capture layer.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. Where applicable, a DPA that incorporates Standard Contractual Clauses is provided by 3DLOOK. The identifier on each scan record is randomly generated.

Documents for vendor review go through legal@3dlook.me, and the integration details sit at https://3dlook.ai/fitxpress/for-glp-1-programs/ for your team.

I can go through the capture flow with you on a call, and my calendar is at https://meetings.hubspot.com/olena-kudriavtseva

Olena

**Char count:** 685 / 700
