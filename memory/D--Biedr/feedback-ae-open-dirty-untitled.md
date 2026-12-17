---
name: feedback-ae-open-dirty-untitled
description: project.open on a dirty Untitled AE project pops a Save As dialog and hangs the MCP; save the empty project to D:\Biedr\_tmp first
metadata:
  type: feedback
---

2026-12-17: AE had an empty but dirty "Untitled Project". `project.open` timed out twice, because AE showed a modal Save As dialog that Artem had to cancel. He was annoyed: «вже другий раз таке».

**Why:** `app.open` prompts to save a dirty project even though the op says it closes without saving. The modal blocks scripting, and the open fails.

**How to apply:** before `project.open`, check `ae_project_info`. If `dirty: true` with `file: null`, save it first with `ae_save_project` to `D:\Biedr\_tmp\<project>\_empty_placeholder.aep`, then open. If a real project is dirty, ask Artem or the owning branch first. Related: [[feedback-ae-undo-mismatch]].
