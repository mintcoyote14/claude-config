---
name: feedback-one-version-per-spot
description: "Biedronka spots — fixes go into the same version; a new .aep/render version only on Artem's command"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 60d146f3-fb85-4c15-9053-7527e2380dde
  modified: 2026-11-30T13:40:47.981Z
---

When fixing a spot I already versioned today, overwrite that same .aep and that same render; never bump to the next version (v015 -> v016) unless Artem says so. Each spot should have one version per round.

**Why:** 2026-11-30 I created v015/v016/v017 of CHARCUTERIE and v004/v005 of FROZEN while fixing my own mistakes; Artem: «не роби наступні версії, всіх спотів має бути по 1 версії, виправляй просто поправки», «нову версію робиш за моєю командою».

**How to apply:** the first save of a round = new version (with his OK / per task); every later fix = ae_save_project to the same path + re-render to the same mp4 path (my own fresh file, so overwrite is allowed). Related: [[biedronka-lab-stillomatic]], [[feedback-vypusty-render]].
