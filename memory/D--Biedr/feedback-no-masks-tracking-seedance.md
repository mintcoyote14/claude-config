---
name: feedback-no-masks-tracking-seedance
description: "Masks and marked sources for Seedance are OK again (Artem 2026-12-11), but only clean, precise roto; rough OpenCV-tracked quads / pasted shelf photos like GROCERIES 14 stay out"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-11T11:14:45.704Z
---

**Current rule (Artem, 2026-12-11):** «маски і розмітки ок, перепиши правило. тільки такі грубі як ти робив не підійдуть».

Allowed:
- marked sources for Seedance edits, e.g. Jędrzej's colour-filled roto of people and products with a prompt saying which colour becomes what ([[colour-roto-source-jedrzej]]);
- AE masks to put passes back on the plate (as in fish0080: pack, clothes and mannequin heads masked over the plate).

Only if the roto is clean: it follows the real silhouette (hair, hands, sleeves, the edge of the pack) on every frame, keyframed densely enough not to slip, and covers the whole person or object.

Not allowed (what failed on 12-09, GROCERIES 14 A006C010 oil/flour shelves):
- OpenCV-tracked quads standing in for shapes;
- real shelf photos pasted into the source on those quads (`pin14_bays.py`, `pin14_left_wide.py`, drafts v5–v8);
- AE masks keyed automatically from the tracked quads.
Then Artem said «з цими масками і трекінгами більше не граємося. воно не працює»: the masks looked wrong and Seedance did not integrate the pasted photos.

**How to apply:** a marked source or mask is fine when it is precise. If I can't make it clean myself (fine roto of people), say so and leave the roto to Artem in AE instead of shipping a rough one. Content still comes from prompt + real reference photos; plain chained passes on a take stay fine ([[feedback-seedance-gen-route]]).

Related: [[ai-video-edit-pipeline]], [[feedback-seedance-gen-route]], [[mannequin-route-faces]].
