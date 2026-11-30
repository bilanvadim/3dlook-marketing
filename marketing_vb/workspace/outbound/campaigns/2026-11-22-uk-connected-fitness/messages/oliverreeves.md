# Ollie Reeves — Head of Software Development — The Bannatyne Group

## Context used
- Angle: technical-integration
- Hook: a new SDK step in the Bannatyne app next to B:Coached
- Proof point: SDK and API, 80+ body measurements, two photos (proof-points.md)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Ollie,

The Bannatyne app already carries tailored plans and workout tracking, and B:Coached is booked in it. Workout tracking records what a member does and cannot show the body change behind it.

FitXpress ships as an SDK with an API. The scan runs on the member's phone, two photos return 80+ body measurements and body composition estimates, and one timestamped record per scan lands in the member profile. It sits beside whatever the clubs already do at a visit.

How would a new SDK step find its place in the Bannatyne app's onboarding?

Katerina

**Char count:** 556 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Ollie,

For the integration, the recommended setup is the SDK together with the API. Pose validation runs in the SDK's capture layer, and Bannatyne designs its own consent and result screens. In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR, with a DPA that includes SCCs.

Each scan carries a randomly generated identifier. Documents for a security review go through legal@3dlook.me.

I can cover the rest on a call, or you could point me to whoever owns the app's onboarding. My calendar is below.
https://meetings.hubspot.com/katerina-galich

Katerina

**Char count:** 630 / 700
