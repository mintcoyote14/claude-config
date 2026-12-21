---
name: price-tags-super-cena-2027
description: "Piotr 2026-12-10 (Teams, Everyone): in every close-up with readable shelf prices, the shelf price tags become the generic SUPER CENA tag"
metadata:
  node_type: memory
  type: project
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-10T13:36:41.954Z
---

Piotr Kłosowicz, Teams 2026-12-10 14:35, to Everyone: in all shots with close-ups where product prices are visible, the price tags at the shelves are changed to the generic SUPER CENA tag.
Artwork: `X:\BiedronkaMojaMaWiecej2027_233050\client\MOJA_MA\20261210\SUPER_CENA.jpg` (877x760, ochre background, dark-grey "SUPER CENA!", rust-red open rounded frame).

**Why:** the client doesn't want real prices readable in the spots.
**How to apply:** when a shot (MOJA MA or WIECEJ) shows readable shelf price tags in close-up, plan the SUPER CENA swap for it; which shots and when is Artem's call (ask). Wide shots with unreadable tags are not in scope. Piotr 12-11: SUPER CENA must show in every such close-up; if a take missed it, check the shot's phase and swap it in compo. Related: [[delivery-rules-2027-shot-spot]], [[feedback-packs-labels-change-only-listed]].

**Real shelf tag (Artem 2026-12-16):** `X:\BiedronkaMojaMaWiecej2027_233050\client\PRZEDPRODUKCYJNE\20261214_SUPERCENA\Tag_100x39_loja_SUPER_cena_cut_*.png` (100x39 mm wide tag, back + supercena layers, barcode at the right; A5 = poster). Tags are fitted in compo to the frame light; a Seedance pass may try replacing all visible tags first.
**Size/look example (Artem 2026-12-16):** `X:\BiedronkaPricesOnGoing2026_231510\vfx\assets\BEAUTYSHOT_PRODUKT\MP4_KREACJA\4_B001C040_251019_ROKM_Fussini.mp4` — SUPER CENA tags are minimal cards in thin dark holders on the rail, ~3x smaller than ordinary price tags (Seedance v1 made them too big).
**Look (Fussini example):** slim dark-grey holder with thin bezel clipped flush into the grey rail, height ~ rail height, one tag per 2-3 packs, orange matte card with black SUPER CENA! in the red open frame + barcode strip right, soft light, plain rail between tags. Crop: X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\MOJA_MA_HOME_CARE\home0210\source\ref\supercena_rail_example_Fussini_f040_crop.jpg
**ALL readable tags (Artem 2026-12-16):** replace every visible readable price tag — white paper, orange/yellow, white electronic e-ink labels, all kinds; name the kinds in the prompt (home0210: Seedance swapped the yellow ones, missed the white e-label) and check every rail in EDIT IN-5..OUT+5 after the take.
**Marked guide frame (Marcin, 2026-12-16):** outline every tag to swap on a source frame (boxes = plaques, arrows = small shelf labels, lettered captions A/B), pass it as an image ref: replace exactly the marked ones, marks never appear; mark 2-3 frames for a moving camera. Example D:\Biedr\refs\supercena_marked_guide_example_Marcin_20261216.webp. Our tracked tag quads (D:\Biedr\_tmp\home_care\matte\track_tags.py) can draw these marks automatically.
**Scope update (Weronika + Artem 2026-12-16, overrides ALL):** swap only the most readable tags (close-ups); wide shots -> blur tags in compo; varied unreadable tags may stay. Run what we have through Seedance once; what it swaps is OK, what it misses is not chased - list it and hand to the producers.
**Blurred tags (Artem 2026-12-16):** if a tag is blurred, just paint its face in compo in the SUPER CENA card colour (flat fill under the shot light/blur), no lettering - it cannot be read anyway.

**2026-12-17, the working method (groc0090, released):**
- skill ai-video-edit section 4E; full steps in `D:\Claude\skills\ai-video-edit\references\supercena-price-tags.md`; scripts in `scripts\supercena\`, copy in `D:\Biedr\_tools\supercena_pipeline\`.
- Steps:
  1. A Seedance 480p draft is used only as a tag detector.
  2. Tag mask = draft vs source, per frame, scaled to 4K.
  3. 4K source with every tag prefilled flat muted ochre, digits gone. This is already a compo fallback.
  4. Seedance only prints a soft "SUPER CENA" on the cards.
  5. In AE: the take under a luma matte from the same mask; wrong cards are dropped via homography tracking.
- Prompting the colour or lettering alone was unstable (v2–v6).
- Use it for groc0140, groc0150 and the HOME CARE tags.

**THE look reference (Artem, again 2026-12-21: «тут приклад як мають виглядати ці цінники», about the yellow SUPER CENA tags on the shelf rails):** `X:\BiedronkaPricesOnGoing2026_231510\vfx\assets\BEAUTYSHOT_PRODUKT\MP4_KREACJA\4_B001C040_251019_ROKM_Fussini.mp4`. Every SUPER CENA rail tag (Seedance logo pass, AE corner pins, approval stills) must look like that clip: small cards in slim dark holders flush in the rail, about 3x smaller than ordinary price tags, one per 2-3 packs, plain rail between them. Give it to every branch that does tags, and check takes against it.
