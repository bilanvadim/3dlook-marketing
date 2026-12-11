# Illustration review, round 2: What Body Data Should Be Included in a GLP-1 Patient Progress Record?

Review date: 2026-12-11
Images reviewed:
- Cover: `glp-1-progress-record-entry-three-field-groups-cover.webp`
- Image 1: `glp-1-record-body-sites-weight-lean-fat-mass-fields.webp`
- Image 2: `glp-1-progress-record-two-dated-entries-same-protocol.webp`

Checked against: the article text, the round 2 notes (`illustrations.md`, 2026-12-10) and the round 1 review.

## Summary

The content fixes from round 1 all landed. What's left is the visual system: too much blue and text that's too small to read once the images are scaled down. There are also a few punctuation and format misses.

## Too much blue

### Cover
I count four or five layers of blue: navy background, blue panel, blue group boxes, blue chips and periwinkle labels. With everything in one hue, nothing ranks above anything else. The green "Processing status" chip is the only element that stands out, and it's the least important one.
**Fix:** keep the navy background, make the chips neutral (white outline, white text) and use saturated blue only for the 1/2/3 badges.

### Image 1 (worst)
A blue glowing figure on a blue background next to a blue panel. The waist and hip rings and the dashed callout lines almost disappear.
**Fix:** make the silhouette white or light grey so the rings and callouts can be the accent.

### Image 2 (fine)
A light background with blue as the accent is exactly the balance the other two need, so use it as the reference.

## Readability

At a ~750 px blog column, these images display at about 40% of their size. At 375 px mobile, it's about 20%.

### Image 2
13 rows per card means about 9 px values on desktop and about 4 px on mobile. The middle badge's backing line, "Same instructions version, no fallback", is the smallest grey text in the set, yet it carries the image's main claim.
**Fix:** make that line larger, or cut rows or make a vertical mobile version.

### Cover
15 chips and 5 small-caps sub-labels. At feed size the panel turns into texture, which is acceptable for a cover, but then the disclaimer must still be readable, and right now it's small and low-contrast.
**Fix:** enlarge the disclaimer and raise its contrast.

### Image 1
The dashed callout lines and the "Recorded at each scan" placeholders get lost at any size below full.
**Fix:** thicken the callout lines and raise the placeholder contrast, or drop the placeholders.

## Other misses

1. **Oxford comma.** "Body fat %, lean mass and fat mass" (image 2) and "organs, bone and fluids" (image 1) both need the comma. The article's own sentence uses it ("organs, bone, and fluids").
2. **Disclaimer wording on image 1.** "Illustrative figure, not a scan." isn't the agreed wording. Either use the standard line, or log the deviation in the notes, since "3D" is wrong for a flat silhouette. **Open question:** do we want a standard wording for silhouettes?
3. **og:image crop.** The notes have no og:image crop. A 1.91:1 crop of the cover (1200×628) cuts off both the disclaimer and the logo. Make a separate crop with both inside the safe area.
4. **Headline condition (optional).** "Same fields at every entry" drops the article's condition, so it should read "every successful entry". Optional, since both sample entries show Success.

## Lessons for the agents

1. **Use color to rank information, not to fill space.** One background tone, neutral text and data, and one saturated accent for the single thing that should stand out.
2. **Check every image at the size readers will actually see it,** in a blog column and at mobile width, before delivery.
3. **The text that carries a claim must be among the easiest to read,** never the smallest grey line.
4. **Run punctuation checks on all image text,** including footers and caveats copied from the article.
