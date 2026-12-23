# Readable shelf prices -> SUPER CENA tags (groc0090 method, 2026-12-17)

Use when the client asks to hide readable prices on the shelf rails of a live-action store shot (Piotr 12-10: readable shelf prices -> the generic Biedronka SUPER CENA tag). Worked on MOJA MA GROCERIES groc0090 (A006C005, 97 fr 4K source) and was released to _out and the preview.

## Which route to try first (2026-12-22)

The mask pipeline below is the fallback, not the first thing to try. Three other shots got the tags by prompting with a tag reference:
- snac0040: one pass «empty rails», then a pass for the tags on the empty-rails 4K with ONE image ref (holder and card cropped from the Fussini clip). The first draft was good. The tags take was 13-19 % brighter than the clean shelf take and squeezed (sx 1.0100); the tags are readable only in the close-up.
- snac0050: the whole aisle was replaced in one pass with a Fussini crop among the refs; the prompt asked only for blank cards and the tags came anyway (Artem: tags OK).
- home0210: a pass with a Fussini frame as ref replaced the EXISTING tags on a shelf that stayed (v1 without the frame: tags 3x too big; v2 right); comped through 9 tracked masks, one white e-label missed.

Order:
- (a) The whole aisle is replaced in the pass: ask for the tags in that same pass, a Fussini crop among the refs.
- (b) The shelf stays, or the old tags survive the shelf pass (snac0040: 2 of 2 tries): empty rails first, then the tags with the Fussini crop, matte over the clean shelf take. Only if Artem wants to save a pass: first ONE draft straight over the existing tags with the Fussini ref (worked on home0210, failed on groc0090); if it misses, go on with the empty rails.
- (c) Fallback: the groc0090 pipeline below.

Fussini clip: `X:\BiedronkaPricesOnGoing2026_231510\vfx\assets\BEAUTYSHOT_PRODUKT\MP4_KREACJA\4_B001C040_251019_ROKM_Fussini.mp4`.

## Why the plain prompt route failed on groc0090

This is the case of tags changed over existing tags while the shelf itself stays. Why it failed here is not known. home0210 did the same thing (existing tags, the shelf stays) and it worked, so «old tags on a shelf that otherwise stays» does not explain it; groc0090 had a rail example among its refs too, so the ref alone does not explain it either.

Seedance edit with "replace every price label with the SUPER CENA tag" (marked guide frames with arrows, the tag png, a rail example) is unstable:
- v1: replaced EVERY label right, but bright, glowing lemon yellow, digits left, no lettering.
- v2: every label replaced with readable lettering, but too bright and the letters filled the card.
- v2a: muted colour right, but the white labels were left as they were.
- v3: every tag came out white/grey. The cause was the words "darker, greyish ochre".
- v4 to v6 (v1 prompt + a muted tag ref, + a comped still ref): Seedance kept the plate, so nothing was swapped.

Colour words in the prompt don't control the tag colour. The more the prompt says "same colour and brightness as Video 1", the more Seedance leaves the labels alone. One generation is enough to find where the labels are; do the rest in pixels.

## The pipeline that worked

Scripts: `scripts/supercena/` in this skill. A copy is also in `D:\Biedr\_tools\supercena_pipeline\`. Constants such as the ref frame, component ids and paths sit at the top of each script, so edit them per shot. Run with `uv run --quiet --with numpy --with opencv-python-headless python -I <script>`. Temp files go to `D:\Biedr\_tmp\<shot>_cena\mask\`.

1. **Detector pass, a 480p draft.** Make a Seedance edit draft that turns every price label into a bright SUPER CENA tag; the v1 prompt is good for this. Bright and glowing is fine here. Check only that every label was hit and nothing else.

2. **Label mask from the draft.** Run `v1mask.py <24 fps source> <draft take>`.
   - It decodes both clips at 854x480. A label pixel is one where the draft is yellow (H 12-35, S>120, V>150) AND brighter than the source by more than 90 (sum of RGB).
   - It cleans the result with an open 2x2 and a close 5x5, then writes `M.npy` (frames x 480 x 854), plus `S.npy`/`A.npy` and overlay pngs.
   - Look at the overlays: on groc0090 it caught every rail label as a clean rectangle and nothing else.

3. **Prefilled source.** Run `fill4kb.py <4K 24 fps source> <out.mp4>`.
   - The mask goes up to 4K: blur 0.9, cubic, threshold 0.42, dilate 9 px, feather 3 px.
   - Every label face becomes a flat muted ochre: BGR (12,67,115), times the label's own smoothed brightness (normalized blur, sigma 30, inside the mask, clipped 0.55-1.15). This removes the digits and keeps the shelf light. Grain sigma 2 is added.
   - Output: H.264 crf 12, same frame count. Put it in `<shot>\source\` (MD5 after the copy).
   - This file is already a valid compo fallback: the flat fill in the card colour, rule 12-16.

4. **Seedance prints only the logo.** Use `mk_snippet_v7_example.py`. This is a new snippet on the prefilled source, a 480p draft first and then 4K. Prompt: "on every plain ochre card print the SUPER CENA! logo of Image 1; the card keeps its colour, brightness, size; soft lettering that only looks like SUPER CENA is enough".
   - Refs:
     - Image 1 = the tag graded to the plate label colour (`<shot>\source\ref\*_supercena_tag_plate_ochre.png`, 1262x541 with a dark holder margin).
     - Image 2 = a still crop of the shot with 1-2 labels already swapped (`comp_still.py`: warp the card into the detected label quads, grade it to each label's lit face, blur 2.2, add grain).
   - Ref aspect must be 0.4-2.5: pad thin images, never send a 1080x230 crop.
   - groc0090 4K v7: every card muted with soft SUPER CENA, stutter 0, X-squeeze sx 1.0111.

5. **Matte.** Run `matte4k.py <out.mov>`: the same mask with a 17 px dilate and feather 3, written as ProRes 422 HQ grey, 4K, 24 fps. Put it in `<shot>\roto\`.
   - Check the outline over the X-fixed take (stretch the take by sx around the centre): every card must sit inside the outline.

6. **Wrong cards.** If Artem marks cards that are not price labels (groc0090: two cards under the honey hangtags), run `drop_h.py`.
   - Pick the component ids on one frame (an ids overlay png).
   - Track their quads through every frame with an ORB + RANSAC homography on the source, frame to frame, forward and back.
   - Drop the matte components that are more than 50 % inside the dilated quads. Also drop thin components (w < 0.8 h, which are hangtag edges, not labels).
   - Overlap-only tracking gets lost in fast camera moves, so use the homography.
   - Write `M2.npy`, render the matte as v2, and swap the footage in AE (`item.replace`, conform 25 again).

7. **AE** (ask 2027 for the slot first). The take and the matte go into `_MASTER\<shot>`:
   - Conform 25 fps. Start = the source's first _out frame / 25 (groc0090: 13/25 = 0.52 s).
   - The shot comp is 1080, so scale is 50 %; the take gets 50 % x sx in X. Anchor at the centre of the 4K frame, position at the comp centre.
   - The matte sits above the take: `take.setTrackMatte(matte, TrackMatteType.LUMA)`. Both layers get the Orange label.
   - Check the OUT comp frames inside EDIT IN-5 .. OUT+5. Delete the `Solids` folder that ae_render_frame leaves. Save, purge undo, send "AE free".

## Rules learned

- The source for the detector and the final pass is the current _out (`<shot>_out4K_24fps_fNNN_97fr.mp4`), so the take already carries the actor pass and grade and only the tags come from it.
- The tag colour is the colour of the yellow labels in the plate itself, sampled (~RGB 115,67,12 on groc0090), not the printed tag (247,166,0).
- All tags are identical, including the ones over white or grey labels (Artem: "вони всі мають бути однаковими").
- The lettering size is like the real tag (Fussini rail ref), about half the card, never edge to edge. Soft letters are OK.
- Check the matte against the latest edit range, and keep the layer start/end outside EDIT IN-5 .. OUT+5.
