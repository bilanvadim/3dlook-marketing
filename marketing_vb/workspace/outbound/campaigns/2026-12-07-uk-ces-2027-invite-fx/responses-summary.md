# Responses Summary — 2026-12-07-uk-ces-2027-invite-fx (as of 2026-12-12)

## Counts
- Total responses: 2
- Interested: 1 (50%) ← **передать сейлзам**
- Maybe-later: 0
- Referrals: 0
- Decline: 0
- Negative: 0
- Questions: 1 (50%) (требует личного ответа Вадима)
- OOO: 0

## Interested — for sales handoff

### Emre Yücel — Founder & CEO — RealWorks Teknoloji A.S. (HaloScape)
- Replied to: Message 1
- Their message: «Hello Katerina. Nice to e-meet you» followed 26 minutes later by «It would be great to meet at ces»
- Extracted intent: wants to meet Katerina in person at CES 2027; no specific topic or question raised, just a plain acceptance of the meeting invite
- Suggested next step: confirm booth 55630 (Digital Health area, Venetian Expo, January 6-9) as the meeting point, with the online calendar as a fallback if he is not on-site every day. Draft reply is ready in `responses-classified.csv`, no `[CHECK: ...]` needed — booth number and dates are already confirmed in the hypothesis
- Full thread: `messages/eemreyucel.md` + response in CSV

## Questions — Vadim needs to reply personally

### Curtis Wong — Chief Operating Officer and Head of R&D — DRESIO
- Replied to: Message 1
- Their message: «In terms of what we would consider implementing, regarding body composition measurements, we'd need these (among others): Body fat percentage, Lean muscle distribution, Fat distribution... Are you using SAM 3D or something similar?... Would you be able to send me a teaser? ...on your tech solution, who you sell to, and perhaps a proposal on how you envision collaboration?»
- Question: a bundle of specifics — (1) does FitXpress output body fat %, lean muscle distribution, and fat distribution; (2) is the underlying model SAM 3D or similar; (3) requests a non-confidential teaser on team origin/expertise, how the tech is derived, customer base, and a collaboration proposal.
- Suggested draft answer (Katerina, edit to taste — see `responses-classified.csv` for the full text with a `[CHECK: ...]` line):
> «Hi Curtis, thanks for the detailed look. FitXpress runs on our own patented statistical body model, built on 9+ years of scan data. Two phone photos return 80+ body measurements and body composition estimates, including body fat percentage, in under 45 seconds. Here is a two-page overview to share with your team: {link}. Happy to go deeper on composition outputs and collaboration on a short call.»
- Flag before sending: draft does **not** confirm lean muscle distribution or fat distribution as outputs — that is not in `CLAUDE.md` / product docs I have access to, so I left a `[CHECK: ...]` line for Vadim/Hlib to verify before this goes out. Draft also deliberately does not name or deny "SAM 3D" — it states our own model instead, per the no-go rule against ceding ground on model/accuracy claims (CLAUDE.md §3).
- Full thread: `messages/curtiswongjy.md` + response in CSV

## Negative responses — pattern check

No negative responses in this batch (2 responses total). Nothing to pattern-check.

## Recommendations

- Emre Yücel (RealWorks Teknoloji / HaloScape) is a clean interested lead for an in-person CES meeting — pass to sales / Hlib for sending via Closely once the draft is reviewed; no outstanding fact-check on this one.
- Curtis Wong (DRESIO) still needs Vadim's personal read before the drafted reply goes out: confirm in writing whether lean muscle distribution and fat distribution breakdowns are outputs we can commit to, beyond body fat percentage.
- Small sample (2 responses, both from CES exhibitors rather than typical FitXpress ICP segments) — no messaging pattern to flag yet.
