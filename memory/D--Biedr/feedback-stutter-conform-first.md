---
name: feedback-stutter-conform-first
description: "Piotr's «błąd płynności klatek» shots: conform to 25 fps 1:1 with the plate first, then the other fixes"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 78d3a567-18ea-4cbb-ad4d-841207747b21
  modified: 2026-12-20T07:46:41.836Z
---

For every shot Piotr flags as «błąd płynności klatek», the first step is conforming the take back to 25 fps 1:1 with the plate (plate TC, plate frame count), then a stutter check against the plate. Only after that do the other fixes on that shot (e.g. the ŁOSOŚ hyphen on fish0075_b).

**Why:** Artem 2026-12-20. The jumps come from colleagues' 24 fps pipeline (every 25th frame dropped, _out at TC 00:00:00:00), see frui0030 / meat0120.

**How to apply:** in the shot brief for these shots, put conform first; the rule with the check numbers is in `D:\Biedr\_tools\cards\shot_tech.md`, section Takes (since 12-22; the 12-20 brief is archived in `D:\Biedr\_tools\_archive\brief_conform_201226.md`). Related: [[seedance-stutter-byteplus-smoothness]], [[feedback-out-timecodes]].
