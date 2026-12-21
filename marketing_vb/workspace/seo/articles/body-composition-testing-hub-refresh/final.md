---
slug: how-to-measure-body-composition
workspace: body-composition-testing-hub-refresh
product: fitxpress
status: edited-v3
title: "Body Composition Testing: DXA (DEXA), BIA, 3D Scanning, Tape and Calipers Compared"
meta_title: "Body Composition Testing: DEXA, BIA, 3D Scans, Calipers"
meta_description: "Compare body composition test methods: DXA (DEXA), BIA, air displacement, skinfold calipers, tape and 3D scanning. What each estimates and when it fits."
primary_keyword: body composition test
intent: TOFU
author: Asselya Sekerova
live_url: https://3dlook.ai/content-hub/how-to-measure-body-composition/
plan: plan.md
source_draft: draft-v1-writer.md
word_count: 2801
word_count_note: "prose words per article_lint.py; plan target 2450 (raised 2026-12-21), band 2082-2817"
claims_verified: [BCT-014, BCT-001, BCT-002, BCT-003, BCT-004, BCT-005, BCT-006, BCT-007, BCT-008, BCT-009, BCT-010, BCT-011, BCT-012, BCT-013, FXS-DELIVERY, FXS-MEDICAL, FXS-OUTPUTS, FXS-SCOPE, FXS-SPEED]
changes_summary: |
  - Version 3 corrections (2026-12-21), third external review 9.5/10, applied in place: US Navy women's equation linked (Report 84-29, DTIC ADA146456), both equations described as neck and abdominal circumferences with hip added for women (as in the reports); GLP-1 weight sentence no longer lists fluid as a separate compartment; derivation sentence (Vadim optional 24) removed pending tech-team confirmation; 3D body composition outputs qualified as system-dependent (short answer, table, FAQ 5); FAQ 1 repeatability condition restored; Image 1 footer 'Body composition results are estimates.'
  - Version 3 (2026-12-21), Vadim's review (QC 14/20 on v2): all 8 sources linked on their names (NICE waist-to-height now to NG246, Kuriyan cited in S3), program links scans to records (compliance §4), GLP-1 lean-mass limit sentence plus link to glp-1-muscle-loss-fitness-apps, scope note 'every body composition result is an estimate', Kasper/calipers/pregnancy/Tinsley wording softened to the sources, canon timing and equivalence sentences, sibling echoes reworded (trend lines, GLP-1 opening, FAQ 4), 3D 'one capture' paragraph cut, page-referring sentences cut or rewritten, FAQ 1 and FAQ 3 rewritten, 'so' removed, serial comma throughout (not H1/meta), optional 21-24 applied; GLP-1 expansion moved into its H2 (M1).
  - Version 2 corrections (2026-12-21), second external review 9.2/10, approved with minor corrections: 'without specialized scanning equipment', STEP 1 attribution in the paragraph, FAQ 1 aligned with repeatability, Image 1 standard vs device-dependent outputs, cover moved to the 12-21 photo direction. Hub 9 caption kept verbatim (sheet rule).
  - Version 2 (2026-12-21), external review 8.5/10: BIA wording (fat-free mass and body fat), tracking needs repeatability as well as consistency, NICE sentence separated from the BIA vs DXA comparison, sources named inline (Nutrients 2021, ISSN 2017, NICE NG246, Hodgdon and Beckett 1984, National Academies 1992, Frontiers in Medicine 2024, J Endocr Soc 2021; house rule: no external hyperlinks), DXA scan-area limit equipment-dependent, table columns now 'What it reports' and 'Best suited for', new H2 'Where FitXpress fits in body composition tracking' with named composition outputs and an H3 'What FitXpress does not do', accuracy sentence reworded, repeated equivalence lines consolidated, FAQ 5 on remote alternatives to DXA, Image 1 concept changed to an information-type matrix, trims to stay in band.
  - Edit pass 2026-12-18: removed "This guide" (terminology) and the scope-note "diagnosis" line (claims_discipline); GLP-1 expanded in the intro; unsourced rankings softened (DXA "main reason", BIA "hydration moves most", "often" in GLP-1, bariatric protocols); FAQ 4 no longer calls DXA direct (contradicted BCT-001); DXA comparison anchor rewritten.
gate_m1_note: "gate 8 fails on DXA and BIA in the H1, the known title case; both are expanded at first prose use (intro), title kept per plan D2"
---

# Body Composition Testing: DXA (DEXA), BIA, 3D Scanning, Tape and Calipers Compared

(Cover) - Concept: Light blue background. A real hand holds a phone showing front and side illustrative 3D figures (no product screen). Title: "Body Composition Testing:" over "DXA (DEXA), BIA, 3D Scanning, Tape and Calipers Compared". Disclaimer: "Illustrative AI-generated 3D figures, not scans." Photo source logged (G32).

The same person can get three different body fat numbers in one week. A lab scan says one thing, a bathroom scale says another, and a coach's calipers give a third. Each method reads a different signal from the body and turns it into an estimate.

The useful question is which method fits the job. A one-off reference, a monthly check-in, and testing hundreds of people call for different tools. The methods compared here are dual-energy X-ray absorptiometry (DXA, also written DEXA), bioelectrical impedance analysis (BIA), air displacement, underwater weighing, skinfold calipers, tape measurements, and 3D body scanning.

**Scope note.** Every body composition result described here is an estimate. Interpreting a result for a person stays with a qualified professional. FitXpress is not a medical device. Questions about the accuracy of mobile scanning are answered in the [body scanning accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/). <!-- claim: FXS-MEDICAL --> <!-- claim: BCT-001 -->

## Body composition testing: the short answer

A body composition test estimates how much of the body is fat and how much is fat-free mass. Each method gets there from a different input.

- **DXA scan.** Low-dose X-rays estimate fat, lean mass, and bone, region by region.
- **BIA.** A small electrical current estimates body water, and an equation turns it into estimates of fat-free mass and body fat.
- **Air displacement and underwater weighing.** Body volume and density are converted to fat and fat-free mass.
- **Skinfold calipers.** Fold thickness at set sites, often reported as a sum.
- **Tape measurements.** Circumferences, used alone, as ratios, or in a body fat equation.
- **3D body scanning.** Body shape and circumferences from a booth or a phone camera, with body composition estimates in systems that include prediction models.

For tracking change, one method repeated the same way each time tells more than switching between methods. Its readings also need to repeat closely enough for a real change to show. Body fat estimates are explained level by level in [what different body fat percentages look like](https://3dlook.ai/content-hub/body-fat-percentage-men-women-ai-3d-scanning-goals/). <!-- claim: BCT-002 -->

Apps and programs that need these estimates for many people can add a phone scan through an application programming interface (API) and a software development kit (SDK). FitXpress supports [body composition tracking for fitness apps](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/) and wellness programs. <!-- claim: FXS-DELIVERY -->

[![A woman checking her smartwatch after a run, with the text FitXpress for Connected and Digital Fitness by 3DLOOK](https://3dlook.ai/wp-content/uploads/2024/08/fitxpress-for-connected-fitness.jpg)](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/)
If your app or program needs this measurement at scale: FitXpress API

[Book a demo](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/)

## What does a body composition analysis measure?

Body composition methods split body mass into compartments, as a [2018 review of body composition techniques in the Indian Journal of Medical Research](https://pmc.ncbi.nlm.nih.gov/articles/PMC6366261/) describes. The simplest model has two: fat mass and fat-free mass. Fat-free mass holds everything else, including muscle, organs, water, and bone. <!-- claim: BCT-002 -->

Underwater weighing and air displacement rest on that two-compartment model. Research labs combine several methods to build more detailed models that add body water and bone mineral. <!-- claim: BCT-002 -->

In living people, every method is indirect. Dissection is the only direct measurement. Methods that run a prediction equation on an indirect signal are indirect twice over. A [2021 review in Nutrients, by Kasper and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC8065383/), notes that there is no gold-standard method for measuring body composition in free-living people. <!-- claim: BCT-001 -->

Lean mass and muscle mass are different terms, as explained in [lean body mass vs muscle mass](https://3dlook.ai/content-hub/lean-body-mass-vs-muscle-mass/).

## How a DXA (DEXA) scan estimates body composition

A DXA scan passes two low-dose X-ray beams through the body while the person lies still on a table. Tissues absorb the two energies differently. The software separates fat, lean tissue, and bone mineral for the arms, legs, trunk, and whole body. <!-- claim: BCT-003 -->

Conditions still change the result. Studies summarized in the Nutrients review found that a meal before the scan can raise the fat mass reading, which is why protocols ask for an overnight fast. The scan area also has size limits that vary by scanner model. The review cites a length of about 195 cm. Very tall people may not fit on some machines. DXA is generally not recommended for anyone who may be pregnant. <!-- claim: BCT-003 -->

Access is the practical limit: a scan needs a machine, a trained operator, and an appointment, and cost keeps it out of weekly routines. A side-by-side view is in the [comparison of AI body scanners and DXA (also written DEXA) scans](https://3dlook.ai/content-hub/ai-body-scanners-vs-dexa-scans/). <!-- claim: BCT-003 -->

## Bioelectrical impedance (BIA): scales and handheld devices

BIA sends a small, painless current between electrodes, usually under the feet, in the hands, or both. Water conducts the current, and fat resists it more. The device estimates total body water and converts it to fat-free mass with an equation. The [International Society of Sports Nutrition's 2017 position stand](https://pmc.ncbi.nlm.nih.gov/articles/PMC5470183/) describes the usual assumption: about 73% of fat-free mass is water. <!-- claim: BCT-004 -->

The equations come from specific study populations. They may fit healthy, young, normally hydrated adults best. Sex, age, height, disease, and race can all shift the estimate. <!-- claim: BCT-004 -->

Hydration, recent food or drink, exercise, temperature, and electrode contact all change BIA readings. The same scale can give two readings on one day.

In clinical obesity care, the UK's National Institute for Health and Care Excellence (NICE) [guideline NG246](https://www.nice.org.uk/guidance/ng246/chapter/Identifying-and-assessing-overweight-obesity-and-central-adiposity) tells clinicians not to use bioimpedance in place of BMI as a measure of general adiposity.

BIA vs DXA comes down to what each one reads. DXA separates fat, lean tissue, and bone by region. BIA estimates whole-body water and relies on an equation for the rest. BIA suits quick, repeated checks under steady conditions, and DXA suits a detailed reference. How BIA works in more detail is in [BIA scan](https://3dlook.ai/content-hub/bia-scan/). <!-- claim: BCT-005 -->

## Air displacement and hydrostatic weighing

Both methods estimate body volume. With body weight, volume gives density, and density converts to fat and fat-free mass. <!-- claim: BCT-006 -->

Air displacement plethysmography measures the air a person displaces inside a sealed chamber. The Bod Pod is the best-known device. Clothing, body hair, moisture, air movement, pressure, and temperature can all affect the reading. <!-- claim: BCT-006 -->

Hydrostatic weighing, or underwater weighing, measures body weight while the person is fully submerged. It assumes fixed densities for fat and fat-free tissue, which differ in some groups, such as athletes. Air left in the lungs is a source of error. The equipment is now uncommon, and it needs regular cleaning and maintenance. <!-- claim: BCT-006 -->

## Body fat calipers and skinfold testing

Skinfold calipers measure the thickness of a pinched fold of skin and the fat beneath it. A trained practitioner measures set sites, such as the back of the upper arm, the abdomen, and the thigh. <!-- claim: BCT-007 -->

The practitioner matters more than the tool: moving a site by about 1 cm can change the result. Results can still differ between practitioners accredited by the International Society for the Advancement of Kinanthropometry (ISAK). <!-- claim: BCT-007 -->

Many charts convert the sum of skinfolds into a body fat percentage. The 2021 Nutrients review advises against that step. It recommends reporting the raw sum of skinfolds instead. Keeping the same practitioner and sites makes the trend more reliable. <!-- claim: BCT-007 -->

Calipers are cheap and portable, which suits coaches who see the same people in person.

## Tape measurements and the US Navy method

A tape measure records circumferences, such as the waist, hips, and neck. Circumferences are body measurements, and they carry meaning without any conversion. NICE treats waist size relative to height as a practical estimate of fat around the abdomen. <!-- claim: BCT-008 -->

[NICE guideline NG246 encourages adults](https://www.nice.org.uk/guidance/ng246/chapter/Identifying-and-assessing-overweight-obesity-and-central-adiposity) with a BMI below 35 to measure their own waist-to-height ratio. Its guidance is to keep the waist to less than half of height, used alongside BMI. This is population guidance, and a clinician interprets it for an individual. <!-- claim: BCT-008 -->

The US Navy method turns tape measurements into a body fat estimate. [Hodgdon and Beckett](https://apps.dtic.mil/sti/tr/pdf/ADA143890.pdf) developed it at the Naval Health Research Center in 1984, with a [separate equation for women](https://apps.dtic.mil/sti/tr/pdf/ADA146456.pdf). Both equations use height with neck and abdominal circumferences, and the women's equation adds hip circumference. A [1992 National Academies review of military body composition standards](https://nap.nationalacademies.org/read/2031/chapter/14) reported a bias in circumference equations: they tend to overestimate body fat in lean people and underestimate it in people with more body fat. <!-- claim: BCT-009 -->

Tape position, tension, and posture all change the number. Step-by-step technique is covered in [how to take your body measurements at home](https://3dlook.ai/content-hub/how-to-take-your-body-measurements-at-home/).

## 3D body scanning

A 3D body scan captures the shape of the body. Booth and platform scanners use dedicated cameras or sensors. Phone-based scanning uses the camera people already carry. <!-- claim: BCT-010 -->

Both produce circumferences and a 3D model. Body composition comes from a second step, where prediction equations or models estimate fat and lean mass from body shape. [Research](https://doi.org/10.3389/fmed.2024.1485450) compares those estimates against DXA and multi-compartment models, and results differ by system. <!-- claim: BCT-010 -->

Business teams comparing two-photo, video, and hardware scanning can use [2-photo vs video vs hardware body scanning](https://3dlook.ai/content-hub/body-scanning-technology-comparison/).

## Body composition test methods compared

Each test reports different outputs and reacts to different conditions. Accuracy depends on the reference method, the population, and the protocol. <!-- claim: BCT-001 -->

| Method | What it reports | What changes a reading | Best suited for |
|---|---|---|---|
| DXA | Fat mass, lean mass, and bone mineral, by region | Recent meals, positioning, and scanner model | Detailed reference checks and regional analysis, in a clinic or lab |
| BIA | Body water, fat-free mass, and body fat % (estimated) | Hydration, food, exercise, and temperature | Frequent, convenient checks at home or in a gym |
| Air displacement | Body fat % and fat-free mass, whole body | Clothing, hair, moisture, and air conditions | Whole-body checks under lab conditions |
| Underwater weighing | Body fat % and fat-free mass, whole body | Air left in the lungs, density assumptions | Specialist lab and research settings |
| Skinfold calipers | Sum of skinfolds; body fat % if an equation is applied | Practitioner, site placement | In-person coaching with one practitioner |
| Tape measurements | Circumferences and ratios; body fat % if an equation is applied | Tape position, tension, and posture | Low-cost circumference tracking anywhere |
| 3D body scanning | Circumferences, 3D body shape, and body composition estimates where supported | Capture conditions, clothing, and pose | Repeat progress tracking, remote and at scale with a phone scan |

<!-- claim: BCT-003 --> <!-- claim: BCT-004 --> <!-- claim: BCT-006 --> <!-- claim: BCT-007 --> <!-- claim: BCT-010 -->

Image 1 - Concept: A matrix of the seven methods (rows) against the information each one reports (columns: whole-body fat estimate, regional detail, bone, circumferences, body shape record). A filled dot marks a standard output; a hollow dot marks an output that depends on the device, model, or equation (body fat from calipers or tape, composition on some 3D systems). Footer: "Body composition results are estimates."

## How to measure body composition over time

Progress tracking asks two things of a method. It has to be repeated the same way each time: the same time of day, similar hydration, similar clothing, and the same device or practitioner. Its readings also have to repeat closely enough that a real change stands out from day-to-day variation. That repeatability varies by method, device, and population. A small shift can sit inside a method's normal variation.

Results from different methods belong on separate trend lines. A DXA result and a BIA result for the same week cannot be read as change. They come from different signals and different equations. <!-- claim: BCT-001 -->

## Body composition in glucagon-like peptide-1 (GLP-1) programs

GLP-1 medications can lead to large weight changes. Weight alone does not distinguish between changes in fat mass and lean mass, or account for fluctuations in body water.

A DXA substudy of the STEP 1 trial, [reported by Wilding and colleagues in the Journal of the Endocrine Society in 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8089287/), looked at this in 140 adults over 68 weeks. With semaglutide 2.4 mg, body weight changed by -15.0%, against -3.6% with placebo. Total fat mass fell 19.3% and total lean body mass fell 9.7% from baseline. Because fat fell faster, the lean share of body mass rose by 3.0 percentage points. The analysis was exploratory and was reported as a conference abstract. <!-- claim: BCT-011 -->

For a GLP-1 program, that is the case for tracking body composition alongside weight. A phone scan's lean mass value is an estimate. It cannot show what share of the loss was muscle. Waist and other circumferences can be tracked between DXA visits where DXA is available, and [GLP-1 muscle loss in fitness apps](https://3dlook.ai/content-hub/glp-1-muscle-loss-fitness-apps/) covers what apps can track. The [GLP-1 market and patient progress tracking](https://3dlook.ai/content-hub/glp-1-market/) page covers how programs approach this. Tools for remote clinics are compared in [7 body composition and progress-tracking tools for remote GLP-1 clinics](https://3dlook.ai/content-hub/top-7-remote-body-composition-tools-glp-1-clinics/). <!-- claim: BCT-014 -->

## Body composition after bariatric surgery

After bariatric surgery, weight falls fast and follow-up runs for months or years. Weight and BMI show the overall trend. Body composition shows which compartments change, and circumferences show at which sites. Where a protocol calls for DXA or BIA, those tests happen at clinic visits. Between visits, a phone scan can add data points under consistent conditions, and the care team interprets them. How obesity care teams use body data is covered in [bariatric pre-qualification and patient progress tracking](https://3dlook.ai/content-hub/bariatric-pre-qualification-mobile-3d-body-scanning/). <!-- claim: BCT-013 -->

## Where FitXpress fits in body composition tracking

3DLOOK's FitXpress uses two smartphone photos, front and side, to produce a 3D body model, 80+ body measurements, and body composition estimates, including body fat percentage, fat mass, and lean mass. BMI and basal metabolic rate are calculated metrics. It takes under 45 seconds from the photos to structured results, with no specialized scanning equipment. <!-- claim: FXS-SPEED --> <!-- claim: FXS-OUTPUTS -->

The scan runs inside a program's own app or website. Members or patients can check in from home between visits. The program links each scan to its own member or patient record and chooses which two scans to compare. <!-- claim: FXS-DELIVERY --> <!-- claim: FXS-SCOPE -->

The published accuracy and repeatability figures for FitXpress apply to body measurements. They do not describe the body composition estimates. Reference methods, populations, and conditions are set out in the [body scanning accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/). <!-- claim: BCT-012 -->

### What FitXpress does not do

FitXpress does not independently determine a diagnosis, treatment, medication recommendation, or eligibility decision. Final decisions stay with the program's clinicians or other designated decision-makers. <!-- claim: FXS-SCOPE -->

FitXpress is not equivalent to DXA, BIA, or a calibrated scale when the workflow, protocol, or regulatory standard requires those methods. It adds a remote data point between those tests. Where body data fits in health programs more broadly is covered in [AI body data in health](https://3dlook.ai/content-hub/ai-body-data-health-hub/). <!-- claim: BCT-013 -->

## Frequently asked questions

### What is the most accurate body composition test?

No single test is accurate for every purpose: every method is indirect in living people. Research often uses DXA or multi-compartment models as the reference. For tracking, the best way to measure body fat is one method, used under the same conditions each time, with readings that repeat closely enough to show real change. For mobile scanning, the [accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/) explains what is measured and against what. <!-- claim: BCT-001 -->

### Can a smart scale measure body composition?

Most smart scales use BIA. They estimate body water and convert it with an equation. Hydration, food, and exercise shift the reading. Used at the same time of day under similar conditions, a scale can show a trend. What scales measure is covered in [body composition scale](https://3dlook.ai/content-hub/body-composition-scale/). <!-- claim: BCT-004 -->

### How often should body composition be tested?

It depends on the method and the goal. DXA is usually spaced out by access and cost, while scales, tape measurements, and phone scans can be repeated more often. Between two close tests, day-to-day variation can be larger than the real change. Frequent tests add little unless conditions stay the same.

### Is a 3D body scan the same as a DXA scan?

No. DXA separates fat, lean tissue, and bone by how they absorb two X-ray energies. A 3D scan records body shape, and a model estimates composition from it. <!-- claim: BCT-010 -->

### What are the best alternatives to DXA for remote body composition tracking?

BIA scales, tape measurements, and smartphone 3D body scanning all work for remote progress tracking. A BIA scale estimates body composition from electrical impedance, and a tape tracks circumferences. A phone scanning system with body composition estimation can return body measurements, body composition estimates, and a body shape record without specialized equipment. These methods support ongoing tracking between visits. None of them is equivalent to DXA when a workflow, protocol, or regulatory standard requires it. <!-- claim: BCT-013 -->

## Next steps

Programs that need body measurements and body composition estimates for many people can see how FitXpress supports [body scanning for fitness apps](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/) and wellness programs. To talk through an integration with the 3DLOOK team, [book a demo](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/#form).

*Disclaimer: this information is educational and is not medical advice. Body composition from any method is an estimate. Decisions about weight, diet, medication, or training belong with a qualified professional.*

**Further reading:**

- [AI Body Data Across Health Programs: A Guide to Verified Body Measurement](https://3dlook.ai/content-hub/ai-body-data-health-hub/)
- [Body Scanning Accuracy: A Framework for Enterprise Decisions](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/)
- [AI in Fitness: How Structured Body Data Powers Progress Tracking, Personalization, and Digital Coaching](https://3dlook.ai/content-hub/ai-in-fitness-industry/)
