---
name: feedback-branch-opens-board
description: Every branch that writes a new Flow snippet opens the current board (localhost:8766) in its own Browser pane
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-16T13:02:34.119Z
---

Artem 2026-12-16: «всі нові гілки мають відкривати актуальний борд у себе, якщо роблять новий сніпет».

**Why:** Artem follows each branch in its own session and copies snippets from the board; he wants the live board right there instead of hunting for it.

**How to apply:** after writing/validating a new snippet, the branch opens the board in its own session with preview_start `{name: "flow-board-view"}` (attach-only config in D:\Biedr\.claude\launch.json, added 2026-12-17 so the board shows under Servers in every branch; never `flow-board`, that starts a 2nd process) and opens `/work` (if already open, reload it) and checks its snippet shows up. If the board is down (`/api/health` fails), tell the main session / Artem; the board runs from `D:\Biedr\_tools\flow_board.py`. Put this into every new branch brief. Related: [[flow-tools-on-d]], [[feedback-flow-paste-right]].

**2026-12-17 update (Artem: «задовбався шукати його і казати гілкам щоб його відкрили»):** Artem now has a desktop shortcut **Flow Board** (`C:\Users\a.popyk\Desktop\Flow Board.lnk` → `D:\Biedr\_tools\open_board.ps1`). It starts the board if it's down and opens /work in its own Edge app window, which he can pin to the taskbar. Branches no longer need to open the board for him. They just say the snippet is on the board (shot row + snippet name). They open `flow-board-view` only if they need to check something themselves.
