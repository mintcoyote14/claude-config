---
name: onedrive-mirror-pipeline
description: "Since 2026-12-07 Artem reviews/edits Biedronka 2027 at home in AE via a OneDrive mirror of X:; home edits overwrite X: on sync (with backup); odp.ps1 push/pull/sync/status/promote/cleanup, REPORT.cmd, home CLAUDE.md"
metadata:
  node_type: memory
  type: project
  originSessionId: b224114b-0cbd-4f27-af39-c2cf24cf7759
  modified: 2026-12-07T15:47:21.480Z
---

Since 2026-12-07 Artem works at the office PC over Splashtop (poor quality). He reviews and edits at home in After Effects 2027, using OneDrive on his home PC (business account a.popyk@orkafilm.pl, tenant OTO FAMILY, 1 TB, Files On-Demand on). The home PC has its own Claude Code with the AE MCP.

- **OneDrive is a 1:1 mirror of X:** `D:\OneDrive\OneDrive - OTO FAMILY\BiedronkaMojaMaWiecej2027_233050\`, with the same relative paths as `X:\BiedronkaMojaMaWiecej2027_233050\`.
  - New takes, frames and renders land on X: first.
- **Home edits overwrite X:** (Artem's rule, 2026-12-07): «можна перезаписувати, якщо дома я зроблю зміни, просто синхронізувати пайплайн. створив на роботі - глянув і змінив вдома - перенеси зміни на Х».
  - A file made at work and edited at home goes back to X: on sync, with no extra approval.
  - Safety: the X: version is first backed up to `X:\BiedronkaMojaMaWiecej2027_233050\_backup_onedrive\<yyyyMMdd_HHmmss>\<same rel path>`, with MD5 checks on both copies.
  - If X: also changed since the last push, it is a conflict: it is skipped and Artem decides.
  - New files made at home still need `_pipeline\_approved.txt` + promote, which never overwrites X:.
- **Scripts:** `D:\Biedr\_tmp\onedrive_pipeline\odp.ps1` (pwsh 7). State is in `state\manifest.json` and `log.csv`.
  - `push -Category WIECEJ\DAIRY [-Clip A003C028]`: X: → OneDrive. Copies compo .aep (no Auto-Save), source, genai and `output\<SPOT>\<CAT>`, plus the footage the .aep references (e.g. `offline\ProResLT` plates). A mirror copy is refreshed only if it is untouched on OneDrive.
  - `pull [-Category ..] [-Path ..]`: home edits → X:, backup first.
  - `sync`: pull, then push of every mirrored category (whole categories).
  - Conflicts are resolved per file, on Artem's word: `pull -Path <f> -Prefer OneDrive` or `push -Category .. -Path <f> -Prefer X`.
  - `promote`: new files from `_approved.txt`; never overwrites.
  - `cleanup -Path <rel> -Yes`: deletes from OneDrive only MD5-identical files.
  - `status`: STATUS.txt + state.json + HTML.
- **Visual status:** `_pipeline\REPORT.cmd` builds `STATUS_<PC>.html` (In sync / Newer on X: / Only on X: / Edited at home / New on OneDrive / Approved / Conflict).
  - It also runs at home (PS 5.1); the X: side comes from `state.json`.
- **Sync board** (Artem asked for colours per project + a Sync button): `_pipeline\SYNC_BOARD.cmd` → `sync_board.ps1` (HttpListener, `http://localhost:8767`) + `sync_board.html`; sources in `D:\Biedr\_tmp\onedrive_pipeline`, copied by odp like the other own files.
  - One card per category coloured by the worst state; .aep rows on top; buttons Sync / Sync all / Refresh, Keep home / Keep X: on conflicts. Data from `report.ps1 -Json`.
  - Work PC: buttons run odp.ps1 as a hidden pwsh job (log `state\board_job.log`); a click on the board counts as Artem asking.
  - Home PC: buttons append to `_pipeline\sync_request.json`; the work board polls it every 10 s, runs the requests and writes `_pipeline\sync_result.json`.
  - Tested 2026-12-07 at work with a harmless resolve on a nonexistent path (direct and via request file); PS 5.1 parses it. Not yet tried at home.
- **Home Claude Code:** the mirror root `CLAUDE.md` comes from `D:\Biedr\_tmp\onedrive_pipeline\HOME_CLAUDE.md`.
  - Before editing that source, diff it against the mirror copy: the home Claude edits it too. Odp commands copy the source over when it is newer.
  - Agent messaging: `_pipeline\agents\HOME.md` (home writes) / `WORK.md` (work writes).
- **.aep paths (Artem: on X: the .aep must link to X: files):**
  - The mirror .aep always carries X: paths.
  - At home, AE or `_pipeline\relink_to_root.jsx` relinks them to the home mirror. The home OneDrive is `D:\OneDrive - STUDIO PRODUKCYJNE ORKA Sp. z o.o\...` on PC "CM".
  - `pull` runs `D:\Biedr\_tmp\onedrive_pipeline\aep_relink.py`. It rewrites only the `alas` file-reference chunks (JSON `fullpath`) back to `X:\...` and takes exact entries from the X: version (server `nautilus.orkafilm.pl` / `projects`). All other chunks stay byte-identical, and the script checks this itself.
  - The X:-linked result also replaces the mirror copy.
  - Verified 2026-12-07: aerender of `10_A003C028` frames 24–26 from the relinked home .aep is byte-identical to the X: original.
  - `relink_to_root.jsx` itself is not tested in AE.
- **Tested 2026-12-07:**
  - push/promote/cleanup on DAIRY A003C028;
  - pull + backup, conflict skip, `-Prefer OneDrive` on a temp test file (cleaned up);
  - the home PC opened the DAIRY .aep, and shot 10 works.
  - `push -Prefer X` is untested.
- **2026-12-07 16:35, on Artem's word:** the DAIRY .aep that was saved at home was pulled to X:, relinked to X:.
  - Old X: version (MD5 914B07C7…): `X:\BiedronkaMojaMaWiecej2027_233050\_backup_onedrive\20261207_163519\vfx\shots\2027\WIECEJ\DAIRY\01_STYCZEN\compo\WIECEJ_DAIRY_STYCZEN_AP_v001.aep`.

**Why:** Artem needs full-quality review and edits at home, and must always know where the current version of each file is.

**How to apply:** sync is owned by the "OneDrive sync" session (Artem: «ти будеш відповідати за синхронізацію, якщо буде потрібно»). It runs push / pull / sync / promote / cleanup only when Artem asks. The main Biedronka session does not push or pull: it mentions which category got new files. See [[feedback-full-paths]], [[feedback-one-version-per-spot]], [[ai-video-edit-pipeline]].
