---
name: feedback-kropka-write-on-command
description: "KROPKA (Artur's ORKA Katalog): I may write tasks / statuses / paths there, but only on Artem's command — the things he would otherwise click himself"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-20T12:28:45.562Z
---

In KROPKA I may do what Artem would do in the program — create a task, set W trakcie / Gotowe, fill in sciezki / wynik (paths to the result, full X:\ paths), comment, mark Approved — but **only when he tells me to** for that task. Otherwise read only. Never write `_katalog.csv` directly (it has its own lock/merge); tasks are separate JSON files in `PROGRAM\KATALOG\_zadania\` (same fields as `app\tasks_core.py`, user login `a.popyk` in zlecil/zmienil/komentarze), or via the task server if Artur switches v06 to it — check `zadania_serwer` in the active version's config.json first. Back up a task JSON before changing it.

In the breakdowns Artem is listed as **"Artem"** (column OSOBA ODPOWIEDZIALNA).

**Why:** Artem, 2026-12-07: wants me to take over the technical part of his work in the program, on his command.

**How to apply:** after delivering a shot, offer the KROPKA update (status + paths) as the next step and do it on his yes. Related: [[orka-katalog-naming]], [[biedronka-2027-production]].

**12-19 tightened (Artem: «тільки зміни в каталог вписуєш лише коли я підтверджу і ми їх обговоримо»):** every Katalog write goes the same way:
1. Prepare a preview on D: (e.g. `D:\Biedr\_tools\katalog_tasks_preview.json` + a table in chat).
2. Discuss it with Artem.
3. Write only after his explicit confirmation of that exact set.
No standing permission; the same rule applies to shot branches.

**12-20 tags/approved/notatka route (Artur: «можемо керувати каталогом через Claude Code»):** change file in `D:\Biedr\_tools\katalog_changes\*.json` → `py -I D:\Biedr\_tools\katalog_write.py preview <file>` (I run, read-only) → Artem OKs → Artem runs `... apply <file> --yes` in his terminal (uses Artur's `catalog.py`: lock, merge, backup, log with his login) → I re-run preview. I never run apply (X: write blocked by org policy). Details: `D:\Biedr\_tools\offers_2027.md`.

Trial (Artur 12-19): Piotr's corrections as Katalog tasks. The format is in `_zadania\<YYYYMMDD_HHMMSS_xxxxxx>.json`, with `artysta` "Wszyscy" or a login, `zlecil` = login, status Do zrobienia/W trakcie/Gotowe. `PROGRAM\v07\zapis_dozwolony.txt` lists where the program itself may write.
- Field use (Artem 12-19):
  - `sciezki` holds bare full paths only, one per line (double-click opens them; no "_out:" prefixes).
  - `wynik` ("Opis wykonania", shown on Gotowe) holds a short Polish summary of what was done plus notes.
  - Writing to `_zadania` on X: is blocked by auto mode. Prepare the files on D:, Artem copies them with one Copy-Item line, then 2027 checks MD5.
