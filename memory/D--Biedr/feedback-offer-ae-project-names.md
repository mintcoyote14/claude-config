---
name: feedback-offer-ae-project-names
description: "AE projects of offers (plansze) and spot edits - no AP in the name; plansza project = new version on every change, spot project = no new version (Artem 12-30)"
metadata:
  type: feedback
---

Artem 2026-12-30: «більше не називайте проекти в монтажу і офертах як АР - щоб не виділялося з інших / в спотах нову версію не робимо / в планшах робимо ноуу версію при змінах».

**Why:** our files must not stand out from the colleagues' ones.

**How to apply:** plansza project = `T1A_<KAMP>_<KAT>_<PRODUKT>_v01.aep` (the colleagues' pattern on X:), each change = the next version, the earlier one stays; check `compo` first so a colleague's number is not taken. Spot project: same file, no new version. Existing files are not renamed. Flow documents keep `AP_`. Related:, [[file-names-t1a-output-per-category]].

**Shots too (Artem 2026-12-30, home0160):** «не додавай АР до назв проектів»; a project on top of a colleague's one = the next free version in the same `compo` (`home0160_v001.aep` Pavel -> `home0160_v002.aep` ours). `new_shot_project.py`, `new_shot.py`, `shot_index.py`, `x_block.py` still expect `_AP_vNNN` (12-30). Existing `_AP_` files are not renamed. Related: [[feedback-per-shot-ae-projects]].

**One version per spot (merged, Artem 2026-11-30):**
When fixing a spot I already versioned today, overwrite that same .aep and that same render; never bump to the next version (v015 -> v016) unless Artem says so. Each spot should have one version per round.

**Why:** 2026-11-30 I created v015/v016/v017 of CHARCUTERIE and v004/v005 of FROZEN while fixing my own mistakes; Artem: «не роби наступні версії, всіх спотів має бути по 1 версії, виправляй просто поправки», «нову версію робиш за моєю командою».

**How to apply:** the first save of a round = new version (with his OK / per task); every later fix = ae_save_project to the same path + re-render to the same mp4 path (my own fresh file, so overwrite is allowed). Related: [[biedronka-lab-stillomatic]], [[feedback-vypusty-render]].
