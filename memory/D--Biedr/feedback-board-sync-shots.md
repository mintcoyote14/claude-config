---
name: feedback-board-sync-shots
description: Main session keeps the Flow board in sync — every shot any branch works on must have a board record (D:\Biedr\_tools\shots\<id>.json)
metadata:
  type: feedback
---

Artem 2026-12-17: «слідкуй які шоти додаються і оновлюй борд». The trigger was the CHARCUTERIE shots, which branches worked on without being on the board.

**Why:** he follows all work on the /work board, and a shot without a record there is invisible to him.

**How to apply:**
- Whenever a new spot or shot branch starts, a branch reports a new shot, or a shot's project/_out/status changes, check that `D:\Biedr\_tools\shots\<SPOT>_<shot>.json` exists and is current. If not, create or update it with `board_lock.update_shot(id)`.
- Fields: spot, row = shot code, clip, client, actors, frame (thumb: `D:\Biedr\_tools\shot_frames\<shot>_*.jpg`, grabbed from the plate or _out), work, ae (`<project> · _MASTER\<shot>`), status, steps, order.
- Prefer letting the shot's branch keep its own record. Fill gaps myself (12-17: CHARCUTERIE char0120/0130/0150 added by me; HOME CARE ae paths moved to the per-shot projects).
- Remove or park records of shots that left us (e.g. groc0160 → Pavel) only when Artem says so.
