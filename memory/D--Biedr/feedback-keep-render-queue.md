---
name: feedback-keep-render-queue
description: Never clear the AE render queue after rendering; exception: broken items (output folder gone) may be removed
metadata:
  node_type: memory
  type: feedback
  originSessionId: cc65da71-9aa1-4806-a72c-144c2f3fa098
  modified: 2026-12-04T17:07:55.212Z
---

After queueing and rendering in AE, do NOT call `render.clear_queue`; leave the finished item in the Render Queue. Also no backup copy of the old MP4 when the user says "перепиши" (overwrite) a render.

**Why:** Artem said "не видаляй черги рендеру" (04.12.2026) right after I cleared my own finished item, and "не треба резерву старої копії" about the backup I made.
**How to apply:** use `render.add_to_queue` + `render.set_output` + `render.start` and stop there; if a queue already holds items, leave them alone. Overwrite the existing render directly when asked. Related: [[feedback-vypusty-render]], [[feedback-offer-ae-project-names]].

**Exception (Artem 2026-12-20: «якщо черги поламані, то можна чистити»):** a queue item whose output folder no longer exists (e.g. old `output\_WIECEJ|_MOJA_MA\...` after Artur moved it to `output\2026\`) may be removed before a render; AE re-creates the output folders of all items, DONE ones too. Every working item stays. Card: `D:\Biedr\_tools\cards\shot_tech.md` (Renders).
