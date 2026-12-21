---
name: feedback-vypusty-render
description: «випусти» / «випусти в аутпут» means queue AND start the AE render myself
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-11-30T12:41:21.353Z
---

When Artem says «випусти» (e.g. «випусти дейрі в аутпут»), add the comp to the render queue AND start the render (render.start) — don't stop at queueing.

**Why:** 2026-11-30 he said «ти запускай. коли кажу випусти - роби рендер» after I only queued WIECEJ DAIRY v014 per the CLAUDE.md "user presses Render" rule.
He also said «і зберігай проект теж сам» — save the AE project myself (ae_save_project) after edits and before/after a render; don't leave it to him.

**How to apply:** «випусти» counts as the explicit «запускай рендер» exception. Still check the output path (no overwrite), duration and that only the intended item is queued. Without «випусти» / «запускай рендер», keep queue-only. Output for AITest spots: `X:\BiedronkaAITest_231450\output\<YYYYMMDD>\<SPOT>_v###.mp4`.

**Overwrite rules (Artem 2026-12-15, all sessions; also in D:\Claude\CLAUDE.md):** in `_out` (`vfx\_out\SHOT_SPOT\...`) we ALWAYS overwrite the shot's existing version, no backup of the old file on D: («не треба старий на Д»), no extra word needed. For previews and other renders (`output\...`): «випусти» = render into a NEW file (never overwrite, take the next free suffix, tell him the name); «надпиши» = overwrite the existing file. Without those words do not touch an existing file on X: outside `_out`. 12-15 dair0080: overwriting `_out\dair0080.mov` after «випусти» was right; the preview did not exist yet.
The auto-mode classifier can block `render.start` that would overwrite; then ask him to press Render. Previews: H.264 15 Mbps template, Resize 1920x1080, full comp span (set the item's time span to 0..duration, the comp work area can be a short edit range).

**Shot previews: no versions (Artem 2026-12-21, overrides the suffix rule for shot previews):** «в аутпуті не робимо версій - якщо надписуємо в аут, надписуємо і в аутпут»; «якщо це наступний день - просто в дату відповідну кидаємо». Every `_out` release overwrites `output\<WIECEJ|MOJA_MA>\<today>\<SPOT>_<shot>.mp4`. On another day the preview goes into that day's folder with the same name. Never `_B`/`_C` (froz0090_B 12-21 was wrong). The suffix rule stays only for other renders outside `_out` and the shot previews. Also in D:\Claude\CLAUDE.md and cards\shot_tech.md.
