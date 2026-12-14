---
name: feedback-ae-undo-mismatch
description: "AE \"undo mismatch\" after my MCP work - never save/open/render inside eval.run; use ae_save_project / project.open / render ops alone"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-10T08:26:17.904Z
---

On 2026-12-09 Artem got "undo group mismatch" errors in AE after my work: «чому в мене після твоєї роботи в ае вилітає undo mismatch? я пробую щось зробити, а воно ламається». The MCP wraps every ae_do call in one undo group. That day I called `app.project.save()` inside eval.run, ran `render.start`, and one eval threw half-way (`app.open` guard). All of these leave AE's undo stack confused.

**Why:** a broken undo group makes AE fail on Artem's own next actions in the project he is working in.

**How to apply:**
- In eval.run: no `app.project.save()`, `app.open()`, `app.newProject()` or render calls. No `throw` after changing anything.
- Save with the ae_save_project tool, open with `project.open`, and run `render.start` as a separate call.
- **By default**, at the end of every AE session of mine (after the last change, save, render): run `project.purge {target:'undo'}` without asking (Artem 2026-12-09: «ундо історію чисть за замовчуванням»), and don't mention it in the report.

- Purge ONLY with the `project.purge` operation, never `app.purge(...)` inside eval.run (that purges the undo stack while the wrapper's undo group is open). 2026-12-10 the mismatch popup came back after exactly that, plus an eval that threw on its report line after moving a layer.
- Keep report/readback code in a separate read-only eval.run, after the call that changes things; read values with `valueAtTime(t,true).toString()` (plain `.value` concatenation threw "divide by zero").
- 2026-12-11 it came back again («в мене знов проблема з ундо»): I used `app.purge(PurgeTarget.UNDO_CACHES)` inside eval.run three times and one read-only eval threw. Fixed with the `project.purge {target:'undo'}` op. Never again: purge only through that op.

Related: [[feedback-vypusty-render]].
- 2026-12-14: «поправ ін і аут в 80, бо ундо мені збив» — my purge wiped Artem's own undo history while he was working in the same comp (he lost a work-area change and had to set it again himself). When he is actively editing the same project in parallel, skip the purge or do it only at the very end of a longer session; never right after a tiny change he may want to undo past.
