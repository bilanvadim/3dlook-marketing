# Feedback: telehealth documentation illustrations, round 2

**Date:** 2026-12-11 · **Set:** cover and images 1–4, `illustrations.md` round 2 (2026-12-10)

## Verdict

Round 2 fixed the content. Readability is now the weak point.

The cover, the pilot and the three inputs can be read at desktop size. Image 2 (record card) fails. Image 3 (side by side) is borderline. On a phone, every in-body image except the pilot fails.

Checked at two widths: a 760 px blog column (an assumed content width; confirm it) and a 375 px phone.

## By image

### 2. One scan record, three data groups: main problem

The card is overloaded, and the secondary text is about 16 to 18 px at full size, which is about 7 px in a 760 px column.

- Scan ID and timestamp appear twice, in the header chips and again in group 3. Remove the header chips.
- The "Possible statuses" legend with its note is a second layer of meaning in the smallest type on the card. Cut it, or shorten it to the three chips without the note. The article already makes the point about failed scans.
- Use the space you free up to make the group 2 list and the group 3 rows larger.

### 3. Fragmented inputs vs one structured record: borderline

- The key claim, "Same fields at every successful scan", is set as a small grey subtitle. Make it the card's second line, at the same size as the rows.
- "note, no date" and "Photo · 2.1 MB" are too small to read. Make them larger or cut them.

### 1. Three inputs, three formats: acceptable

- Fine at desktop size.
- The small grey lines ("Self-reported", "Message thread", "18:42", "Different scale, different time of day") disappear at 760 px. The bottom table carries the point, so no change is required.

### 4. Pilot: clearest image in the set

- The measures footer is light grey at about 20 px and becomes faint at 760 px. Darken it.

### Cover

- The "Illustrative example" label is faint lavender on dark glass. Increase the contrast.
- A centred 1.91:1 og:image crop cuts off the 3DLOOK logo at the top. Make a separate 1200×628 crop.

## Readability rule for future sets

- **Minimum text size at 1774 px wide:** about 24 px for any text, and about 28 px for claims, disclaimers and labels a reader needs. That comes to about 10 to 12 px in a 760 px column.
- If text can't reach that size, cut it.
- **Phones:** either accept tap-to-zoom for dense images or make vertical versions. In this set, that means images 2 and 3.
- **Check before delivery:** look at every image scaled to the article column width and to 375 px.

## Other items

- **Image 2:** the pulse icon next to "BMI and weight-related metrics" suggests vital signs. Use a neutral icon, such as a calculator or a scale.
- **Image 2:** the 3D figure has no disclaimer. If it is AI-generated, add "Illustrative AI-generated 3D figure(s), not a scan/scans." If it is a real product render, say so in `illustrations.md`.
- **Alt text, images 1–3:** add "Illustrative example", as the cover alt text already does in substance.
