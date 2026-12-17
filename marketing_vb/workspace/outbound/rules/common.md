---
pack: common
version: 2026-12-17
applies_to: every outbound campaign from 2026-12-17 (`rules: [common, <use-case pack>]` in the hypothesis)
---

# Shared outbound rules (all campaigns)

Collected 2026-12-17 from the "Rules for steps 3-5" that every hypothesis since 2026-10 restated (Vadim «так, роби все» after the pipeline-cost study). The campaign's own rules in `hypothesis.md` override a line here only by naming it. The message templates, compliance lines, positioning and hard bans reach the card from their own files and are not repeated here.

## Message 1

- **Four parts, in an order that may vary between people (Vadim 2026-10-07, 2026-11-18):** a line that could only be written to this company (from its account facts, or the signal for a signal list); the pain, said about the method in general and never about this company, its staff, its patients, members or numbers; how FitXpress fixes it, as a mechanism and what the company gets, in two to four sentences with at least two parts from the use-case pack's "What the scan is"; then one question, the message's only question mark. A single clause about "two photos" never passes as the fix.
- **No call ask, no link of any kind, no price** in Message 1.
- **The gate checks** that every Message 1 names the company in some form, carries a product specific ("two photos", "2 photos", "body measurements", "body composition", "lean mass", "fat mass", "3D progress", "API", "SDK") and that each pair cites at least one number ("80+ body measurements", "2 photos", "two photos", "under 45", "112,100 scans"). Referral people included.

## Message 2

- **It goes only after silence.** Never open it as if the person answered, never repeat Message 1, no follow-up formula ("circling back", "following up", "just checking in").
- **Shape:** one or two value points Message 1 did not use, at most one question, then the call offer. With a calendar link: the link as plain text, alone on the last line before the signature, nothing glued to it. Without one (profiles `vadim`, `hlib`): a soft ask for a short call, no link.
- **No call length or minutes** in any message, in digits or words.
- **For people who are not the buyer:** the same call offer with an easy out (or a pointer to whoever owns the topic), tied to the person's own Message 1 topic.

## Numbers and proof

- Numbers come only from the card's «Facts you may cite» and the use-case pack. Speed only as "under 45 seconds from the photos to structured results", as its own sentence, where speed is the point. "3DLOOK has worked with 100+ clients" (never "100+ clients use FitXpress"); "112,100 scans in 2025 across all 3DLOOK customers" as its own sentence, for CEOs, founders and program sponsors.
- **No accuracy percentage, error figure or weight-estimate figure.** Repeatability only as the §1.2 sentence from the card, word for word, at most once per pair.
- **No 3DLOOK client is named** and nothing implies a prospect, or a competitor of theirs, uses FitXpress.
- **No price or plan amount** in any currency; "no integration fee" at most once per pair, Message 2 only. A price question goes to the call.

## People and companies

- **Several people at one company:** name the company in every Message 1. Pains, questions, value points, easy outs and whole sentences may repeat between colleagues when they fit each person (Vadim 2026-11-20). Identical Message 2 sentences at two different companies stay a hard gate check.
- **Never name one prospect in another prospect's copy,** nor a company's parent, owner, investor, sister brand, supplier or competitor. A company's own brands and products may be named in its own copy.
- **Never mention** funding, investors, acquisitions, mergers, revenue, patient, member, clinic or store counts, ratings or press stories about the company.
- **Only new people.** Nobody the sending profile (or the profile whose market it shares) has messaged is on the list. At a re-opened company, copy never refers to earlier messages.
- **Former employers** may be named unless they are an account in this campaign, a competitor, a device maker, a pharma company or a banned term.

## Data handling and boundaries

- Only the `compliance.md` and landing-page forms: the program compares scans it selects (never that FitXpress or 3DLOOK tracks, monitors or follows people); photos deleted after processing or kept up to 30 days under the company's policy, with blurring and face obfuscation; each scan on a randomly generated identifier; production data not used for model training without the company's documented authorization. Never "not stored", "no personal data", "anonymous", "compliant", "certified".
- **US health campaigns (market USA, any health use case): one compliance line in Message 1 or 2, the «US / health» line of `compliance.md` §9 verbatim, as every US health campaign has done since 2026-09-29 (cardiometabolic, obesity medicine, employer obesity, men's health).** Never stack it with a second compliance line.
- Outside the US: no HIPAA, BAA, FDA, CCPA, SOC 2 or GDPR wording in cold copy unless the use-case pack or the campaign allows a line by name. Replies use `compliance.md` §10 and legal@3dlook.me.
- Nothing from `roadmap.md` that is not Live (voice guidance, clothing detection, height verification, DEXA, any 2027 feature). Anti-fraud live human validation: replies only.

## Words

- No em or en dash; no "plus" as a connector; no "so" introducing a benefit; no corrective "X, not Y"; no "positioned as"; no "objective" about our data; no "let"; none of the hard-bans card words; US spelling.
- **Card wording is not copy.** Lane notes, targets, rule sentences and sample sentences are instructions; only the compliance lines, the boundary line of the use-case pack and the facts under «Facts you may cite» go into a message verbatim.
- No UTM or tracking parameters on any link.
