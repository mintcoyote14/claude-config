---
name: feedback-push-log-and-board-status
description: "After every OneDrive push/pull a W-NNN entry in _pipeline\\agents\\WORK.md (read HOME.md first); keep the shot's board record and snippet steps current in the same turn"
metadata:
  type: feedback
---

Artem 2026-12-08: «ти пишеш інфо про пуш в якомусь логу для домашнього клода?» and «і оновлюй статуси на борді»; reminded again 12-09 and 12-14 («на борді прибирай неактуальні сніпети»).

**Why:** the home Claude and Artem at home must know what came over and which version is current. The board is where Artem follows the shots, and it folds snippets by their step states.

**How to apply:**
- After every push or pull: a `### W-NNN · YYYY-MM-DD HH:MM · OPEN|DONE · тема` entry at the top of «Записи» in `<mirror>\_pipeline\agents\WORK.md` (Ukrainian, relative paths: what went over, current version, what was removed, what is expected from home); `sync_log.ps1` writes it. Read `HOME.md` first and answer with «Re: H-NNN».
- Board, in the same turn as the change, without being asked: every new snippet gets a step (gen = newest gen node, state `todo`); superseded or failed ones get `done`; a take in AE gets `ae`; shot `status` says what is wrong with the previous version.
- Shot records are `D:\Biedr\_tools\shots\<id>.json`, written only via `board_lock.update_shot(id)` ([[feedback-flow-board]]). The shot-level `ae` field is always the path string `"<aep> · _MASTER\<comp>"` (12-09: `ae: true` broke the board); write Windows paths as raw strings.
Related: [[onedrive-mirror-pipeline]], [[feedback-flow-board]].
