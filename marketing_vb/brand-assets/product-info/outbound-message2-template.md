---
product: fitxpress
type: outbound-template
applies_to: message-sequencer (Message 2)
created: 2026-07-21
owner: Vadim
---

# Outbound - Message 2 Template & Style

> Source of truth for how `message-sequencer` writes **Message 2** of the 2-message company sequence.
> Message 2 is sent in **English** on LinkedIn **+5 days after Message 1**, and only when the prospect accepted the connection, received Message 1, and **did NOT reply**. (In Closely the sequence auto-stops on a reply, so this fires on silence only.)
> Set by Vadim, 2026-07-21.

## Hard constraints

- **Language:** English.
- **Length:** ≤ **550 characters** total (greeting + body + link + signature, everything counted).
- **First person**, from the sending profile owner (Katerina / Nick / Olena / Kateryna / Vadim).
- **Signature:** first name only, **no title / role**.
- Output **only the message**. No subject line, no preamble, no commentary.
- **Short, honest, expert, conversational.**

## Banned (hard FAIL, brand-checker enforces, CLAUDE.md §6), same as Message 1

- **No long dash of any kind (— or –).** Use a period, a comma, a colon, or a plain hyphen "-".
- **No triple parallelisms.** One or, at most, two concrete points.
- **No "It's not just X, it's Y"** (and avoid the casual "not just …" / "not only …" version too).
- **No banned words:** leverage, utilize, harness, robust, seamless, comprehensive, delve, navigate (figurative), tapestry, realm.
- **No generic AI openers, no clichés** ("I admire your mission", "excited about your journey").

## Purpose

The follow-up after silence. **Lead with the value we can bring to them and their company**: a concrete outcome for their world, grounded in what we've seen in their vertical, not a feature list. Frame from experience and observation, not selling. Close with a **demo-call offer + calendar link** (the sending profile's own link). **Exception: the `vadim` profile has no calendar account, so instead of the demo-call offer + calendar link it closes with a short soft conversational ask (same style as Message 1: "Might be worth a quick chat?"), then the signature. No calendar link.**

## Structure (in this order)

1. `Hi {first_name},` (a light re-touch is fine; this is a follow-up, keep it natural).
2. **One or two sentences of concrete value** for them / their company: the outcome we help with, tied to their vertical and the campaign hypothesis. This is the core of the message.
3. **Demo-call offer + calendar link** as **plain text** (the sending profile's link, from the table below). Keep the offer short ("Worth 15 min?", "Grab a slot:"). **`vadim` profile only: no calendar link. Replace this with a short soft conversational ask in Message 1 style ("Might be worth a quick chat?", "Open to a quick chat?", "Worth a quick chat to explore?"), then the signature.**
4. **Signature**: first name only.

## Calendar links (per profile): use the SENDING profile's link

| profile | calendar link |
|---------|---------------|
| katerina | https://meetings.hubspot.com/katerina-galich |
| nick | https://meetings.hubspot.com/nick-omelchak |
| olena | https://meetings.hubspot.com/olena-kudriavtseva |
| katya | https://meetings.hubspot.com/kateryna-boichuk |
| vadim | **none — no calendar account. Use a soft ask instead of the CTA (see below).** |
| hlib | **none — Vadim 2026-12-17: no calendar link in Hlib's messages. Use the soft ask, as for vadim. Hlib does not run calls himself and hands them to sales (Vadim 2026-12-26): never "I can walk you through", see `outbound-reply-kit.md` «Calls for `hlib`».** |

**`vadim` has no calendar: write his Message 2 WITHOUT the demo-call offer and WITHOUT a calendar link. Instead close with a short soft conversational ask in Message 1 style ("Might be worth a quick chat?"), then the first-name signature (structure step 3).** For every other profile, insert its own link as plain text (no markdown, no shortener); never reuse another person's link, never invent one. If a listed link is ever blank/missing → STOP and ask Vadim.

## Example (Katerina)
```
Hi Lynn,
Quick follow-up. Where we usually help platforms like yours: members stay engaged longer when they can see real body change between visits, so early GLP-1 drop-off softens. FitXpress adds that from a phone camera, straight into the member profile.
Worth 15 min to walk through it? Grab a slot here: https://meetings.hubspot.com/katerina-galich
Best,
Katerina
```

## Notes

- Personalize the value line **per contact / vertical**. All numbers / claims come from `proof-points.md`; don't invent stats.
- Don't repeat Message 1 verbatim; this message earns the reply with value, then offers the call.
- Only the follow-up style follows this template; brand no-go rules and product accuracy (FitXpress vs Mobile Tailor) still apply.
