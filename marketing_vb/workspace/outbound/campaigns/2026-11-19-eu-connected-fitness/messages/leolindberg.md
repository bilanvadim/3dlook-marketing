# Leo Lindberg — CTO — EVO Fitness

## Context used
- Angle: technical-integration
- Hook: EVO runs membership, access and PT on its own web systems, with Min side as the member account
- Proof point: web SDK, two photos, 80+ body measurements (card Facts)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Leo,

EVO Fitness runs membership, access and PT on its own web systems, with Min side as the member's own account. That makes Min side the place where a body record could sit.

A typed weight cannot show where the body changed. FitXpress adds a scan through the web SDK: the member takes two photos on their phone, and the results are 80+ body measurements and body composition estimates. Each scan comes back as one timestamped record through the API, with pose and framing guidance during capture and no hardware in the centres.

How would a new SDK step best enter a member's web flow, as a page in Min side or as a separate link?

Olena

**Char count:** 644 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Leo,

For a web SDK step, the recommended setup is the SDK with the API. Pose validation runs in the SDK's capture layer, and each scan returns one record.

In most enterprise deployments, the customer acts as the data controller and 3DLOOK acts as the data processor under GDPR. For EVO's review, 3DLOOK provides a DPA with Standard Contractual Clauses, and each scan uses a randomly generated identifier on 3DLOOK's side. Documents go through legal@3dlook.me.

The product page has the SDK detail.
https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/

I can show the flow on a call, or you can point me to whoever owns Min side.
https://meetings.hubspot.com/olena-kudriavtseva

Olena

**Char count:** 698 / 700
