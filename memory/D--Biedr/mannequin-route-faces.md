---
name: mannequin-route-faces
description: "Face swap that keeps the plate face: 2 Seedance edit passes - face -> blank white mannequin head, then mannequin -> actor from refs (works, Artem 2026-12-08)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-08T17:51:11.038Z
---

When a Seedance edit person swap keeps the plate actor's face (prompts like "replace the face completely" don't help), use the **mannequin route**, two edit passes on the whole take:
1. Pass 1: the person's face (ears, neck) becomes a smooth matte white 3D mannequin head with no features. The source is the current take (it already has the right hair and clothes). Optional material ref: Artem's example clip `D:\Biedr\_tmp\88a714a2-981c-423e-bd9d-c1be921bbc61.mp4` (a faceless white mannequin). Seedance also dropped the hair, and that is fine.
2. Pass 2: the mannequin head becomes the actor's face and hair from 3 face refs (front smile, 3/4 smile, 3/4). The source is the pass 1 take, generated at 1080p (NOT a 480p draft: a draft source made DAIRY 10 soft, 41 % of plate sharpness, found 2026-12-09). Drafts only to test that the route works; the kept chain runs 1080p on every pass.

**Why:** Artem confirmed on 2026-12-08 that it works on faces («підхід з манекеном на обличчях працює, запиши собі»). The case was WIECEJ DAIRY r057 / shot 10 A003C028 Anna: v3 and the face crop both kept the plate woman's face, while `WD_A003C028_anna_manekin_v1` followed by `WD_A003C028_anna_zmanekina_v1` gave Anna's face.

**How to apply:** offer this route as soon as a face swap stays too close to the plate. On products it was being tried at the same time (`WD_B003C012_puszysty_manekin_v1`, a blank white tall cup): its result was not known when this note was written. Related: [[feedback-chain-whole-take]], [[feedback-video-draft-480]].

**Products on a mannequin shot (Artem 12-09, MOJA MA GROCERIES):** every pass runs from 0 at 1080p, no drafts. Pass 1 goes straight from the graded plate (plate face -> mannequin; hair and clothes stay). Pass 2 is mannequin -> actor, sent to the client. The actor is approved first. After the OK, pass 2 is regenerated from the same mannequin take with the actor + product in one prompt, so the final stays at 2 passes from the plate. Never add a third pass for the product (DAIRY 12: a third pass = 50 % of plate sharpness).

**Mannequin material ref (since 2026-12-09):** use `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\2027\MOJA_MA\GROCERIES\01_STYCZEN\source\A006C005_AP\ref\manekin_head_sheet_v1.png`. It is a 4K Nano Banana sheet, 5056x3392, 17 MB: 8 views of a matte white female mannequin head (Flow job a6826b77). Artem asked for it to replace the low-quality `manekin_bialy_ref.png` (1534x1037).

**Held products too (2026-12-10, FISH fish0080):** when edit keeps a held pack whatever the prompt (here the plate pack came back in every edit and reference test), pass 1 "the pack -> plain matte white prop of the new shape, no print" worked in every frame on the first try (`WF_A008C008_manekin_v1`). Pass 2 then turns the white prop into the product.

**Clear packs (fish0080, 2026-12-10 evening):** a CLEAR/empty mannequin fails (frosted white, or the plate pack comes back in blurred frames); an opaque WHITE one leaves white square edges in pass 2. What worked (Artem: good take, zmanekina v5, job fe9b505c): pass 1 = opaque matte LIGHT GREY prop in the real pack's shape (very rounded corners, rim, ribbed walls), no refs; pass 2 = "the grey material becomes clear plastic" + fillet + print, refs wizka + sheet + views from below. Size changes (smaller pack) go into pass 1 too.
