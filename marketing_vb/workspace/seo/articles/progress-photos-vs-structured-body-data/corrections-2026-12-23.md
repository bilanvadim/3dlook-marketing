# Corrections before handover, 2026-12-23

Version 2 edited in place after a self-check against the review comments on earlier FitXpress articles. No change to structure, title, meta, or CTAs. 2,245 words before, 2,372 after (band 1,785-2,415).

| # | Why | Before | After |
|---|---|---|---|
| 1 | Opening scene: own wording | A care coordinator opens a patient's file before a month-three check-in. It holds four photos: a mirror selfie, two shots in different clothes, and one with no date. The patient looks different in each. The coordinator cannot tell how much of that is the body and how much is the camera. | A patient in a virtual weight-loss program sends progress photos every month. The first is a mirror selfie, the next two show different clothes, and the latest has no date. The body looks different in each. The care team cannot tell how much of that is the patient and how much is the camera. |
| 2 | Hub link in the body | Clinical interpretation and treatment decisions remain the responsibility of the program's clinicians. | The wider picture of remote-care workflows and privacy is in [AI in telehealth](https://3dlook.ai/content-hub/the-potential-of-ai-in-telehealth/). Clinical interpretation and treatment decisions remain the responsibility of the program's clinicians. |
| 3 | GP study: who was photographed | viewed 15 standardized photographs of young men. | viewed 15 standardized photographs of white British men aged 18 to 30. |
| 4 | GP study: limit | The sample covered young men only, and | The photographs covered one narrow group, and |
| 5 | Photo standards: what the paper does | The authors show that a change in distance alone distorts the image. | The authors illustrate how a change in distance alone distorts the image. |
| 6 | Manipulation study: sample and metric | 659 people judged whether photos of everyday scenes were original or manipulated. They were right 62% of the time, against 50% by chance. | 659 people completed an online experiment with photos of real-world scenes, some original and some manipulated. On average, they classified 62% of the photos correctly, against 50% by chance. |
| 7 | Two scans of one person | The program links each scan ID to a patient record and decides how identity is checked. | 3DLOOK does not determine whether two scans belong to the same person. The program links each scan ID to a patient record and decides how identity is checked. |
| 8 | API-only integrations | The patient also enters height, and FitXpress does not verify it. | The live-capture rule belongs to the standard guided flow. A program that builds its own camera step and sends photos through the API has to set that control itself.  The patient also enters height, and FitXpress does not verify it. |
| 9 | Sentence about the table | The comparison covers photos a patient uploads and FitXpress guided capture. Other photo tools | Other photo tools |
| 10 | Table: identity repeated | Existing photos cannot be uploaded in the standard guided flow; identity needs a separate control | Existing photos cannot be uploaded in the standard guided flow |
| 11 | Table: retention, photos | The image is retained for as long as it is needed as part of the program record | Set by the program's own policy |
| 12 | Heading shared with the fitness article | ### Progress photos fit when | ### Where a photo is enough |
| 13 | Heading shared with the fitness article | ### Structured body data fits when | ### Where the program needs comparable fields |
| 14 | Heading shared with the fitness article | ### Using both fits when | ### Where both have a place |
| 15 | Body Progress on the Pro plan, Admin Panel | body composition estimates, and a 3D model. | body composition estimates, and a 3D model. On the FitXpress Pro plan, Body Progress tracking also compares two scans the program selects as 3D models. For teams that do not want to build their own dashboard, the optional FitXpress Admin Panel is an interface for monitoring and exporting results. |
| 16 | Evidence limit | These figures describe body measurements only. | These figures describe body measurements only. 3DLOOK's accuracy claims have not been peer-reviewed or externally validated through a third-party clinical study. |
| 17 | Equivalence, approved wording | or a calibrated scale when a protocol requires those methods. | or a calibrated scale when the workflow, protocol, or regulatory standard requires those methods. - It does not show how much of a weight change was muscle. Its lean mass value is an estimate. |
| 18 | HIPAA note | A pilot with one cohort can then test the change. | Body photos and measurements can be personal data, and the contract has to reflect that. FitXpress can support deployments governed by the Health Insurance Portability and Accountability Act (HIPAA) where 3DLOOK acts as a business associate under an executed business associate agreement (BAA), where applicable.  A pilot with one cohort can then test the change. |
| 19 | Retained photos | Face obfuscation is applied at capture. A program | Any retained photo is automatically blurred, and face obfuscation is applied at capture. A program |
| 20 | Further reading: hub is now in the body | [AI in telehealth: workflows, privacy, patient experience, and remote body data use cases](https://3dlook.ai/content-hub/the-potential-of-ai-in-telehealth/) | [FitXpress user experience and capture quality FAQ](https://3dlook.ai/content-hub/fitxpress-capture-quality-user-experience-faq/) |
| 21 | Repetition cut | A photo cited in a payer report or a clinical review needs a source the program can explain. | (removed) |
| 22 | Repetition cut | It still shows the limits of checking by eye. | (removed) |
| 23 | Repetition cut | The program can standardize progress documentation without asking staff to translate every image into a usable entry. | (removed) |

## Vadim's review, 2026-12-23

Row 8, second sentence removed ("A program that builds its own camera step and sends photos through the API has to set that control itself."): product canon does not confirm that route. The first sentence stays.
