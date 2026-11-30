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
