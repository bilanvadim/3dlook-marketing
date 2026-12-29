# Product roadmap and feature status (claims gate)

Source: the company's Q3 2026 quarterly update (internal, read 2026-11-11). The full digest with
numbers and accounts is in the private repo (`3dlook-marketing-private/board/2026-q3/`). This file
lists only feature status and how to write about each feature.

**Rule:** copy describes as available only what is in the "Live" column. Anything "ready for
release", "in testing" or "planned" is either left out or phrased as coming ("is being added",
"in development"), never in the present tense as a capability. When a status changes, update
this file in the same commit as the copy that uses it.

## Feature status as of 2026-10-21 (MT rows corrected by Vadim 2026-11-27; anti-fraud live human validation Live 2026-12-03)

| Area | Feature | Status | How to write about it |
|---|---|---|---|
| FitXpress | Admin panel: photo-deletion date, failed-scan messages | Live | OK as a capability |
| FitXpress | Anti-fraud live human validation (iOS/Android SDK) | **Live** (Vadim 2026-12-03: «лайвнес є, можна додавати»). History: ready for release on 10-21; Vadim 11-11 and 11-18 said it would be live before the BMI-verification page ships | OK as a capability in the present tense. **Public name: "anti-fraud live human validation"** (Vadim 2026-12-03: «краще назвати її анті фрод лайв хʼюман»), not "liveness" or "prompted-action liveness". The BMI page drops «Coming soon» from this card. Web SDK coverage is not confirmed: the row names iOS/Android, so do not say it runs in web flows until product confirms |
| FitXpress | Anti-fraud ratio validation | Planned Q4 2026 | Don't claim |
| FitXpress | Clothing Detector / clothes detection in the API | Retrain + API planned Q4 2026. Vadim 11-11: live by the conference | Keep the 2026-10-07 safer wording from `tech-spec.md` until release is confirmed; no payload flags, classes or "prompts the user" |
| FitXpress | Android SDK on devices without a gyroscope | Planned Q4 2026 | Don't promise "any Android device" beyond the current wording |
| FitXpress | Weight-prediction accuracy baseline | Q4 2026 (R&D) | **Overridden by Vadim 2026-12-03 («давай точність предікта повернемо»):** the weight figure may be published in the approved page wording from `proof-points.md`, "approximately 3.5% mean absolute error under evaluated conditions". No other weight numbers; when R&D publishes the baseline, this row changes again |
| FitXpress | Body-composition validation vs a reference device (EU research lab, 100+ people) | Lab opening; first report Dec 2026 | Lab story needs the CEO's OK; no fat % until the report |
| FitXpress | Clinical validation study | Not started | Don't mention as running |
| FitXpress | Height verification, DEXA reference data | Moved to 2027 | Don't claim or imply |
| MT + FX | Real-Time Pose Validation (RTPV) | Live | Approved wording in `tech-spec.md` |
| MT + FX | RTPV 2.0 (new flow) | **Mobile Tailor widget: Live** (Vadim 2026-11-27: «новий флоу вже є. то роадмап відстає»; onboarding with gender/height/weight, alone or with a friend, phone-on-table guide, live pose overlay, clothing confirmation). FitXpress SDKs: internal testing as of the Q3 update, not reconfirmed | Don't name "2.0" publicly. MT: OK to show and describe the flow |
| MT + FX | Real-time voice guidance during capture | **Live in the SDK** (Vadim 2026-12-29: «голосові підказки вже є в сдк. то мови додадуть»). Was: web ready, iOS/Android in testing (Q3 update) | OK as a capability in the present tense, web and native. Only the additional languages are coming, see the next row |
| MT + FX | RTPV 2.0 SDK release: voice-guidance languages | Customer email Wed 2027-01-06, go-live Wed 2027-01-20 (Whitney, #customer-success, 2026-12-17). Built-in voice packs: US English, UK English, Italian, French, Spanish, German, each in a male and a female voice. Any other language needs translations supplied by the customer; without them the flow falls back to US English | Whitney 2026-12-17: can be used in sales and marketing materials. Sales decks and customer emails: OK now. Public pages and posts: write it as a capability only after go-live; before that phrase as coming. Say "voice guidance in six languages: US and UK English, Italian, French, Spanish and German, with male and female voices". Don't promise other languages as built in: "other languages can be added with customer-supplied translations". Don't name "2.0" publicly |
| MT + FX | Localization versioning, updated measurement guides | Planned Q4 2026 | Don't claim |
| Mobile Tailor | Widget redesign, pre-populated widget fields, "Scan now" in admin | Live | OK |
| Mobile Tailor | Logo in emails (company logo in the scan-link email template) | **Live** (Vadim 2026-11-27: «лого в листах також є») | OK |
| Mobile Tailor | Welcome-screen customization | Ready for release, not live (not reconfirmed 2026-11-27) | Don't claim yet |
| Mobile Tailor | Widget localization (languages) | Planned Q4 2026 | Don't claim multi-language widget |
| Mobile Tailor | Data-deletion settings | Planned Q4 2026 | Don't claim |
| Wrist | Wrist measurement as a separate product | Final stage of development; anchor client live since Sep 2026 | Approved homepage wording (SDK, under 10 s; 2026-10-22) stands. No accuracy figures publicly |
| Wrist | Public wrist API + SDK with docs; web demo for Sales | Planned Q4 2026 | No "public docs" or "self-serve" until release |
| Fingers | Finger Measurement; data collection (100 people) → POC | **Beta** on the new homepage (text approved with Whitney; Vadim 2026-12-28) | Publicly use only what the new homepage says: a finger measurement in millimeters from one photo of the hand, with a standard card in the photo for scale, mapped to the customer's ring sizes. Always say beta. No accuracy figures, no "ring sizing" as a product name, no other capabilities. Outbound to ring buyers only per approved hypothesis |
| Head | Data audit, demand check, accuracy test → product or feature decision | Research | Not a product. No public claims |
| Company | SOC 2 | Readiness for an audit is a goal | Unchanged: "working toward a SOC 2 Attestation Report; not certified" (`compliance.md`) |

## Company priorities Q4 2026 – Q1 2027 (for content planning)

- **Wrist:** product demo and SDK for customers; first customer beyond the anchor client (pilots).
- **Fingers:** prove ring sizing works (POC); talk to smart-ring and jewelry buyers.
- **Head:** decide product vs feature after an accuracy test; first demand checks in protective headwear.
- **FitXpress:** EU research lab, body-composition baseline vs a reference device, then an external validation partner; weight accuracy.
- **Core body tech:** body accuracy update to production.
- **Company:** data rights documentation; SOC 2 audit readiness.

Quarterly strategist: "особые точки" for the social plan = release dates of the items above once
product confirms them, plus the December lab report. No dates on this list are public commitments.
