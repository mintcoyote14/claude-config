---
name: feedback-no-masks-tracking-seedance
description: "No more AE masks or OpenCV-tracked paste-ins (\"розмітка в сорсі\") for Seedance shelf/product changes — Artem 2026-12-09: «з цими масками і трекінгами більше не граємося. воно не працює»"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-09T18:16:16.061Z
---

Artem, 2026-12-09 evening, after GROCERIES 14 (A006C010, oil/flour shelves). The route he rejected:
- tracking the shelf planes with OpenCV;
- pinning real shelf photos into the source (`pin14_bays.py`, `pin14_left_wide.py`);
- generating drafts v5–v8 on that source;
- AE masks keyed from the tracked quads.

His words: «так, з цими масками і трекінгами більше не граємося. воно не працює».

**Why:** the results were not good enough and too slow to iterate. The AE masks looked wrong, and Seedance did not integrate the pasted shelf photos well.

**How to apply:**
- Don't propose or build tracked paste-ins, marked sources or mask-from-tracking setups for Seedance edits.
- Change content through prompt + real reference photos on the source video. Plain chained passes on a take are fine ([[feedback-chain-whole-take]]).
- If a prompt-only pass changes too much, say so and ask Artem. Don't fall back to tracking/masks.
- Simple manual AE masks are Artem's own call when he asks for one.

Related: [[ai-video-edit-pipeline]], [[feedback-video-draft-480]].
