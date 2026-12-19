---
name: feedback-ae-slot-lock
description: One AE 2027 for all sessions; since 2026-12-19 the slot is a self-service lock file D:\Biedr\_tools\ae_slot.txt (ae_slot_protocol.md); leave the project open after work
metadata:
  node_type: memory
  type: feedback
  originSessionId: a6695d38-256b-4440-8f80-a3755bf9150c
  modified: 2026-12-19T14:21:43.793Z
---

There is one After Effects 2027 with the MCP, and every session uses it in turn (Artem 2026-12-16: «всі по черзі мають робити в ае»). Since 2026-12-19 (Artem «переводь») nobody grants the slot: each session takes it itself.

- Protocol: `D:\Biedr\_tools\ae_slot_protocol.md`. Read it before the first AE call.
- Take: atomically create `D:\Biedr\_tools\ae_slot.txt` (PowerShell `[IO.File]::Open(f,'CreateNew')` / bash `set -o noclobber`), one line `name | session id | time | project`. If it exists, wait on the file with one until-loop.
- Give back: save, purge undo, **leave the project OPEN** (Artem 2026-12-18: «не закривай проект, якщо нема на нього черги»), delete only your own lock. No "AE free" messages.
- `D:\Biedr\_tools\ae_sync_lock.txt` still applies: never open or save a project listed there.
- Never close another session's dirty project. Saving other people's open projects in place is allowed (12-18).
- Only 2027 (or Artem) removes someone else's stale lock (older than 20 min, owner idle).
- The hook `D:\_SCRIPTS_\_system\mcp_status_hook.js` («AE QUEUE» deny) stays as a safety net; don't retry in loops when it denies.

**Why:** parallel AE calls from several sessions collide and lose work (12-16), and grants through 2027 left sessions waiting behind its own turns (12-19 «чому ти не даш слот гілкам?»).

**How to apply:** take the lock before any AE MCP call and return it as soon as the AE part is done (not while waiting for Artem or a generation). The queue is silent toward Artem; tell him only if a wait passes ~15 min. Related: [[feedback-ae-undo-mismatch]], [[feedback-per-shot-ae-projects]], [[feedback-branch-hierarchy]].

**12-19 (Artem's card decisions):** if AE has another session's unsaved project and the lock is free, the session waits and asks Artem. It never saves or closes that project itself. This replaces the 12-18 «save in place and close».
