---
name: feedback-katalog-task-folder-links
description: "Katalog tasks: always write the folder links; for Gotowe they go into `wynik`, because `sciezki` is hidden there"
metadata:
  type: feedback
---

Artem 2026-12-23: «ти забуваєш вписувати лінки до папок у виконані завдання».

**Why:** in ORKA Katalog a task set to Gotowe shows only «opis wykonania» (`wynik`); the `sciezki` field is hidden, so a folder written only there is not seen by the producers.

**How to apply:** done task = `wynik` with one line on what was done + one path per line (output folder, Approved STILL, Approved VIDEO). In progress = `sciezki`. Existing tasks on X: are not overwritten by us: give the text to paste. See [[feedback-kropka-write-on-command]].

**Updating existing tasks (12-23, worked):** script on Artur's `tasks.TaskStore.save` (changes only listed fields), model `D:\Biedr\_tools\offers\katalog_tasks\update_tasks_20261223.py`: preview read-only, Artem runs `--yes`, I verify. No pasting by hand.
