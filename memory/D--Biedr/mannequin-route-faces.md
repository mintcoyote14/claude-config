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
2. Pass 2: the mannequin head becomes the actor's face and hair from 3 face refs (front smile, 3/4 smile, 3/4). The source is the pass 1 take (a 480p draft is OK as the source). Artem finalizes the pass 2 draft.

**Why:** Artem confirmed on 2026-12-08 that it works on faces («підхід з манекеном на обличчях працює, запиши собі»). The case was WIECEJ DAIRY r057 / shot 10 A003C028 Anna: v3 and the face crop both kept the plate woman's face, while `WD_A003C028_anna_manekin_v1` followed by `WD_A003C028_anna_zmanekina_v1` gave Anna's face.

**How to apply:** offer this route as soon as a face swap stays too close to the plate. On products it was being tried at the same time (`WD_B003C012_puszysty_manekin_v1`, a blank white tall cup): its result was not known when this note was written. Related: [[feedback-chain-whole-take]], [[feedback-video-draft-480]].
