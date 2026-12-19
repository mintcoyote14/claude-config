---
name: feedback-flow-nodes-merge
description: "Flow nodes — while the current version's nodes are not generated yet, add new fixes into the SAME snippet/version instead of a new file"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-11-30T14:56:18.310Z
---

When a new board note arrives and the latest prepared nodes (e.g. `snippets\WIECEJ_DAIRY_packshots_v4.json`) have not been generated in Flow yet (no job with that `_gen_vN` sourceName in `%APPDATA%\orkan-flow\jobs`), merge the new fix into that same snippet/version — one "vN" containing all pending fixes. Only start vN+1 once vN has been generated.

**Why:** Artem, 2026-11-30: «обновляй ноди, якщо щось додалося, а я ще їх не генерував» / «мій теперішній коментар має потрапити в правки 4 разом з іншими» — he pastes one snippet per round, separate files per note are clutter.
**How to apply:** before writing a new snippet, grep the Flow jobs for the pending `_gen_vN` names; if none ran, update `..._vN.json` (unique ref names, shared refs deduplicated) and say it was updated. See [[orka-katalog-naming]] (Ask Claude protocol), [[orkan-flow-app]].
