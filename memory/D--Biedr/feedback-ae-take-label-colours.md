---
name: feedback-ae-take-label-colours
description: "AE label colour per kind of AI generation in shot comps (woman/actor swap pink, face crop fuchsia, man blue, product orange), for every shot"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-08T12:50:04.540Z
---

Artem (2026-12-08): in AE shot comps colour AI takes by kind of generation, so the passes are told apart at a glance. Same on the layer and on its footage item in FOOTAGE\AI, in every shot:
- woman actor swap (e.g. Anna takes `WD_*_anna_*`): **Pink (label 4)**
- face crop pass of that person (`WD_*_anna_face_*`): **Fuchsia (13)**, a colour close to her swap
- man actor swap (e.g. Pawel `WD_*_pawel_*`): **Blue (8)**
- product pass (e.g. `WD_*_klinek_*`): **Orange (11)**
- graded plates stay as they are (Green 9 layers); comp labels keep their status meaning (Yellow IN PROGRESS, Green DONE), TECH comps Purple (see [[feedback-tech-renders-colour]]).

**Why:** several passes are stacked in one comp (person, face, second person, product); one colour for all (it was Aqua) made them hard to tell apart.

**How to apply:** set the label when importing a take; a new kind of pass (another actor, another product) gets its own colour not used above, and a crop/fix pass of the same subject a colour close to its parent. Applied first in WIECEJ_DAIRY_STYCZEN_AP_v002.aep. Related: [[feedback-ae-variants-one-comp]], [[feedback-ae-names-from-flow]].
