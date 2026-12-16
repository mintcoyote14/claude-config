---
name: feedback-board-write-queue
description: All writes to Flow board files go through D:\Biedr\_tools\board_lock.py (queue); only one flow_board.py may run
metadata:
  type: feedback
---

Artem 2026-12-16: «зроби чергу, щоб не було конфліктів» (after two flow_board.py instances, 8766 + 8767, were found running on the same files while 7 branches edit production_shots.json).

**Why:** concurrent read-modify-write from several sessions/boards loses changes (notes, picks, shot steps).

**How to apply:** change `production_shots.json` / snippets / `_flow_board.json` / `_claude_request.json` only via `board_lock.update_json(path)` or `board_lock.locked()` (CLI `py -I D:\Biedr\_tools\board_lock.py run -- <cmd>`, `status`). flow_board.py takes a single-instance lock at start and uses the queue in save_state / write_request; open the board by URL (`http://localhost:8766/work`), never start a second one. Put this in every branch brief. Related: [[feedback-branch-opens-board]], [[flow-tools-on-d]], [[feedback-ae-one-at-a-time]].

**One file per shot (Artem 2026-12-16: «борд якось онлайн записувався - кожен собі працює в своїй частині»):** shot records live in `D:\Biedr\_tools\shots\<shot id>.json` (migrated 16:01, backup `_backup\production_shots_20261216_160119_pre_split.json`). A branch writes only its own shots via `board_lock.update_shot(id)` (per-shot lock, no waiting on other shots). `/api/shots` = `board_lock.merged_shots()` (main json keeps about/current; per-shot files override by id; pages poll every 30 s). Needs a board restart to take effect (old process reads only the main json).
