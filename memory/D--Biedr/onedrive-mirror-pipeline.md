---
name: onedrive-mirror-pipeline
description: "Since 2026-12-07 Artem reviews/edits Biedronka 2027 at home in AE via a OneDrive mirror of X:; home edits overwrite X: on sync (with backup); odp.ps1 push/pull/sync/status/promote/cleanup, REPORT.cmd, home CLAUDE.md"
metadata:
  node_type: memory
  type: project
  originSessionId: b224114b-0cbd-4f27-af39-c2cf24cf7759
  modified: 2026-12-16T14:57:12.688Z
---

Since 2026-12-07 Artem works at the office PC over Splashtop (poor quality). He reviews and edits at home in After Effects 2027, using OneDrive on his home PC (business account a.popyk@orkafilm.pl, tenant OTO FAMILY, 1 TB, Files On-Demand on). The home PC has its own Claude Code with the AE MCP.

- **Push only on Artem's command (2026-12-08 afternoon, Artem: «на ван драйв поки нічого - туди кидаємо тільки за командою»):** no automatic pushes of new takes, refs, snippets or the .aep. Push (and pull) only when he says so. This replaces the earlier "I push new files myself" rule.
- **OneDrive is a 1:1 mirror of X:** `D:\OneDrive\OneDrive - OTO FAMILY\BiedronkaMojaMaWiecej2027_233050\`, with the same relative paths as `X:\BiedronkaMojaMaWiecej2027_233050\`.
  - New takes, frames and renders land on X: first.
- **Home edits overwrite X:** (Artem's rule, 2026-12-07): «можна перезаписувати, якщо дома я зроблю зміни, просто синхронізувати пайплайн. створив на роботі - глянув і змінив вдома - перенеси зміни на Х».
  - A file made at work and edited at home goes back to X: on sync, with no extra approval.
  - Safety: the X: version is first backed up to `D:\Biedr\_backup_onedrive\<yyyyMMdd_HHmmss>\<same rel path>` (on X: until 2026-12-15, moved: no extra folders on X:), with MD5 checks on both copies.
  - If X: also changed since the last push, it is a conflict: it is skipped and Artem decides.
  - New files made at home still need `_pipeline\_approved.txt` + promote, which never overwrites X:.
- **Scripts:** `D:\Biedr\_tmp\onedrive_pipeline\odp.ps1` (pwsh 7). State is in `state\manifest.json` and `log.csv`.
  - `push -Category WIECEJ\DAIRY [-Clip A003C028]`: X: → OneDrive. Copies compo .aep (no Auto-Save), source, genai and `output\<SPOT>\<CAT>`, plus the footage the .aep references (e.g. `offline\ProResLT` plates). A mirror copy is refreshed only if it is untouched on OneDrive.
  - `pull [-Category ..] [-Path ..]`: home edits → X:, backup first.
  - `push -Path <rel folder or file>` (no -Category, added 2026-12-08): any path under the campaign root, same rules (MD5, no overwrite of home edits).
  - `sync`: pull, then push of every mirrored category (whole categories); without -Category it also re-pushes every mirrored `grading\...` folder (not other -Path folders). Report/board group them as "Plates (graded)".
  - Conflicts are resolved per file, on Artem's word: `pull -Path <f> -Prefer OneDrive` or `push -Category .. -Path <f> -Prefer X`.
  - Since 2026-12-08: changing runs (all but `status` and `-DryRun`) take `state\odp.lock`; a second run waits (prints "Waiting…", gives up after 90 min). It stops parallel runs from overwriting each other's manifest.
  - Since 2026-12-08: push skips files removed by `cleanup` if X: still has the same version ("Kept out: N"). Bring them back with `-Path <folder>` or `-Force`; a new version on X: under the same name goes over again.
  - `promote`: new files from `_approved.txt`; never overwrites.
  - `cleanup -Path <rel> -Yes`: deletes from OneDrive only MD5-identical files.
  - `status`: STATUS.txt + state.json + HTML.
- **Visual status:** `_pipeline\REPORT.cmd` builds `STATUS_<PC>.html` (In sync / Newer on X: / Only on X: / Edited at home / New on OneDrive / Approved / Conflict).
  - It also runs at home (PS 5.1); the X: side comes from `state.json`.
- **Sync board** (Artem asked for colours per project + a Sync button): `_pipeline\SYNC_BOARD.cmd` → `sync_board.ps1` (HttpListener, `http://localhost:8768`) + `sync_board.html`; sources in `D:\Biedr\_tmp\onedrive_pipeline`, copied by odp like the other own files.
  - One card per category coloured by the worst state; .aep rows on top; buttons Sync / Sync all / Refresh, Keep home / Keep X: on conflicts. Data from `report.ps1 -Json`.
  - Work PC: buttons run odp.ps1 as a hidden pwsh job (log `state\board_job.log`); a click on the board counts as Artem asking.
  - Home PC: buttons append to `_pipeline\sync_request.json`; the work board polls it every 10 s, runs the requests and writes `_pipeline\sync_result.json`.
  - Tested 2026-12-07 at work with a harmless resolve on a nonexistent path (direct and via request file); PS 5.1 parses it. Not yet tried at home.
- **Where is it open in AE (2026-12-08, Artem: «індикатор … де є актуальна версія - на роб чи дом»):** `_pipeline\ae_presence.ps1` reads the AE window title (path shortened with " ... ", " *" = unsaved) and writes `_pipeline\presence\<WORK|HOME>_<PC>.json/.txt`. The board runs it every 15 s on both PCs; stale after 3 min. Board top panel "After Effects projects": per .aep latest side (SAME / WORK newer / HOME newer / BOTH) + where open, red warnings.
  - odp guards: pull skips an .aep open in AE on the work PC; push doesn't update a mirror .aep open at HOME (fresh presence).
  - Not solved: telling an AE no-op re-save on close from a real edit (bytes change on every save); prevention is the presence rule.
  - AE Team Projects: rejected by Artem 2026-12-08 («ні, тім відкидаємо»). Don't propose it again; .aep files on X: + OneDrive mirror stay.
  - **My rule (work Claude):** before opening, saving or closing a campaign .aep here, read `<mirror>\_pipeline\presence\HOME_*.txt`. If that .aep is open at HOME (fresh, < 3 min), don't open it at work and don't close it with saving. If the sync board isn't running here, refresh our side after opening/closing: `pwsh -NoProfile -File "<mirror>\_pipeline\ae_presence.ps1"` (0.4 s).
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

**THE PIPELINE (Artem, 2026-12-08, verbatim):** «складаємо все на роб компі, робимо пуш на драйв, я перевіряю на дом компі, якщо є якісь поправки - синхронізуємо Х». So:
1. All assembly (AE comps, sources, snippets, takes) is done on the work PC, on X:.
2. Then push to OneDrive.
3. Artem checks at home.
4. If he made fixes at home, sync them back to X: (pull, with backup).
5. When there are no fixes, nothing goes back.

**Open/close rule (Artem, 2026-12-08, verbatim):** «якщо пускаєш на дом - закрива / якщо синхронізуєш на Х - я закриваю на дом, ти синхронізуєш і відкриваєш на роб». So:
- Push to дом (for his review): save, then CLOSE the .aep in AE here (DO_NOT_SAVE after the save), refresh presence, then push.
- Sync to X: (pull): he has closed it at home; I pull, check footage/changes, and leave it OPEN in AE here (don't close after checking). Refresh presence.

**Words:** «роб» = the work PC (D326, this one), «дом» = the home PC (CM). «актуалізуй проект з драйву на Х і відкрий на роб» = pull the home .aep to X: and open it in AE here.

**Trap (seen 2026-12-07 at home and 2026-12-08 at work):** AE rewrites the .aep when the project is closed, even without real edits.
- So a home edit can show as a CONFLICT, because X: was "changed" on close.
- When Artem asks to bring the drive version over, use `pull -Path <aep> -Prefer OneDrive`. The X: copy goes to `_backup_onedrive` first.
- Then open the file in AE from X: and check the footage and his change.
- Before a pull, make sure the .aep is not open in AE here. Close it without saving.

**Who syncs (Artem, 2026-12-16, overrides the 12-08 paragraph below):** «лише по запитах, все на синхро відправляється тобі в гілку». Every push / pull goes through the "OneDrive sync" session (OneDrive mirror pipeline sync session, local_2ba9962e…): other sessions (main 2027, spot branches) send their sync requests there via SendMessage and don't run odp push/pull themselves. Only on request: no background watching or unasked pushes. The sync board may stay on (presence indicator, Artem's own clicks).

**How to apply (changed 2026-12-08):** Artem to the main Biedronka session: «пушни дейрі до ван драйв далі файли кидай до синхронізації туди, після обробки і перегляду на дом компі, скинемо назад на Х». So **the main session now pushes itself**: after new takes / sources / renders land in a category, run `pwsh -NoProfile -File D:\Biedr\_tmp\onedrive_pipeline\odp.ps1 push -Category WIECEJ\<CAT>` (in the background) and say what went to OneDrive. **Pull back to X:** only when Artem says he finished at home. **Add any other folder/file to the mirror** (since 2026-12-08, Synchro added it): `pwsh -NoProfile -File D:\Biedr\_tmp\onedrive_pipeline\odp.ps1 push -Path <path relative to X:\BiedronkaMojaMaWiecej2027_233050>`, e.g. `-Path grading\20261207_preCC\WIECEJ_DAIRY_vs1` (graded plates DAIRY, ~10.8 GB); tracked in the manifest, MD5-verified, never overwrites a copy edited at home. The "OneDrive sync" session still owns the scripts themselves (fixes, new features). See [[feedback-full-paths]], [[feedback-one-version-per-spot]], [[ai-video-edit-pipeline]].

**Since 2026-12-16 (Artem: «лише по запитах, все на синхро відправляється тобі в гілку»):** every push/pull goes only through the Synchro session (local_2ba9962e…), on request: send it the full X: path, direction, whether the .aep is open in AE; nobody else runs odp.ps1 push/pull. Sync board on http://localhost:8768 (8767 taken by a 2nd Flow board instance).

**Since 2026-12-18 (Artem):** «про всі синхро повідомляй головну гілку» — after every push/pull send the main session 2027 (local_8a8e084c…) a short SendMessage: what, direction, MD5 result, W-NNN. «перед пуш і пулл закривай проект на Х» — before every push/pull the .aep must be closed in AE at work (title shows another project / Untitled); if it is open, ask 2027 for the AE slot and close it (save first only if it is dirty and the X: version is the wanted one), never push/pull an .aep that is open at work. Since 12-18 (11th autoMode rule in settings.json, active after an app restart) I may run odp.ps1 pull myself when Artem asks to bring home edits to X:; if the classifier still blocks, give him the ready command for his terminal.
**12-18 (Artem, via Synchro):**
- After every push or pull, Synchro sends 2027 a short note: what, which direction, MD5, W-NNN.
- An .aep is synced only while it is closed in AE at work. If it is open, Synchro asks 2027 for the AE slot to close it.
- While a pull of a project is pending, 2027 gives no branch AE for that project.
- On 12-18, home0200 was changed at home at 14:59. My test saves at 14:50 caused a conflict; the only change in them was removing an empty Solids folder, so the home version wins.
- Synchro put an 11th autoMode rule (pull via odp.ps1) on the clipboard. Only Artem pastes it.

**Sync lock (Artem via 2027, 12-18): «коли гілка синхро пушить і пулить проект - забороняй його відкривати і змінювати на Х».** Before every push/pull of a project: append a line to D:\Biedr\_tools\ae_sync_lock.txt — `<full X: path of the .aep> | push|pull | <time> | W-NNN` — then SendMessage 2027 "SYNC LOCK <path>"; make sure the .aep is closed in AE (if open, ask 2027 for the AE slot). While the line exists nobody opens/saves/changes that project or its shot-folder footage on X:. After the sync and MD5 check: remove the line (delete the file if empty) and send 2027 "SYNC UNLOCK <path>" with the usual report. Branches check this file before opening any project.- **Sync lock (Artem, 12-18 evening: «коли гілка синхро пушить і пулить проект - забороняй його відкривати і змінювати на Х»).**
  - Before a push or pull, Synchro writes the project's .aep path into `D:\Biedr\_tools\ae_sync_lock.txt` and sends 2027 "SYNC LOCK <path>". After the MD5 check it removes the line and sends "SYNC UNLOCK".
  - Branches check the file before opening or saving any X: project (rules file §0).
  - 2027 gives no AE slot for a locked project.

Push scope (Artem 12-18, fish0060): push only what is current in the shot's master (the current .aep + footage it really uses), not the whole neighbouring shot folder; when unsure, ask that shot's branch first. odp push -Path <folder> copies the whole folder and does NOT follow .aep footage refs, so pick the files (-Path per file) when the project sits in another shot's folder (fish0060 .aep lives in fish0070\compo). The 12-18 fish0070 full push stayed (he said OK).
