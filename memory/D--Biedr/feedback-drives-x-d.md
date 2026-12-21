---
name: feedback-drives-x-d
description: "D: everything allowed; X: blocked by org policy → editable work on D:, new files to X:, deletes/overwrites via his terminal; new X: folders only shot/output-date folders"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 40b6b5d4-31db-4663-99f1-adb64b6a7a39
  modified: 2026-12-20T16:14:02.897Z
---

- **D: is free** (Artem 2026-12-17: «на диску Д все можна робити»): create, overwrite, move, delete, bulk cleanup without asking. Only in `D:\_SCRIPTS_` re-read a file before changing it and keep others' changes.
- **Temp on D: per project** (12-04): Biedronka → `D:\Biedr\_tmp\<topic>\`, Orly → `D:\Orly\_tmp\<topic>\`; never the C: scratchpad except tiny throwaway scripts. If the project is unclear, ask.
- **X: is limited by the org policy** (managed, not a classifier whim; [[claude-org-policy]]): no overwrite, delete, rename or move on X:. Artem 12-14: «якщо на Х впираємося в корпо етику, робимо це на Д. файли пробуємо зберігати на Х, якщо треба видалити, робимо це через термінал».
  - **New files on X:** (Artem 2026-12-20: «чому ми не працюємо одразу на Х?»): AE saves/renders straight to X: (works). A plain `cp -n` of a new file to X: worked once (12-20) and was denied 3 times after that (stills, takes): for files outside AE/renders give Artem the PowerShell copy block straight away (no `}` at the end — test the bracing). Overwrite / delete / rename of existing files always via his terminal (except my own, `mv -n`).
  - Files I keep editing (tools, configs, status json) live on D: ([[flow-tools-on-d]]).
  - Deliverables and new files (takes, refs, sources, renders) go to X: first.
  - **AE projects: work straight on X:** (Artem 2026-12-20, Cafe d'Or price card: «працюємо одразу на Х, не на Д»): AE saves the .aep directly into its X: `compo\` folder and footage is imported from X: from the start; no D: copy + relink detour. Takes are copied to X: `source\` before import (his block if Claude can't write the file there).
  - Deleting or overwriting an existing X: file: one ready `powershell` block per action with literal full paths for his terminal, then verify read-only. He stays in Auto mode (12-14: «як треба щось вручну, то зроблю через термінал»). Never work around a block.
  - Exception (autoMode rule, 12-16): files I created myself in the Biedronka projects on X: and on D: I delete or rename myself via Bash `rm` / `mv -n`, one file per full path. He is annoyed by doing my steps by hand.
- **No extra folders on X:** (12-15: «на Х не створювати лишні папки, якщо це не папки шотів зі _shotcode»): new folders only as shot folders named with the shot code; inside a shot folder anything for that shot (backups, temp, tests). Date/spot folders in `output\` are allowed (12-16). Everything else goes to D: (`D:\Biedr\_backup_onedrive`, `D:\Biedr\_backup\...`). First-level folders in a project root can only be removed by IT.

**Why:** X: is the company server and project roots must stay tidy; D: is his local working drive, and asking about it only slows him down.

**How to apply:** pick the drive by the rules above before every write; changes to settings go via [[automode-rules-clipboard-method]].

**2026-12-21, Artem again** («знову ж - не тримати файли на Д - працювати на Х»; «не робити лінки на рефи з Д у флоу»): branches still staged sources and refs in `D:\Biedr\_tmp\<shot>\` and pointed Flow snippets at them, about 1 GB. Rule now:
- Every snippet path (ref, source video, guide frame) must be on X:, in the shot's `source\` or `source\ref\`.
- D: only for scratch (contact sheets, checks, scripts), deleted at DONE.
- If X: is blocked: one x_block for all files, verify, delete the D: copies, then write the snippet with X: paths.
- Card: `cards\shot_tech.md`, X: section.
- One-off move of the old D: refs: `x_blocks\refs_to_x_20261221.ps1`, plan in `D:\Biedr\_tmp\refs_to_x\`.
- Clarified the same day:
  - «можна працювати з Д і вкидати туди файли тимчасові, але потім скидувати на Х і перелінковувати»: temp work on D: is OK, then copy to X: and relink snippets, Flow doc nodes and .aep.
  - «на Д зберігається наші файли і те, що не треба буде, якщо колеги захочуть підняти проект чи офл»: the test is whether a colleague opening our .aep / .ofl would need the file. If yes, it goes on X:.
