---
qc_date: 2026-12-21
qc_round: 2 (last)
agent: message-sequencer
artifact: workspace/outbound/campaigns/2026-12-21-us-glp1-post-likers/messages/ (_batch-all.md, _batch-add-2026-12-21-all.md) + workspace/outbound/campaigns/2026-12-21-uk-glp1-post-likers/messages/_batch-all.md
track: outbound
artifact_type: messages
product: fitxpress
total_score: 16/20
total_score_uk: 17/20
status: good
status_uk: good
previous: r1 US 11/20, UK 15/20
scored: against card-messages.md + _profiles-*.md; gate (0 hard, 30 US + 3 UK) taken as fact
coordinator_review: pending
---

# QC Report, round 2 - message-sequencer - US + UK GLP-1 post-likers - 2026-12-21

**US (30 people): 16/20, good** (was 11). **UK (3 people): 17/20, good** (was 15).

US needs 7 one-slot fixes, then it can go to Vadim. UK has no must-fix.

## Scores

| # | Category | US | UK | Max |
|---|----------|----|----|-----|
| A | Adherence | 4 | 4 | 5 |
| B | Factual accuracy | 4 | 4 | 5 |
| C | Brand & tone | 3 | 3 | 3 |
| D | Format & structure | 2 | 2 | 3 |
| E | Output quality | 3 | 4 | 4 |
| | **Total** | **16** | **17** | 20 |

## 1. Round 1 must-fix rows

All 31 are closed: 26 US and 3 UK replacements are in the copy, and the 2 `tvij` rows closed when he was held (`people-validated.csv` = REVIEW, so the import skips him).

## 2. Must-fix now

Origin: **R1** = my round 1 replacement caused it; **missed** = it was there in round 1 and I did not list it.

| person_id | slot | defect | replacement | origin |
|---|---|---|---|---|
| jeff-boyes-56925b5 | M1 product | «those practitioners» refers to nobody: the new opener no longer mentions practitioners | FitXpress could give nutrition professionals who use your software a guided scan from two photos, returning 80+ body measurements and fat and lean mass estimates beside weight, as one timestamped record per scan through the API. | R1 |
| lindsay-gilreath-25290732 | M2 value | Leads with waist as something new to see; the account fact says the 9amHealth app already shows weight and waist trends | Hip, thigh and chest measurements would sit beside what members already record, and pose guidance helps keep each capture on the same standard. | R1 |
| genna-sorget | M2 ask | After the fixed block, «that team» points to «the care team», not the weight management team | Would a short call be useful for you or for the weight management team? | R1 |
| consultdrk | M2 ask | «if that is relevant» follows the HIPAA and photo-deletion sentence and reads as being about it | Would a short call be useful if remote weight care is relevant for the center? | missed |
| chantel-miladinovic-b31270160 | M1 product | Reads as live «in the virtual clinic's app»; no app in the account facts | FitXpress would add a guided scan from two photos at intake and at each scheduled check-in, with 80+ body measurements and dated progress the client sees under the Profusions brand. | missed |
| andre-c-a07a6b20b | M2 ask | «the app»: no app in the account facts, and neither message mentions one | Would a short call make sense to see how the scan could fit the Direct Meds patient flow? | missed |
| colleen-papadeas-pharmd-5b06558 | M2 value | «keep the integration inside Klinic's own flow» reads as an integration already running (same defect as Casy in round 1) | A web SDK and an API would keep the scan inside Klinic's own flow, with no scanning hardware for practitioners. | missed |

## 3. Fixed while this check was running

**robynpashbyphd, M2 value.** On my first read, the assembled Message 2 contained an internal note: «(source: live GLP-1 page, «Outputs»; not in the card)». I had put that comment inside the replacement cell in round 1, and it was pasted with the text. It was gone on the second read, from the batch file, the person file and `messages-review.md`. The claim itself matches the live page capture (line 111).

## 4. Should-fix

| person_id | slot | defect | replacement |
|---|---|---|---|
| gretchen-zimmermann-… | M1 opener | The only P1. The stigma topic still does not lead to the scale sentence; my round 1 text did not solve it | Lightpath Metabolic reaches members through employers and health plans. Between check-ins, a member often has only a scale number to go by, and it says little about fat and lean mass. |
| jeff-boyes-56925b5 | M2 ask | «that» has nothing to refer to after the fixed block | Would a short call make sense on how the scan could slot into your software? |
| shelleykemmererpac | M2 ask | «this» has nothing to refer to after the fixed block | Would a short call be useful if weight care comes up for Buoy's patients? |
| lindsay-gilreath-25290732 | M2 ask | «where that fits in your accounts»: same loose reference, and it points at employer accounts | Would a short call make sense on how the scan could fit what 9amHealth already offers? |
| dr-akash-bhagat-b6789b94 | M2 value | «nothing to install on site» goes past the fact «no scanning hardware» | Each clinic could start with the patient's own phone and a web or mobile SDK, with no scanning hardware on site. |
| **UK** sarah-abdullah-037236107 | M1 product | «in the program's own app»: no app in the account facts | For the weight loss service at DoktorABC, FitXpress would add a guided two-photo scan at each scheduled check-in. It returns 80+ body measurements and fat and lean mass estimates beside weight, as one timestamped record for prescriber review. |
| **UK** drcarolinebutler | M2 value | «the progress views» were never introduced | 3DLOOK has worked with 100+ clients since 2016, including weight management programs. Each scan returns 80+ body measurements for the care team to review, and patients could see dated progress under Genwell's own brand. |

Working files, not sent to anyone:

- **UK `_summary-all.md`** still tells Vadim that Caroline's pair carries the «34,000 scans fact» (barred for UK programs, not in the copy), and that Sarah's carries a «speed sentence» (removed).
- **US `_summary-all.md`** still says 29 people and 58 messages and calls Daniel's hook «bio-based». `_summary-add-2026-12-21-all.md` is still missing.
- **`hook` for consultdrk** still describes his father's missed heart disease, and it shows under «Context used» in his file.
- **`proof` for dr-akash-bhagat and sarah-abdullah** still names «under 45 seconds», which the copy no longer contains.

## 5. Checked and clean

- Names, companies and greetings match the profile cards in all 33 files.
- Numbers: 80+, two photos, 100+, 112,100 and 34,000 are in allowed forms; 34,000 goes only to a US company.
- Buoy and Longevity Center: no program claimed. The four channel partners: none is said to treat patients.
- The page link is the current address (moved 2026-12-11, 200 per the page log; not re-fetched here).

## Top 3 issues

1. References that broke when single slots were replaced (Jeff M1) or that the fixed block cuts off (Genna, Daniel).
2. An app or a running integration implied without support in the account facts (Chantel, Andre, Colleen).
3. Lindsay's Message 2 offers a measurement her company's app already shows.

## Pipeline, not the writer

- Gate patterns worth adding: `(source`, `not in the card` or «» inside a slot; an `ask` containing «that» or «this» with no noun after it.
- `messages-review.md` holds the current texts and must be rebuilt after the fixes.
- notify.py was not run: this QC run had no shell tool.

## Coordinator review

(filled in by Claude in chat after the auto-QC run)
