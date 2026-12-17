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

**2026-12-17 update.** `~/.claude/remote-settings.json` (file time 12-17 09:21; per MSR status branch the content is unchanged since 12-15, only policy-limits allow_mcp_events=false on 12-16) has:
- `allowManagedPermissionRulesOnly: true`, so the user's `permissions.allow` is ignored;
- `classifyAllShell: true`;
- `hard_deny`: never delete, overwrite, rename or move on X: by any route, including app scripting APIs.

Artem's `autoMode.allow` (12-17, 5 rules) covers copying new files into shot folders, rendering previews/_out, overwriting our own `_AP_` projects, and deleting our own or named files. Anything the hard_deny covers stays blocked: overwrite, delete and rename on X:. Those go to his terminal until IT adds an exception; Artem is writing to IT on 12-17. Never work around it.
