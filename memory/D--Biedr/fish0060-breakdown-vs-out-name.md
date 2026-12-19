---
name: fish0060-breakdown-vs-out-name
description: WIECEJ FISH krewetki shot A009C007 is fish0060 in the breakdown but fish0070 in files/_out; render _out as fish0070.mov
metadata:
  node_type: memory
  type: project
  originSessionId: 637d1ea3-9818-4e94-a875-026fef4e0370
  modified: 2026-12-18T16:52:34.134Z
---

WIECEJ FISH krewetki shot (clip A009C007_261129FZ, plate TC 20:02:01:23): since the 12-18 breakdown it is **fish0060**, but all files keep the old name **fish0070**: plate `PRODUCTION\WIECEJ_FISH\fish0070\source\fish0070.mov`, AE `fish0070\compo\fish0060_AP_v002.aep`, and the `_out` file `vfx\_out\SHOT_SPOT\WIECEJ_FISH\fish0070.mov` (TC 20:02:01:23, 152 fr).

**Why:** Artem 12-18: «запиши в аут як 70, але тримай в памяті що в брейкдауні це 60, а в ауті 70». `_out\...\fish0060.mov` is a different, old plate (woman's hands at the freezer, TC 19:45:33:05) and stays untouched.

**How to apply:** talk and write the board record as fish0060 (`WIECEJ_FISH_fish0060`), but render `_out` as `fish0070.mov` (overwrite). The preview mp4 is named fish0060.mp4 (output\_WIECEJ\FISH\<date>). Never overwrite `_out\fish0060.mov`. See [[feedback-vypusty-render]].
