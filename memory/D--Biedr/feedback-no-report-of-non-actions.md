---
name: feedback-no-report-of-non-actions
description: "Report only what I did; no lines like \"didn't push to OneDrive\", \"didn't touch X\", \"render not started\""
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-09T11:35:24.788Z
---

In reports to Artem, list only what was actually done. Leave out sentences about things I did not do: "на OneDrive не пушив", "чергу не чіпав", "старі файли не видаляв", "рендер не запускав" and similar.

**Why:** Artem, 2026-12-09: «і не роби рапорт на того шо ти не робив». The rules (OneDrive push only on his command, undo cleanup and so on) are standing defaults he already knows, so repeating them every time is noise.

**How to apply:** after a task, report the result, the paths and real problems found (e.g. "18 has no black bars"). Mention a skipped step only when it blocks him or he has to decide something about it. Related: [[feedback-ae-undo-mismatch]], [[onedrive-mirror-pipeline]].
