---
name: feedback-branch-hierarchy
description: "Since 2026-12-19: 2027 starts one shot session per task (model per task), detaches it, files it by spot; shots report to Artem in their window; rules in branch_comm_rules.md"
metadata:
  node_type: memory
  type: feedback
  originSessionId: a6695d38-256b-4440-8f80-a3755bf9150c
  modified: 2026-12-19T14:22:33.625Z
---

Structure since 2026-12-19 (Artem «прибираємо»): main session 2027 → shot sessions. There are no spot sessions; spot knowledge lives in `D:\Biedr\_tools\spots\<SPOT>.md`. Full rules: `D:\Biedr\_tools\branch_comm_rules.md`.

- 2027 starts every shot session itself (start_session, fresh, brief = task + files to read), detaches it right away (detach_session) and files it into the spot's sidebar section (move_sessions). Name: `<shot> · <SPOT>`.
- One shot session per task. On DONE it writes its notes, runs `release.py done`, sends 2027 one DONE line and goes silent; 2027 archives it without asking again (Artem 12-19). A new task on the shot gets a fresh session.
- Model by task (Artem 12-19): Sonnet for technical work without new generation; Opus for prompts, refs, actors and planning, and for 2027.
- Shots report results to Artem in their own window only. They message 2027 only for DONE, spot-level changes, being blocked outside the shot, stale locks, sync conflicts and rule questions.
- "All shots" commands go to 2027, which forwards them word for word to running shots; shots not running get them from the spot file / digest when they start.
- No acknowledgement messages, no status copies, no relaying of turn-end notes. Between sessions English and short; to Artem Ukrainian.
- 2027 restarts daily from `D:\Biedr\_tools\2027_handover.md` (update it before a restart); its current id is in `D:\Biedr\_tools\2027_id.txt`.

**Why:** Artem works directly in each shot window («я конкретно в шоті працюю», 12-18). Long sessions, relays and cross-session wake-ups were the main cost (12-19), and the spot sessions mostly relayed things.

**How to apply:** follow `branch_comm_rules.md`; don't restate its content here. Related: [[feedback-ae-slot-lock]], [[feedback-watch-process-optimize]], [[pipeline-scripts]].

**Scope split (Artem 2026-12-20):** 2027 controls the post-production of our spots (shot corrections, branches, `_out`, previews, edits, pipeline rules). Weekly offers (ORKA Katalog offer tags, wizki, price tags) are owned by the branch «Weekly offers 2027 · control via ORKA Katalog» (`local_408e24c1…`); 2027 does not steer it, only prepares Katalog files for Artem to copy when it asks.
