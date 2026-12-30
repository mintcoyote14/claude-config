---
name: feedback-render-only-changed-frames
description: After a change in part of a spot, rerender only the frames where the change is visible, over the old DPX, not the whole spot
metadata:
  type: feedback
---

When only a part of a spot changes, render only the frames where the change is visible (Artem 2026-12-30).

**Why:** no need to redo 750 frames for one plansza.
**How to apply:** aerender with `-s`/`-e` of the changed range into the same comp-name subfolder, then check the count, the first/last frame and that the neighbours are untouched. Change seen in the whole spot (logo, common legal) = its whole range. Related: [[feedback-dpx-subfolder-comp-name]].
