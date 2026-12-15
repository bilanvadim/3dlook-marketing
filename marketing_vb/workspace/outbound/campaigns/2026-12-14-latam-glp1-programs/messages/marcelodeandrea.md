# Marcelo De Andrea — Sub Jefe de Ingeniería de Software — Hospital Italiano de Buenos Aires

## Context used
- Angle: technical-integration
- Hook: path from team lead to deputy head of software engineering at Hospital Italiano
- Proof point: SDK with API, random identifier, photo handling (card tech lane)

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
Hi Marcelo,

Spotted your path from development team lead to deputy head of software engineering at Hospital Italiano.

A remote check-in that holds only a typed weight leaves the care team without body composition between visits, and a capture step means another integration to maintain. FitXpress offers web and mobile SDKs with supported iOS and Android integrations. The patient takes two photos, and the API returns one timestamped record per scan with 80+ body measurements and fat and lean mass estimates.

Which part of the hospital's patient portal would host a photo capture step, and who would own it?

Kateryna

**Char count:** 622 / 900

## Message 2 — Value + demo call (+5 дней, если нет ответа)
Hi Marcelo,

The recommended setup is the SDK with the API. Pose and framing validation runs in the SDK's capture layer, and each scan uses a randomly generated identifier. Photos are deleted after processing or kept up to 30 days under the program's policy, with blurring and face obfuscation.

FitXpress supports remote progress tracking and clinician review; treatment decisions remain with the care team.

The page about FitXpress for GLP-1 programs is https://3dlook.ai/fitxpress/for-glp-1-programs/

Documents for review go through legal@3dlook.me, and if a technical call helps, you can pick a time at https://meetings.hubspot.com/kateryna-boichuk

Kateryna

**Char count:** 664 / 700
