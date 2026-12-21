---
qc_date: 2026-12-21
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-21-us-glp1-post-likers/messages/ (_batch-all.md, _batch-add-2026-12-21-all.md) + workspace/outbound/campaigns/2026-12-21-uk-glp1-post-likers/messages/_batch-all.md
track: outbound
artifact_type: messages
product: fitxpress
total_score: 11/20
total_score_uk: 15/20
status: failed
status_uk: good
scored: against card-messages.md + _profiles-*.md; gate (US 0 hard / 1 soft, UK 0 / 0) taken as fact
coordinator_review: pending
---

# QC Report - message-sequencer - US + UK GLP-1 post-likers (slots) - 2026-12-21

**US (31 people): 11/20, failed.** **UK (3 people): 15/20, good.**
Earlier runs: free-form US list 9, then 11; first slots test 12.

**Recommendation:** no regeneration. Every defect is one slot on a named person, and replacements are below. 17 of 31 US people and 2 of 3 UK people have a must-fix.

## Scores

| # | Category | US | UK | Max |
|---|----------|----|----|-----|
| A | Adherence | 3 | 4 | 5 |
| B | Factual accuracy | 2 | 3 | 5 |
| C | Brand & tone | 2 | 3 | 3 |
| D | Format & structure | 2 | 2 | 3 |
| E | Output quality | 2 | 3 | 4 |
| | **Total** | **11** | **15** | 20 |

## What was asked to be checked

- **Program unclear.** Shelley (Buoy) and Daniel (Longevity Center Amelia Island): neither Message 1 claims a program. Shelley's question skips the program itself, although the campaign rule says Message 1 asks about it. Daniel's M2 calls the link «The program page». His opener has a separate, serious problem (must-fix 1).
- **Channel partners** (Jeff, DJ, Michael Wasef, Steve): none is said to treat patients. All four openers have a must-fix: three pin scale-only follow-up on the partner's product or clients, and DJ's makes a market forecast. DJ and Michael also promise a partner page that does not exist.
- **Company claims against the account facts:** one contradiction (Teladoc), flat claims with no source (Direct Meds, Klinic, Trillium, Mercy Health), and apps the facts do not mention (Obeva, Trillium, Profusions, Curate Health, Genwell).
- **Post-hook cap:** the provider map opens 4 of the 19 eligible messages (limit 8). No tracked-like wording.
- **Clean on numbers and names:** 80+, two photos, under 45 seconds, 100+, 112,100 and 34,000 are all in allowed forms. No client, competitor, drug or price.
- **No row needed:** marcio-griebeler, megan-higgins-pa, hannah-holtzman, kuldeep-singh.

## What was wrong

### A. Adherence - US 3, UK 4
- **11 of 31 US M2s have no new value point.** Three referral M2s contain only an easy out (stacy, dylan, genna). Eight repeat M1 (ambreen, chantel, tvij, sarah-omodele, gretchen, leon, michael-wasef, lindsay). The rule asks for a point Message 1 did not use.
- **DJ:** the post hook carries a forecast that is not in the topic line.
- **Speed example used as copy** (akash, sarah-abdullah). The sentence is the prompt's rule-12 sample, and speed is not the point for either reader.
- UK: all three M1s use the card's weight-only pain in nearly the card's own words. Not listed as a fix, because the companies differ.

### B. Factual accuracy - US 2, UK 3
- **Reads as if the prospect already runs FitXpress:** ambreen, chantel, tvij, andre, lindsay, casy, michael-wasef; UK thomas and caroline.
- **Teladoc:** «the visible data is mostly entered weight». The account fact says its page describes connected devices.
- **Page described as something it is not:** «partner view», «partner page», «marketplace angle», «programs and their partners». The live copy (2026-12-10) addresses programs only.
- **Lindsay M2** puts member scans into employer account reviews. The pack bars routing body data to employers.

### C. Brand & tone - US 2, UK 3
- **Daniel's opener** uses his father's missed heart disease as the bridge to a sales pitch. It also hints that the scan catches what medicine misses.
- No banned words, dashes or presumed-knowledge openers.

### D. Format & structure - US 2, UK 2
- US: `_summary-add-2026-12-21-all.md` is missing. Four `proof` fields name a number the copy does not contain: tvij and casyburnsed (112,100), chantel (100+), leonhodesmd (34,000).
- UK: `_summary-all.md` tells Vadim that Caroline's pair carries the «34,000 scans fact». It does not, and that number is barred for UK programs.

### E. Output quality - US 2, UK 3
- M1 questions are specific and answerable. M2 is thin: usually one sentence of value beside a fixed block of about 250 characters.
- **Dylan** is a pharmacist in compounding R&D and is written to as an app product manager.

## Must-fix

| person_id | slot | defect | replacement |
|---|---|---|---|
| consultdrk | M1 opener | His father's missed heart disease used as a sales bridge | Your headline mentions telemedicine and nationwide licensing. In a remote visit, weight is often the only body measure on hand, and it says little about fat and lean mass. |
| lindsay-gilreath-25290732 | M2 value | Member scans offered as material for employer account reviews; repeats M1 | Waist, hip and thigh measurements give a member something to see change in, and pose guidance helps keep each capture on the same standard. |
| lindsay-gilreath-25290732 | M1 product | Reads as live in the 9amHealth app | FitXpress could add a standardized scan from two photos to what members already record in the 9amHealth app, returning 80+ body measurements and dated views they can compare scan to scan. |
| genna-sorget | M1 opener | «mostly entered weight» contradicts the account fact (connected devices) | Teladoc Health's weight management services reach members through health plans and employers. In remote follow-up, weight by itself says little about fat and lean mass. |
| genna-sorget | M2 value + ask | No value point; «Otherwise» lands after the compliance block | value: Each scan comes back as one timestamped record through the API, for the care team to review. If another team runs weight management at Teladoc Health, a pointer to them is welcome. / ask: Would a short call be useful for you or that team? |
| dylan-patel-rph-700091210 | M1 opener | Written to an app product manager; he is a pharmacist in R&D | Ro Body is a weight-management membership with provider support and tracking. In remote weight care, progress between provider touchpoints often comes down to the weight a member enters. |
| dylan-patel-rph-700091210 | M1 question | Assumes he sits with the Ro Body product team | From the pharmacy side at Ro, do you know whether the Ro Body team looks at body composition between check-ins? |
| dylan-patel-rph-700091210 | M2 value + ask | No value point; «that area» and «it» refer to nothing | value: Ro Body could show members dated progress under its own brand, with the scan embedded through web and mobile SDKs. If another team owns that side of Ro Body, a pointer to them would help. / ask: If Ro Body is part of your work, would a short call make sense? |
| stacy-jones-2990a5178 | M1 opener | «over a long stretch after surgery» is not in the account facts; pain pinned to Mercy | Your headline talks about lifelong patient transformations in bariatric care. In the stretches between visits, follow-up often rests on the scale alone. |
| stacy-jones-2990a5178 | M2 value + ask | No value point; opens on «this» with nothing before it | value: Pose and framing guidance helps keep each at-home scan on the same standard, with no scanning hardware. If someone else runs remote follow-up at Mercy Health, a pointer to them would help. / ask: Would a short call about bariatric follow-up make sense? |
| ambreenmolitor | M2 value | States the views already sit in the LifeMD app; repeats M1 | Web and mobile SDKs would put guided capture inside LifeMD's own flow, with no scanning hardware. |
| chantel-miladinovic-b31270160 | M2 value | States the views already live in the clinic's app; repeats M1 | Licensed providers would see fat and lean mass estimates beside weight at each check-in, and clients need no scanning hardware. |
| tvij | M1 product | «inside the Obeva app» reads as live; no app in the account facts | FitXpress would add a guided scan from two photos at intake and at each scheduled check-in, returning 80+ body measurements and fat and lean mass estimates beside weight, with a timestamped record per scan the doctors can review. |
| tvij | US compliance line (script) | HIPAA line sent to an India-based company; account fact: never treat it as a US company | Remove the line for this person in the script (coordinator decision, not a writer slot) |
| andre-c-a07a6b20b | M1 opener | States as fact that Direct Meds follow-up is «a single scale number» | Direct Meds takes people through an online assessment and clinician review before treatment starts. In online weight loss care, what follows is often one scale number per check-in. |
| andre-c-a07a6b20b | M1 product | Present tense reads as live under the Direct Meds brand | FitXpress could add a guided two-photo scan to each check-in. People would see dated progress under the Direct Meds brand, backed by 80+ body measurements. |
| colleen-papadeas-pharmd-5b06558 | M1 opener | Flat claim that scale weight is all Klinic's practitioners can see | Klinic connects patients with independent practitioners for GLP-1 care. When follow-up is spread across many practices, scale weight is often the only measure they share between visits. |
| casyburnsed | M1 opener | Flat claim about how Trillium measures progress | Trillium Meds connects people across all 50 states with independent licensed providers. In remote weight care, progress between provider touchpoints often rests on the weight a person types in. |
| casyburnsed | M2 value | «inside Trillium's own app» reads as live; no app in the account facts | Web and mobile SDKs would keep the capture inside Trillium's own flow, with no scanning hardware to ship. |
| jeff-boyes-56925b5 | M1 opener | Pins scale-only follow-up on Evolution Nutrition's users; the product has client tracking | Your bio says a product is tracked at every step until it reaches the patient, where the record ends. From there, follow-up in nutrition practice often comes down to scale weight, which says little about fat and lean mass. |
| steve-sood-729559394 | M1 opener | Tells the CEO his GLP-1 template has a gap | Your bio describes Wizlo as one operating layer for digital clinics. In GLP-1 follow-up generally, what a clinic sees between check-ins is often scale weight, which says little about fat and lean mass. |
| michael-wasef-m-d-993b44166 | M1 opener | Pins scale-only follow-up on his client brands | Your bio calls Wasef Health the clinical backbone for digital health companies. In virtual weight care, the record between consults is often scale weight alone. |
| michael-wasef-m-d-993b44166 | M1 product | «gives those brands» reads as if his clients use FitXpress | The telehealth brands you support could add a guided scan from two photos through FitXpress, with 80+ body measurements and fat and lean mass estimates beside weight, as a timestamped record your physicians can review. |
| michael-wasef-m-d-993b44166 | M2 link | No partner page exists | What a care team sees after each scan is shown at {page} |
| djvdv | M1 opener | Forecast («another sign that more brands will launch…») that the topic line does not carry | Imen Jelassi wrote about a once-daily GLP-1 pill for type 2 diabetes. Whatever the format, follow-up between telehealth visits often leans on scale weight. |
| djvdv | M2 link | No partner view exists | What a program gets from each scan is described at {page} |
| michaelbotta | M2 link | The page does not cover marketplaces | How the scan works at each check-in is described at {page} |
| danielle-livshiz | M2 link | The page has nothing for partners | The overview for weight programs sits at {page} |
| **UK** thomas-w-a00b40120 | M1 product | Reads as live; no app in the account facts | FitXpress would add a guided two-photo scan to Curate Health's follow-up, at intake and at each scheduled check-in. It returns 80+ body measurements and fat and lean mass estimates beside weight, as a dated record the clinician can review. |
| **UK** drcarolinebutler | M1 product | Reads as live; no app in the account facts | FitXpress would add a guided two-photo scan to Genwell's scheduled remote check-ins. It returns fat and lean mass estimates beside weight, as one timestamped record for the GPs, nutritionists and coaches to review. |
| **UK** drcarolinebutler | M2 value | «sit under Genwell's own brand» reads as live | 3DLOOK has worked with 100+ clients since 2016, including weight management programs. Each scan returns 80+ body measurements for the care team to review, and the progress views would sit under Genwell's own brand. |

## Should-fix

| person_id | slot | defect | replacement |
|---|---|---|---|
| gretchen-zimmermann-… | M1 opener | The only P1; no pain, and stigma does not lead to measurements | Michelle Cardel wrote about how society judges people who use GLP-1 medication. Between check-ins, a member often has only a scale number to go by, and it says little about fat and lean mass. |
| gretchen-zimmermann-… | M2 value | Repeats M1; «The record» refers to nothing | Lightpath Metabolic could show members dated progress under its own brand, with no scanning hardware. |
| robynpashbyphd | M1 opener | Explains the emotion of scale numbers to an obesity psychologist | Samhita Mukhopadhyay wrote about the stigma around using GLP-1 medication. For people living with obesity, follow-up often comes down to one scale number, which says little about body composition. |
| robynpashbyphd | M1 question | Offers more body numbers to a practice that also treats disordered eating, without asking if they help | In the GLP-1 coaching program at Health Psychology Partners, would measurements beside weight help a client or get in the way? |
| robynpashbyphd | M2 value | Pose guidance is not her concern | The program chooses which metrics the person sees and which go to the care team. (source: live GLP-1 page, «Outputs»; not in the card) |
| kevin-hales | M2 value | Sends patient scan records to operations teams; the pack says care team | Each scan reaches the care team as one timestamped record through the API, and there is no scanning hardware to ship. |
| akash (dr-akash-bhagat-b6789b94) | M2 value | Prompt's speed example, alone; speed is not a franchisor's point | Each clinic could start with the patient's own phone and a web or mobile SDK, with no scanning hardware to install. |
| sarah-omodele | M2 value | Repeats M1 | Pose and framing guidance helps keep each at-home scan on the same standard as the last, with no scanning hardware. |
| leonhodesmd | M2 value | Repeats M1 | 3DLOOK has worked with 100+ clients since 2016, including weight management programs. |
| leonhodesmd | M1 opener | The headline ties real-world evidence to no one company; the copy puts it «at the center of WELLMD» | Your headline is about physician-verified real-world evidence at scale. In a weight program, the record between visits is often just scale weight. |
| tvij | M2 value | Repeats M1; present tense | People would see their own dated progress between consults, with no scanning hardware to buy. |
| michael-wasef-m-d-993b44166 | M2 value | Repeats M1 | Web and mobile SDKs allow a brand to add capture to its own app, with no scanning hardware. |
| salpilato | M2 value | Present tense; «the app» not introduced | DudeMeds could show men their own dated progress, one scan set against the last. |
| lindsay-gilreath-25290732 | M1 opener | Tells an account executive what her accounts ask; «easiest answers» has no source | 9amHealth brings obesity care to employees remotely. Between remote check-ins, progress is easier to follow when a member can see it in dated form. |
| merylmacune | M1 opener | Predicts what her brands will want and says they have little to show | Orderly Wellness is building GLP-1 programs for clinics and other partners through its brands. In remote GLP-1 care, scale weight is often all there is to show between consults. |
| danielle-livshiz | M1 opener | Pain sits on ConciergeMD's own service | Your bio describes two revenue tracks at ConciergeMD, employer health benefits and channel partners. In weight care run through virtual consults, the scale reading is often the one number between them. |
| danielle-livshiz | M1 product | «FitXpress is an SDK» undersells it | FitXpress adds a guided scan from two photos inside a program's own app, through an SDK and API. It returns 80+ body measurements, and members see their dated progress under the program's brand. |
| colleen-papadeas-pharmd-5b06558 | M1 product | «gives each practitioner» reads as live | FitXpress could give each practitioner the same guided scan from two photos, with 80+ body measurements and fat and lean mass estimates beside weight, as one timestamped record per scan through the API. |
| colleen-papadeas-pharmd-5b06558 | M2 link | The page describes programs, not partners | How a program embeds it is described at {page} |
| whitneyrudinhuffman | M1 opener | «follow-up between visits tends to mean the weight recorded at the last one» does not parse | Fast Pace Health runs medical weight loss through primary care clinics, in person or virtual, across several states. Between visits, a care team in a multi-clinic program often has only the weight from the last one. |
| whitneyrudinhuffman | M2 link | «Programs lay out the details» says other programs wrote the page | The details for program teams are at {page} |
| shelleykemmererpac | M1 question | The rule says Message 1 asks about the program | Is weight care part of what Buoy Healthcare Group offers midlife patients, and if it is, what do you follow between visits? |
| consultdrk | M2 link | «The program page» sits badly with an unclear program | How the scan works is described at {page} |
| tvij, casyburnsed, chantel-miladinovic-b31270160, leonhodesmd | proof | Names a number the copy does not contain | List only the facts used |
| US batch add-2026-12-21-all | summary | `_summary-add-2026-12-21-all.md` missing | Write it |
| **UK** thomas-w-a00b40120 | M2 value | «also» refers to nothing in a message read on its own; unsourced app | Patients could see their own dated progress under the Curate Health brand. 3DLOOK has worked with 100+ clients since 2016, including weight management programs. |
| **UK** sarah-abdullah-037236107 | M2 value | Prompt's speed example; speed is not a prescriber's point | A Smart Scales weight estimate gives the care team something to compare with the weight a patient enters, against thresholds the program sets. If this sits with someone else at DoktorABC, a pointer to whoever runs the weight program would help. |
| **UK** batch all | summary | Says Caroline's pair carries the 34,000 fact; it does not, and the number is barred for UK programs | drcarolinebutler: clinical lane, 100+ clients |

## Top 3 issues

1. Present-tense copy that reads as if the prospect already runs FitXpress: 7 US people, 2 UK.
2. M2 carries no new point in 11 of 31 US pairs, and all three referral M2s are only an easy out.
3. Pain stated as a fact about the company or its clients (Direct Meds, Klinic, Trillium, Teladoc, Wizlo, Wasef, Evolution Nutrition, Mercy).

## Slots format

M1 reads as one voice; M2 reads as joined parts. The fixed boundary and compliance block (about 250 characters) is often longer than everything the writer wrote. It also separates the ask from what the ask refers to («Otherwise», «If it is yours», «if that is relevant»).

## Pipeline, not the writer

- Gate patterns worth adding:
  - `adds|sits|live|keeps|gives … {company}('s own)? app` without would/could
  - a referral `value` slot that contains only a pointer
  - an `ask` that opens with «Otherwise» or «If it is»
  - `partner|marketplace` in the `link` slot
- The US compliance line needs a per-person exception for non-US companies in a US list (Obeva).
- notify.py was not run: this QC run had no shell tool.

## Coordinator review

(filled in by Claude in chat after the auto-QC run)
