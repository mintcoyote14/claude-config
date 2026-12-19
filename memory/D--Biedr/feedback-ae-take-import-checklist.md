---
name: feedback-ae-take-import-checklist
description: Every time a Seedance take goes into a plate comp in AE - measure/fix X width, copy the masks/matte of the layer it replaces, check a frame
metadata:
  type: feedback
---

Artem 2026-12-14: «ти забуваєш деякі речі, поправити по ширині, допасувати матте» — I imported WF80_pstrag_fill_move_v2_4k into fish0080 with only scale/position copied: no X-squeeze measure, no masks/matte from the layer it replaces.

**Why:** takes come 1-3 % narrower in X ([[feedback-seedance-gen-route]]) and a take without the old masks/matte covers the whole plate ([[feedback-ae-swap-keep-masks]]); he then has to fix both by hand.
Since 2026-12-19 `take_in.py` + `import_take.jsx` do steps 1-2 ([[pipeline-scripts]]); the checks below still apply.

**How to apply:** checklist for every take put into a comp over a plate (not for full-AI shots like fish_piekarnik):
1. measure the X squeeze with take_xscale_fit.py against the plate/source, set X scale (only X) accordingly;
2. copy masks and track matte from the layer it replaces / the previous take of the same zone;
3. render 2-3 frames and compare edges with the plate before reporting.
4. (since 2026-12-17, Artem «локально теж пригодиться») run the local stutter check on the take before reporting it: `uv run --quiet --script D:\Biedr\_tools\take_stutter_check.py <take> --ref <24 fps Seedance source> --out D:\Biedr\_tmp\stutter` (edit passes; `--ref` keeps plate motion from being flagged) or without `--ref` for full-AI shots. Report DUP / STUTTER / PERIODIC findings with frame numbers; exit 1 = something to look at. See [[seedance-stutter-byteplus-smoothness]].
