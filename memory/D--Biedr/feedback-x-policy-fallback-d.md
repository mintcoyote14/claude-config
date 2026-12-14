---
name: feedback-x-policy-fallback-d
description: X: blocked by the org policy -> do the editable work on D:; outputs still saved to X: first; deletions on X: via a command for Artem's terminal
metadata:
  type: feedback
---

Artem 2026-12-14: «якщо на Х впираємося в корпо етику, робимо це на Д. файли пробуємо зберігати на Х, якщо треба видалити, робимо це через термінал».

**Why:** the organization's managed policy denies me any edit / overwrite / delete / rename on X: (and nautilus); his own allow rules don't count. He doesn't want to do every change by hand.
**How to apply:**
- Files I keep editing (tools, configs, scripts, status json) — when X: blocks the edit, move the working copy to D: (as with [[flow-tools-on-d]]) and work there; tell him in one line.
- Deliverables and new files (genai takes, refs, sources, renders, snippets' media) — save to X: first as before; new files there are allowed.
- Deleting or overwriting something existing on X: — give a ready PowerShell command with literal paths for his terminal ([[feedback-deletes-via-terminal]]); never try to work around the block.
