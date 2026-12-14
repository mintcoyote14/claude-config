---
name: flow-tools-on-d
description: Flow board tools, snippets and production_shots.json live in D:\Biedr\_tools since 2026-12-14 (org policy forbids Claude edits on X:)
metadata:
  type: project
---

2026-12-14 Artem: «скинь тулси на диск Д щоб ти міг редагувати». The organization's managed settings (`~/.claude/remote-settings.json`, `allowManagedPermissionRulesOnly`) deny Claude `Edit(//x/**)` and nautilus, and auto mode hard-denies any overwrite / delete / rename on X: (Artem's own allow rules are ignored). So `_tools` was copied (MD5, 301 files, without `_backup` / `__pycache__`) to **`D:\Biedr\_tools`**:
- the board runs from there: `uv run --quiet --script D:\Biedr\_tools\flow_board.py` (background shell), `%LOCALAPPDATA%\orkan-flow-board\settings.json` has `snippets_dir` = `D:\Biedr\_tools\snippets`, `shots_file` = `D:\Biedr\_tools\production_shots.json`;
- my snippet scripts must import `flow_clip` and write snippets from/to `D:\Biedr\_tools` (older make_*.py in `D:\Biedr\_tmp\fullai_trout` still point at X:);
- picks, `_flow_board.json`, genai copies, refs and sources stay on X: (new files there are fine);
- the X: `_tools` is the shared original (colleagues like Pavel run their boards from it) — untouched; D: fixes don't reach it unless Artem copies them.

**Why:** Artem had to run every board/status change by hand («дуже нелогічна політика»); I first wrongly told him it was not the admin.
**How to apply:** edit D:\Biedr\_tools directly; anything that changes or deletes existing files on X: still goes as a ready command for his terminal ([[feedback-deletes-via-terminal]]). Related: [[feedback-push-log-and-board-status]].
