# Katerina Galich · FitXpress pilot-cohort post (one-off, 2026-11-28)

Hlib Hlazovyi wrote a LinkedIn post for Katerina Galich (`linkedin-katerina`, CEO, UK) and sent it to Vadim in the
Slack DM on 2026-11-28 (D0CC6GESJ90, announced in ts 1795877553.517059, text in ts 1795877660.009299), with no image.
Vadim (11-30): «подивись що там гліб нового писав в слак і візьми в роботи якщо щось є».

Status: text sent to Hlib on 2026-11-30 (Vadim «глібу тільки пост відправ»): DM ts 1796028422.797319 (ru review +
final text in a code block). The sound video followed the same day (Vadim «так»): F0CMYD3HV1Q, ts 1796030006.775219, video/mp4.
Both went to Vadim's Telegram first (video 6867, text 6868).
Hlib publishes from the profile owner's account.

## Files

| Path | What |
|---|---|
| `post/hlib-draft-v1.md` | Hlib's text as sent (148 words, post-lint PASS) |
| `post/post.md` | Edit: 164 words, post-lint PASS (only the one-off `design_tip` / `cta` warnings) |
| `video/composition/index.html` | HyperFrames composition, 1080×1350, 26 s (edit THIS) |
| `video/build.sh` | Copies the composition + product imagery to `~/.cache/mvb-social-video/oneoff-…/feed/`, runs `check`, renders with `hyperframes@0.9.1`, writes the MP4 to the private repo |
| `video/sound.py` | House sound rules on this composition's scene times (bed from the private library, earshot effects, −14 LUFS) |
| `video/sound.json` | Bed, licence, beat fit and mix levels of the sound version |
| `video/feed-sheet.jpg` | Frames from the final MP4 (two from scene 1, one from each other scene) |
| `~/3dlook-marketing-private/social-video/2026-11-28-katerina-pilot-cohort/` | `…-feed.mp4` (silent) and `…-feed-sound.mp4` |

## Text review

The angle is new against the other fitness one-offs (Nick retention, Katya progress noise and premium tier, Vadim
records and check-in order, Olena consent) and Katerina's article posts. It is the live landing's own Pilot block
("Start with a member cohort, then scale on a fixed monthly plan") and its FAQ "Will adding a scan step reduce
onboarding completion?" Nearest neighbour: Katya's bariatric article post (baseline and evaluation period set before a
pilot), a different profile and vertical.

- **The teaching point was missing its main step.** The landing says outcomes are measured "against criteria agreed
  before the pilot". Hlib's draft had the two groups but no criteria. Now the rule of the post: "set the pass criteria
  before the first member scans."
- **"You compare completion and repeat check-ins."** The comparison group does not scan, so scan completion cannot be
  compared between groups. The FAQ separates the two: onboarding completion is compared with the usual flow, scan
  completion is measured on its own. The decision metric (day-30 and day-90 retention against the comparison cohort)
  was missing.
- **"Small cohort test", "one group / another group".** The landing asks for a comparable cohort, assigned at random
  where practical. Added.
- **Hook and "Teams often add features hoping engagement rises on its own".** "Changes user flow before it changes
  retention" presumes the scan changes retention; the second line is an unsourced claim about what teams do. Now: cost
  shows on day one, any effect on retention takes until day 30 or 90 to show. No promised uplift.
- **"No extra hardware and no integration fee".** True and public, but Katerina's brief says to avoid product features
  and pricing in the CEO voice. Dropped; one product sentence stays.
- **"does not replace a coach"** → the house line "doesn't replace a coach".
- **Kept:** the cohort-test angle, onboarding or first check-in, "your platform chooses where the scan sits and what
  members see", Hlib's closing question, the link as the last line. No emoji.

## Video

1. Hook from frame 0: "A new check-in step shows its cost on day one." A line fills from day 1 to day 30 and day 90;
   "Any effect on retention takes until day 30 or 90 to show."
2. "Set the pass criteria first." A criteria card ticks four rows (onboarding completion, scan completion, day-30 and
   day-90 retention), then the strip "Set before the first member scans" closes it.
3. "Two comparable cohorts." 36 dots (members, not data) split at random into Cohort A (scans at onboarding and the
   first check-in) and Cohort B (the usual check-in flow). Three rows show what is read and in which cohort: early,
   onboarding completion (A and B); early, scan completion (A only); decide, day-30 and day-90 retention (A and B).
4. "FitXpress · in your app": "Two guided phone photos." Real capture UI (`capture-person-and-phone.webp`), chips
   80+ body measurements · Body composition estimates · Under 45 seconds.
5. Close: "Criteria first. Then the first scan.", CTA, landing URL, medical-device line.

No result figures and no pass marks anywhere. No pounds or inches (`capture-flow-three-phones.webp`,
`setup-parameters-phones.webp` and `lifestyle-person-with-app.png` show lb/in, so they are out). HyperFrames `check`:
0 errors. Sound: CC BY bed without credit (Vadim, 2026-11-16).
