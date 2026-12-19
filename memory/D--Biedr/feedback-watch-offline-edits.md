---
name: feedback-watch-offline-edits
description: "2027 checks the newest client edits in X:\\...\\offline every morning (edit_watch.py) and tells the affected shot / Artem; a shot runs it before every _out"
metadata:
  type: feedback
---

Artem 2026-12-16: «маєш перевіряти актуальні монтажі в оффлайн і якщо щось змінилося, то надсилати у відповідну гілку».

**Why:** 12-16 GROCERIES found by itself that groc0110 had left the edit after the client OK, after it had been briefed to redo the shot in 4K from old info. On 12-19 three of our records were stale against the 12-18 edit.

**How to apply:**
- 2027: every morning and before briefing a shot, run `py -I D:\Biedr\_tools\edit_watch.py` ([[pipeline-scripts]]). A change (shot in or out of the edit, range moved, length) → message the running shot session with the file path and old vs new range, one line to Artem. Shots not running get it via the spot file.
- A shot session runs `edit_watch.py --shot <id>` before every `_out` release.
- Edit ranges live in `D:\Biedr\_tools\spots\<SPOT>.state.md` (generated), not in memory.
- Read only; never write into `offline\`. Related: [[feedback-edit-timecodes]].
