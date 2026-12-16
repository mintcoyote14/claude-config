---
name: feedback-no-extra-folders-on-x
description: "On X: create only shot folders (with the shot code); inside a shot folder anything for that shot is fine (backups, temp, tests); everything not tied to a shot goes to D:"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-15T18:51:40.873Z
---

Artem 2026-12-15: «на Х не створювати лишні папки, якщо це не папки шотів зі _shotcode». Same day, refined: «якщо в шоткоді створена папка, там вже можна робити бекапи і всі інші речі, які відносяться до цього шоту». Written into the global rules (D:\Claude\CLAUDE.md, Безпека).

Artem's core point: «щоб не створювати лишніх папок в укоренях проектів, бо там має бути порядок» — project roots (`X:\<Project>_<id>\`) must stay tidy. First-level folders there inherit Deny Delete for ORKA PROJECTS READ-WRITE: once created, only ORKA STORAGE ADMINS (IT) can remove them (the empty `_backup_onedrive` stayed for that reason, 2026-12-15).

**Why:** X: is the company server; stray folders at campaign/spot level (e.g. `X:\BiedronkaMojaMaWiecej2027_233050\_backup_onedrive`, `vfx\_out\SHOT_SPOT\WIECEJ_FISH\_backup`) clutter the tree.

**How to apply:**
- On X: create new folders only as shot folders named with the shot code (e.g. `dair0080`).
- Inside a shot folder: backups, temp, tests, versions, subfolders for that shot are OK.
- Not tied to one shot (pipeline backups, shared tools, spot/campaign-level backup or test folders) → D: (`D:\Biedr\...`). odp.ps1 pull backups → `D:\Biedr\_backup_onedrive`; FISH `_out` backups → `D:\Biedr\_backup\WIECEJ_FISH`.

Related: [[feedback-temp-files-on-d]], [[feedback-x-policy-fallback-d]], [[onedrive-mirror-pipeline]].

Exception (Artem 2026-12-16): folders inside `output\` (date/spot folders for previews and renders, existing scheme) are allowed.
