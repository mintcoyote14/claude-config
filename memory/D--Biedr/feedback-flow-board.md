---
name: feedback-flow-board
description: "Flow board: writes only via board_lock.py, one flow_board.py; every shot in work has a current record; Artem opens the board himself (Flow Board window)"
metadata:
  type: feedback
---

- **Write queue** (Artem 2026-12-16: «зроби чергу, щоб не було конфліктів»): change `production_shots.json`, snippets, `_flow_board.json`, `_claude_request.json` only via `board_lock.update_json(path)` / `board_lock.locked()` (CLI `py -I D:\Biedr\_tools\board_lock.py run -- <cmd>`, `status`). Shot records are one file per shot, `D:\Biedr\_tools\shots\<id>.json`, written only via `board_lock.update_shot(id)`; the main json keeps only `about` / `current`. Only one `flow_board.py` may run; open it by URL `http://localhost:8766/work`.
- **Keep records current** (12-17: «слідкуй які шоти додаються і оновлюй борд»): every shot in work has a record (spot, row = shot code, clip, client, actors, frame thumb in `D:\Biedr\_tools\shot_frames\`, work, ae, status, steps, order). The shot's own session keeps it; 2027 fills gaps. Remove or park records of shots that left us only on his word.
- **Artem opens the board himself** (12-17: «задовбався шукати його і казати гілкам щоб його відкрили»): desktop shortcut **Flow Board** (`C:\Users\a.popyk\Desktop\Flow Board.lnk` → `D:\Biedr\_tools\open_board.ps1`) starts it if down and opens `/work` in its own window. Sessions just name the snippet (shot row + name). To check something yourself use preview_start `flow-board-view` (attach-only), never `flow-board` (second process). Board down (`/api/health` fails) → tell 2027 / Artem.

**Why:** concurrent read-modify-write lost notes and picks (two boards ran on the same files on 12-16); a shot without a record is invisible to him.

**How to apply:** step states and the `ae` field: [[feedback-push-log-and-board-status]]. Related: [[flow-tools-on-d]].
