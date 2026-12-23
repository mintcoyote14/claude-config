---
name: onedrive-mirror-pipeline
description: "X: is master, OneDrive a 1:1 mirror for Artem's home AE; push/pull only on his words; since 2026-12-19 each shot session syncs itself per sync_protocol.md"
metadata:
  type: project
---

Since 2026-12-07 Artem reviews and edits at home (PC "CM", own Claude Code with AE MCP) through a OneDrive mirror of X:. Work PC = D326. Mirror: `D:\OneDrive\OneDrive - OTO FAMILY\BiedronkaMojaMaWiecej2027_233050\`, same relative paths as `X:\BiedronkaMojaMaWiecej2027_233050\`. Scripts: `D:\Biedr\_tmp\onedrive_pipeline\odp.ps1` (push / pull / status / promote / cleanup).

**Procedure:** `D:\Biedr\_tools\sync_protocol.md` (written 12-19 when the Synchro session was archived). Since 12-19 each shot session syncs its own project; nobody syncs for others. Locks: sync_slot → ae_sync_lock → ae_slot.

Artem's decisions that stay:
- Push and pull only when he asks (12-08 «туди кидаємо тільки за командою»). Words in the shot window: «в дом» = push, «з дому» / «синхронізуй на Х» = pull. «роб» = work PC, «дом» = home PC.
- The pipeline (12-08): assemble everything at work on X: → push → he checks at home → if he fixed something, pull back to X:.
- Home edits overwrite X: on pull with no extra approval; the X: version is backed up first to `D:\Biedr\_backup_onedrive\<timestamp>\` with MD5 on both copies. If X: also changed, it is a conflict and he decides per file.
- Open/close (12-08): before a push, save and close the .aep at work; after a pull, leave it open in AE at work. Only the project being pushed must be closed and is blocked (its ae_sync_lock line); other projects stay free and other agents keep working in AE in them (Artem 12-20). Check by the AE window title.
- Push only what is current in the shot's master: the current .aep and the footage it really uses (12-18).
- After a pull, home-made files the .aep uses go into the shot's own `source\` on X:, then relink and save (12-19).
- On X: the .aep always links to X: files (`aep_relink.py` on pull).
- After every push or pull: a W-NNN entry in `<mirror>\_pipeline\agents\WORK.md` (`sync_log.ps1`); read `HOME.md` first and answer open requests ([[feedback-push-log-and-board-status]]). No sync messages to 2027 except conflicts or stuck locks (12-19).
- AE Team Projects rejected (12-08); don't propose it again.
- Home link (12-22, Artem: «щоб я клікнув лінк і афтер відкрив необхідний проект», «щоб можна було без агента відкривати, самому», then «там має бути один актуальний скрипт, сесія яка пушить проект перезаписує шлях до проекту» and «файл кинь в корінь папки на дзеркалі»): ONE link, `OPEN_LAST.cmd` in the mirror root. Each `push -Path` with an `.aep` overwrites `<mirror>\_pipeline\open_last.json` by itself (`home_link.ps1`, called from `odp.ps1`); `_pipeline\open_pushed.ps1` waits for OneDrive and opens that project in AE 2027. No per-shot links, no menu, no Claude session, no watcher. When several projects are pushed, the one wanted at home goes last; say in the push report which project the link opens.

**Trap:** AE rewrites the .aep on close even without edits, so a home edit can show as a conflict. When Artem asks to bring the drive version over, pull with `-Prefer OneDrive`.

**Why:** Artem must always know where the current version of each file is.

**How to apply:** follow sync_protocol.md; the home Claude's instructions come from `D:\Biedr\_tmp\onedrive_pipeline\HOME_CLAUDE.md` (diff against the mirror copy before editing, the home Claude edits it too). Related: [[feedback-drives-x-d]].
