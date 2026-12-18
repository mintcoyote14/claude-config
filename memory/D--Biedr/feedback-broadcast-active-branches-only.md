---
name: feedback-broadcast-active-branches-only
description: Send news and rule updates only to the branches Artem is actively working in; idle branches sleep to save limits
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-17T10:27:42.650Z
---

Artem 2026-12-17: «передавай інфу лише на актуальні гілки, в яких працюємо - це MOJA MA GROC A016C019 і харкутеріє. інші нехай сплять і читають інформацію лише тоді, як я до них звернуся, щоб не тратити ліміти».

**Why:** every message wakes a session and spends a turn of usage. Broadcasting each rule change to 8+ branches burns limits for nothing.

**How to apply:**
- New rules, path changes and news go only to the branches currently in work. As of 12-17 these are 3_A016C019 (`local_991c2d97…`) and WIECEJ CHARCUTERIE · spot (`local_bf627036…`) with its shot branches.
- Don't message DAIRY, FISH, GROCERIES, HOME CARE (+ home02x0) or Synchro unless Artem turns to them or they ask me something, such as an AE slot. Reply to their requests as usual.
- Shared rules still go into memory and skills, so a sleeping branch picks them up when he wakes it.
- When Artem names other active branches, update this list.
- 2026-12-17 13:0x: GROCERIES (`local_1ed1ca94…`) woken again for groc0090 price tags (Artur), so it is active too.
- 2026-12-17 13:4x: GROCERIES split into shot branches groc0090 (`local_b03f171d…`, active: SUPER CENA), groc0110 (`local_bec8eee7…`), groc0150 (`local_0ce57c9b…`), groc0160 (`local_fbfa64fb…`). The last three are paused; message them only when Artem works on them.

12-18 Artem asked «а дейрі і фіш ти не передаєш?». Production rules (AE structure, AE queue, generation rules, new edits) always go to DAIRY and FISH too, even when they are idle. Only small, one-off news stays with the active branches.
