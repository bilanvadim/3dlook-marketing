---
slug: how-to-measure-body-composition
product: fitxpress
primary_keyword: body composition test
---

# Body Composition Testing: DXA (DEXA), BIA, 3D Scanning, Tape and Calipers Compared

The same person can get three different body fat numbers in one week. A lab scan says one thing, a bathroom scale says another, and a coach's calipers give a third. Each method reads a different signal from the body and turns it into an estimate.
The useful question is which method fits the job. A one-off reference, a monthly check-in and testing hundreds of people call for different tools. The methods compared here are dual-energy X-ray absorptiometry (DXA, also written DEXA), bioelectrical impedance analysis (BIA), air displacement, underwater weighing, skinfold calipers, tape measurements and 3D body scanning. Two closing sections look at glucagon-like peptide-1 (GLP-1) medication programs and bariatric care.
Scope note. Every method described here produces estimates. Interpreting a result for a person stays with a qualified professional. FitXpress is not a medical device. Questions about the accuracy of mobile scanning are answered in the [body scanning accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/).
## Body composition testing: the short answer
A body composition test estimates how much of the body is fat and how much is fat-free mass. Each method gets there from a different input.
- DXA scan. Low-dose X-rays estimate fat, lean mass and bone, region by region.
- BIA. A small electrical current estimates body water, and an equation turns it into estimates of fat-free mass and body fat.
- Air displacement and underwater weighing. Body volume and density are converted to fat and fat-free mass.
- Skinfold calipers. Fold thickness at set sites, often reported as a sum.
- Tape measurements. Circumferences, used alone, as ratios or in a body fat equation.
- 3D body scanning. Body shape and circumferences from a booth or a phone camera, with body composition estimated by a model.
For tracking change, one method repeated the same way each time tells more than switching between methods. Its readings also need to repeat closely enough for a real change to show. Body fat estimates are explained level by level in [what different body fat percentages look like](https://3dlook.ai/content-hub/body-fat-percentage-men-women-ai-3d-scanning-goals/).
Apps and programs that need these estimates for many people can add a phone scan through an application programming interface (API) and a software development kit (SDK). FitXpress supports [body composition tracking for fitness apps](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/) and wellness programs.

If your app or program needs this measurement at scale: FitXpress API
[Book a demo](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/)
## What does a body composition analysis measure?
Body composition methods split body mass into compartments. The simplest model has two: fat mass and fat-free mass. Fat-free mass holds everything else, including muscle, organs, water and bone.
Underwater weighing and air displacement rest on that two-compartment model. Research labs combine several methods to build more detailed models that add body water and bone mineral.
In living people, every method is indirect. Dissection is the only direct measurement. Methods that run a prediction equation on an indirect signal are indirect twice over. A 2021 review in the journal Nutrients, by Kasper and colleagues, concludes that no method is a universal gold standard for people in daily life.
Lean mass and muscle mass are different terms, as explained in [lean body mass vs muscle mass](https://3dlook.ai/content-hub/lean-body-mass-vs-muscle-mass/).
## How a DXA (DEXA) scan estimates body composition
A DXA scan passes two low-dose X-ray beams through the body while the person lies still on a table. Tissues absorb the two energies differently. The software separates fat, lean tissue and bone mineral for the arms, legs, trunk and whole body.
Conditions still change the result. Studies summarized in the Nutrients review found that a meal before the scan can raise the fat mass reading, which is why protocols ask for an overnight fast. The scan area also has size limits that vary by scanner model. The review cites a length of about 195 cm, so very tall people may not fit on some machines. DXA is not used for anyone who may be pregnant.
Access is the practical limit: a scan needs a machine, a trained operator and an appointment, and cost keeps it out of weekly routines. A side-by-side view is in the [comparison of AI body scanners and DXA (also written DEXA) scans](https://3dlook.ai/content-hub/ai-body-scanners-vs-dexa-scans/).
## Bioelectrical impedance (BIA): scales and handheld devices
BIA sends a small, painless current between electrodes, usually under the feet, in the hands or both. Water conducts the current, and fat resists it more. The device estimates total body water and converts it to fat-free mass with an equation. The International Society of Sports Nutrition's 2017 position stand describes the usual assumption: about 73% of fat-free mass is water.
The equations come from specific study populations. They may fit healthy, young, normally hydrated adults best. Sex, age, height, disease and race can all shift the estimate.
Hydration, recent food, drink or exercise, skin temperature and electrode contact all change BIA readings. The same scale can give two readings on one day.
In clinical obesity care, the UK's National Institute for Health and Care Excellence (NICE) guideline NG246 tells clinicians not to use bioimpedance in place of BMI as a measure of general adiposity.
BIA vs DXA comes down to what each one reads. DXA separates fat, lean tissue and bone by region. BIA estimates whole-body water and relies on an equation for the rest. BIA suits quick, repeated checks under steady conditions, and DXA suits a detailed reference. How BIA works in more detail is in [BIA scan](https://3dlook.ai/content-hub/bia-scan/).
## Air displacement and hydrostatic weighing
Both methods estimate body volume. With body weight, volume gives density, and density converts to fat and fat-free mass.
Air displacement plethysmography measures the air a person displaces inside a sealed chamber. The Bod Pod is the best-known device. Clothing, body hair, moisture, air movement, pressure and temperature can all affect the reading.
Hydrostatic weighing, or underwater weighing, measures body weight while the person is fully submerged. It assumes fixed densities for fat and fat-free tissue, which differ in some groups, such as athletes. Air left in the lungs is a source of error. The equipment is now uncommon, and it needs regular cleaning and maintenance.
## Body fat calipers and skinfold testing
Skinfold calipers measure the thickness of a pinched fold of skin and the fat beneath it. A trained practitioner measures set sites, such as the back of the upper arm, the abdomen and the thigh.
The practitioner matters more than the tool: moving a site by about 1 cm can change the result. Results can still differ between practitioners accredited by the International Society for the Advancement of Kinanthropometry (ISAK).
Many charts convert the sum of skinfolds into a body fat percentage. The 2021 Nutrients review advises against that step. It recommends tracking the raw sum of skinfolds over time, measured by the same practitioner at the same sites.
Calipers are cheap and portable, which suits coaches who see the same people in person.
## Tape measurements and the US Navy method
A tape measure records circumferences, such as the waist, hips and neck. Circumferences are body measurements, and they carry meaning without any conversion. NICE treats waist size relative to height as a practical estimate of fat around the abdomen.
NICE encourages adults with a BMI below 35 to measure their own waist-to-height ratio. Its guidance is to keep the waist to less than half of height, used alongside BMI. This is population guidance, and a clinician interprets it for an individual.
The US Navy method turns tape measurements into a body fat estimate. Hodgdon and Beckett developed it at the Naval Health Research Center in 1984. It uses height with neck and waist circumferences for men, and adds hip circumference for women. A 1992 National Academies review of military body composition standards reported a bias in circumference equations: they tend to overestimate body fat in lean people and underestimate it in people with more body fat.
Tape position, tension and posture all change the number. Step-by-step technique is covered in [how to take your body measurements at home](https://3dlook.ai/content-hub/how-to-take-your-body-measurements-at-home/).
## 3D body scanning
A 3D body scan captures the shape of the body. Booth scanners use several fixed cameras or sensors. Phone-based scanning uses the camera people already carry.
Both produce circumferences and a 3D model. Body composition comes from a second step, where prediction equations or models estimate fat and lean mass from body shape. Research compares those estimates against DXA and multi-compartment models. A 2024 study in Frontiers in Medicine notes that results differ by system and processing method, and that earlier studies of apps using two photographs reported mixed results.
A 3D scan returns several kinds of data from one capture: body composition estimates, circumferences and a record of body shape. A fitness, wellness or weight management program can follow change on each of them from one remote check-in.
Business teams comparing two-photo, video and hardware scanning can use [2-photo vs video vs hardware body scanning](https://3dlook.ai/content-hub/body-scanning-technology-comparison/).
## Body composition test methods compared
The table lists what each body composition test reports, what changes a reading and where each fits. It leaves out accuracy, which depends on the reference method, the population and the protocol.
| Method | What it reports | What changes a reading | Best suited for |
| DXA | Fat mass, lean mass and bone mineral, by region | Recent meals, positioning, scanner model | Detailed reference checks and regional analysis, in a clinic or lab |
| BIA | Body water, fat-free mass and body fat % (estimated) | Hydration, food, exercise, temperature | Frequent, convenient checks at home or in a gym |
| Air displacement | Body fat % and fat-free mass, whole body | Clothing, hair, moisture, air conditions | Whole-body checks under lab conditions |
| Underwater weighing | Body fat % and fat-free mass, whole body | Air left in the lungs, density assumptions | Specialist lab and research settings |
| Skinfold calipers | Sum of skinfolds; body fat % if an equation is applied | Practitioner, site placement | In-person coaching with one practitioner |
| Tape measurements | Circumferences and ratios; body fat % if an equation is applied | Tape position, tension, posture | Low-cost circumference tracking anywhere |
| 3D body scanning | Circumferences, 3D body shape and body composition estimates | Capture conditions, clothing, pose | Remote progress tracking across many people |


## How to measure body composition over time
Progress tracking asks two things of a method. It has to be repeated the same way each time: the same time of day, similar hydration, similar clothing and the same device or practitioner. Its readings also have to repeat closely enough that a real change stands out from day-to-day variation. That repeatability differs by method, device and population, so a small shift can sit inside a method's normal variation.
Each method should keep its own trend line. A DXA result and a BIA result for the same week cannot be read as change. They come from different signals and different equations.
Which method fits which job is summarized in the last column of the table above.
## Body composition in GLP-1 programs
GLP-1 medications can lead to large weight changes, and the scale shows how much weight was lost. It does not show whether the change came from fat or lean mass.
A DXA substudy of the STEP 1 trial, reported by Wilding and colleagues in the Journal of the Endocrine Society in 2021, looked at this in 140 adults over 68 weeks. With semaglutide 2.4 mg, body weight changed by -15.0%, against -3.6% with placebo. Total fat mass fell 19.3% and total lean body mass fell 9.7% from baseline. Because fat fell faster, the lean share of body mass rose by 3.0 percentage points. The analysis was exploratory and was reported as a conference abstract.
For a GLP-1 program, that is the case for tracking body composition alongside weight, with waist and other circumferences between DXA visits where DXA is available. The [GLP-1 market and patient progress tracking](https://3dlook.ai/content-hub/glp-1-market/) page covers how programs approach this. Tools for remote clinics are compared in [7 body composition and progress-tracking tools for remote GLP-1 clinics](https://3dlook.ai/content-hub/top-7-remote-body-composition-tools-glp-1-clinics/).
## Body composition after bariatric surgery
After bariatric surgery, weight falls fast and follow-up runs for months or years. Weight and BMI show the overall trend, and body composition and circumferences show where the change happens. Where a protocol calls for DXA or BIA, those tests happen at clinic visits. Between visits, a phone scan can add data points under consistent conditions, and the care team interprets them. How obesity care teams use body data is covered in [bariatric pre-qualification and patient progress tracking](https://3dlook.ai/content-hub/bariatric-pre-qualification-mobile-3d-body-scanning/).
## Where FitXpress fits in body composition tracking
3DLOOK's FitXpress uses two smartphone photos, front and side, to produce a 3D body model, 80+ body measurements and body composition estimates, including body fat percentage, fat mass and lean mass. BMI and basal metabolic rate come as calculated metrics. Results arrive in under 45 seconds, without specialized scanning equipment.
The scan runs inside a program's own app or website. Members or patients can check in from home between visits, and each scan adds to the same record for scan-to-scan comparison.
The published accuracy and repeatability figures for FitXpress apply to body measurements. They do not describe the body composition estimates. Reference methods, populations and conditions are set out in the [body scanning accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/).
### What FitXpress does not do
FitXpress does not independently determine a diagnosis, treatment, medication recommendation or eligibility decision. Final decisions stay with the program's clinicians or other designated decision-makers.
FitXpress is not equivalent to DXA, BIA or a calibrated scale where a workflow, protocol or regulatory standard requires those methods. It adds a remote data point between those tests. Where body data fits in health programs more broadly is covered in [AI body data in health](https://3dlook.ai/content-hub/ai-body-data-health-hub/).
## Frequently asked questions
### What is the most accurate body composition test?
No single test is accurate for every purpose: every method is indirect in living people. Research often uses DXA or multi-compartment models as the reference. For tracking, the best way to measure body fat is a method used the same way each time, with readings that repeat closely enough to show real change. For mobile scanning, the [accuracy framework](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/) explains what is measured and against what.
### Can a smart scale measure body composition?
Most smart scales use BIA. They estimate body water and convert it with an equation. Hydration, food and exercise shift the reading. Used at the same time of day under similar conditions, a scale can show a trend. What scales measure is covered in [body composition scale](https://3dlook.ai/content-hub/body-composition-scale/).
### How often should body composition be tested?
It depends on the method and the goal. DXA is usually spaced out by access and cost, while scales, tape measurements and phone scans can be repeated more often. Body composition changes slowly, so frequent tests add little unless conditions stay the same.
### Is a 3D body scan the same as a DXA scan?
They are different methods. DXA uses X-ray absorption to separate fat, lean tissue and bone by region. A 3D scan reads body shape and estimates composition from it.
### What are the best alternatives to DXA for remote body composition tracking?
BIA scales, tape measurements and smartphone 3D body scanning all work for remote progress tracking. A BIA scale estimates body composition from electrical impedance, and a tape tracks circumferences. A phone scan returns body measurements, body composition estimates and a body shape record with no special equipment. These methods support ongoing tracking between visits, and they do not replace DXA where a protocol requires it.
## Next steps
Programs that need body measurements and body composition estimates for many people can see how FitXpress supports [body scanning for fitness apps](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/) and wellness programs. To talk through an integration with the 3DLOOK team, [book a demo](https://3dlook.ai/fitxpress/for-connected-and-digital-fitness/#form).
Disclaimer: this information is educational and is not medical advice. Body composition from any method is an estimate. Decisions about weight, diet, medication or training belong with a qualified professional.
Further reading:
- [AI Body Data Across Health Programs: A Guide to Verified Body Measurement](https://3dlook.ai/content-hub/ai-body-data-health-hub/)
- [Body Scanning Accuracy: A Framework for Enterprise Decisions](https://3dlook.ai/content-hub/mobile-body-scanning-accuracy/)
- [AI in Fitness: How Structured Body Data Powers Progress Tracking, Personalization, and Digital Coaching](https://3dlook.ai/content-hub/ai-in-fitness-industry/)

