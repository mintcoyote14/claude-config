---
name: feedback-ae-names-from-flow
description: "AI takes in AE (footage item + layer) carry the Flow gen node name, e.g. WD_A003C028_pawel_v4"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-07T10:52:39.339Z
---

Name AI takes in After Effects exactly like the Flow generator node that made them: the footage item in `FOOTAGE\AI` and its layer both get the gen node name (e.g. `WD_A003C028_anna_v3`, `WD_A003C028_pawel_v4`), no "(25fps)" or descriptive suffixes. Use the same name for the copied take file in `source\<clip>_AP\` (`<gen node>.mov`; Flow output-N > 0 → `_t2`, `_t3`).

**Why:** Artem, 2026-12-07: «називати файли в афтері так само як у флоу, щоб було видно звідки вони беруться».

**How to apply:** every take import ([[ai-video-edit-pipeline]]): find the job by `sourceName`, copy as `<sourceName>.mov`, import, set item and layer name to `<sourceName>`. The first two A003C028 takes on disk are still `A003C028_anna_v001.mov` / `A003C028_pawel_v001.mov` (renamed only inside AE).
