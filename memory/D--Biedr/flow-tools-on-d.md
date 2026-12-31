---
name: flow-tools-on-d
description: "Board, tools and shot records live only in D:\\Biedr\\_tools; one board on 8766; every write through board_lock; Artem opens the board himself"
metadata:
  type: project
---

Tools, board, snippets and shot records live **only in `D:\Biedr\_tools`** (Artem 2026-12-14 «скинь тулси на диск Д щоб ти міг редагувати», 12-15 «щоб він залишився лише на Д»). Never start or edit the board from X:.

- **Why D:** the organization's managed settings deny Claude edits on X:, and auto mode blocks overwrite / delete / rename there. Anything that changes existing files on X: goes as an `x_block.py` block for Artem's terminal ([[feedback-drives-x-d]]). Picks, genai copies, refs and sources stay on X: (new files there are fine).
- **One board:** `flow_board.py` on `localhost:8766`, only one process. Artem opens it himself with the desktop shortcut «Flow Board» (12-17: «задовбався шукати його і казати гілкам щоб його відкрили»). To look at it use the preview `flow-board-view` (attach only); never start a second process. Board down → tell the main session or Artem.
- **Write queue (Artem 2026-12-16: «зроби чергу, щоб не було конфліктів»):** `production_shots.json`, snippets, `_flow_board.json`, request files change only through `board_lock.py` (`update_json(path)`, `update_shot(id)`, CLI `py -I D:\Biedr\_tools\board_lock.py run -- <cmd>`). One record per shot: `D:\Biedr\_tools\shots\<id>.json`. Two boards on the same files lost notes and picks on 12-16.
- **Records stay current (12-17: «слідкуй які шоти додаються і оновлюй борд»):** every shot in work has a record, kept by the shot's own session; the main session fills gaps. A record leaves only on his word.

Related: [[orkan-flow-app]], [[feedback-push-log-and-board-status]].
