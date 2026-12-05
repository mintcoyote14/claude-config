---
name: feedback-keep-render-queue
description: Never clear the AE render queue after rendering; finished items stay in the queue
metadata:
  node_type: memory
  type: feedback
  originSessionId: cc65da71-9aa1-4806-a72c-144c2f3fa098
  modified: 2026-12-04T17:07:55.212Z
---

After queueing and rendering in AE, do NOT call `render.clear_queue`; leave the finished item in the Render Queue. Also no backup copy of the old MP4 when the user says "перепиши" (overwrite) a render.

**Why:** Artem said "не видаляй черги рендеру" (04.12.2026) right after I cleared my own finished item, and "не треба резерву старої копії" about the backup I made.
**How to apply:** use `render.add_to_queue` + `render.set_output` + `render.start` and stop there; if a queue already holds items, leave them alone. Overwrite the existing render directly when asked. Related: [[feedback-vypusty-render]], [[feedback-one-version-per-spot]].
