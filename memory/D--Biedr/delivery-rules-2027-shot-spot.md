---
name: delivery-rules-2027-shot-spot
description: "Team chat 2026-12-09 evening (Piotr, Artur, Weronika) - source per shot in vfx\\shots\\PRODUCTION, ProRes overwrite in vfx\\_out\\SHOT_SPOT, preview to output, labels/prices only after client OK"
metadata:
  node_type: memory
  type: project
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-10T08:06:40.175Z
---

Rules from the team chat of 2026-12-09 21:35–23:00 + 12-10 08:41 (Piotr Kłosowicz, Artur Świerczewski, Weronika Pawłowska):

- **Work paths**: `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\<SPOT>\<shot>\source\<shot>.mov` = copy of the graded file (forget the `grading` folder, per Artur). E.g. `...\PRODUCTION\MOJA_MA_GROCERIES\groc0110\source\groc0110.mov`.
- **Delivery**: ProRes goes to `X:\BiedronkaMojaMaWiecej2027_233050\vfx\_out\SHOT_SPOT\<SPOT>\<shot>.mov`. These files are used in the edit and get overwritten in place. Keep the same length and camera timecode, and release only that range (anything sticking out left/right is ignored). Format: ProRes HQ 3840x2160 25 fps, 16:9 with side bars. With a temporary Full HD take, match it to the picture in source. Previews (mp4) still go to `output\<campaign>\<spot>\<date>` (Weronika: "Prev do output, ProRes do out").
- **Two-stage rule (Piotr)**: first do what the client asked (actor swap, aisle/product swap) in HD for the edit and the client. Only after the client accepts a shot: upscale to 4K, make labels readable, replace price tags with generic ones carrying the logo "Od zawsze na zawsze". Closeups only; in wide aisle shots blurry labels/prices stay as they are, unless the edit uses a close phase of the shot.
- Generic price tag ref (Artem 12-10): `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\CENOWKI\cenowka_od_zawsze_na_zawsze_v001.png` (red e-label, round «OD ZAWSZE NA ZAWSZE / CODZIENNIE NISKIE CENY» logo with the ladybird, barcode, no price). Marcin replaced labels by marking them on a still (boxes A/B) and guiding the video model.
- Piotr 12-10 09:39 (final): in CLOSEUPS everyone must replace the labels/price tags so that no concrete prices are visible; in WIDE shots where the sides are soft, leave them or add extra blur in post to hide them.
- **Seedance source format (Artem 12-10):** always 16:9 1920x1080 (24 fps cut) from the shot file in PRODUCTION\<SPOT>\<shot>\source\<shot>.mov, side bars included. No 4:3 / bar-less crops (tested: FISH has no 4:3 graded plates, the 3:2 picture fits no Seedance ratio, crops cut actors/products at the edges). Artur may prepare a template work project for the formats.
- **Artem 12-10 (confirmed)**: ProRes of finished changed shots -> `vfx\_out\SHOT_SPOT\<SPOT>\` (e.g. `X:\BiedronkaMojaMaWiecej2027_233050\vfx\_out\SHOT_SPOT\WIECEJ_FISH`); mp4 previews -> output as before; successful generations (takes Artem accepts) are copied into the shot's genai: `vfx\shots\PRODUCTION\<SPOT>\<shot>\genai\` (MD5 check; leave its `_publish` subfolder alone). **Work files go to the shot, not the shared spot project (Artem 12-10 13:20: «всі ці файли кидаєш в соурс самого шоту, не загального проекту»):** 24 fps Seedance cuts, TECH renders, intermediate takes (mannequin passes) -> `vfx\shots\PRODUCTION\<SPOT>\<shot>\source\`, refs -> `...\source\ref\`. Not into `vfx\shots\2027\<CAMP>\<SPOT>\01_STYCZEN\source\<clip>_AP\`. FISH fish0070/fish0080 files were copied there 12-10 (MD5) and the 4 FISH snippets relinked; old copies in A009C007_AP / A008C008_AP still exist (Flow nodes pasted earlier point at them). Takes already in the 2027 source folders (GROCERIES, DAIRY, old FISH) stay there as they are (Artem 12-10 "зараз ок"); the genai rule applies to new takes and to any shot we change from now on.
- groc numbering ≠ our comp numbers. Matched by timecode: A006C010 (our 14) = groc0110, A006C005 (12) = groc0090, A005C054 (18) = groc0150, A005C038 (19) = groc0160. A005C032 (13) has no TC match (check before use).

**Why:** this replaces the earlier delivery path. The labels/4K stage is deliberately deferred until after client acceptance.
**How to apply:** read source from PRODUCTION, write ProRes into _out\SHOT_SPOT only after explicit OK (it overwrites a shared file on X:), preview to output. See [[output-folders-2027]], [[feedback-no-4k-generation]].
