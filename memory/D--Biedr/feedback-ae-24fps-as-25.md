---
name: feedback-ae-24fps-as-25
description: any 24 fps file that comes into an AE project is always interpreted as 25 fps (conform 1:1), never left at 24
metadata:
  type: feedback
---

A 24 fps file brought into AE is ALWAYS interpreted as 25 fps (Interpret Footage, `mainSource.conformFrameRate = 25`), Artem 2026-12-30 while assembling the MOJA MA MIX T1A spot.

**Why:** 24 fps in a 25 fps comp repeats a frame every second = stutter; 1:1 frames do not.

**How to apply:** set it right after the import, for raw takes from the generators and any other source; before a render check OUR footage (plansza videos, takes we import) for native 24 (23.976) and no conform. **Shots already in the edit are not touched** (Artem 12-30, same day: «інші не чіпай з монтажу, лише наші»): I had conformed three groceries shots in the Mix and had to revert. See [[feedback-stutter-conform-first]].
