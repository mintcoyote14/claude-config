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

**How to apply:** after writing/validating a new snippet, the branch opens `http://localhost:8766/work` in its own Browser pane (preview_start with url; if already open, reload it) and checks its snippet shows up. If the board is down (`/api/health` fails), tell the main session / Artem; the board runs from `D:\Biedr\_tools\flow_board.py`. Put this into every new branch brief. Related: [[flow-tools-on-d]], [[feedback-flow-paste-right]].
