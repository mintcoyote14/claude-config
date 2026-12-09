---
name: feedback-ae-undo-mismatch
description: "AE \"undo mismatch\" after my MCP work - never save/open/render inside eval.run; use ae_save_project / project.open / render ops alone"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-09T10:42:33.596Z
---

On 2026-12-09 Artem got "undo group mismatch" errors in AE after my work: «чому в мене після твоєї роботи в ае вилітає undo mismatch? я пробую щось зробити, а воно ламається». The MCP wraps every ae_do call in one undo group. That day I called `app.project.save()` inside eval.run, ran `render.start`, and one eval threw half-way (`app.open` guard). All of these leave AE's undo stack confused.

**Why:** a broken undo group makes AE fail on Artem's own next actions in the project he is working in.

**How to apply:**
- In eval.run: no `app.project.save()`, `app.open()`, `app.newProject()` or render calls. No `throw` after changing anything.
- Save with the ae_save_project tool, open with `project.open`, and run `render.start` as a separate call.
- **By default**, at the end of every AE session of mine (after the last change, save, render): run `project.purge {target:'undo'}` without asking (Artem 2026-12-09: «ундо історію чисть за замовчуванням»), and don't mention it in the report.

Related: [[feedback-vypusty-render]].
