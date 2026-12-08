---
name: feedback-video-draft-480
description: Seedance edit tries go out as 480p drafts first (draft:true); Artem finalizes the good one to 1080p in Flow
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-08T14:43:06.694Z
---

Artem (2026-12-08, DAIRY Gouda/serek edits): «давай пробувати ці кадри на 480, потім фіналізуватимемо». New Seedance 2.5 edit snippets get `"resolution": "480p", "draft": true` (batchCount 1). He clicks «Add finalization node» on the draft that works; AE and chained passes use only the final, never the draft.

**Why:** the edits needed many tries (Gouda v1–v4, serek v1–v4); drafts are cheaper and faster.
**How to apply:** from the next version on (v4s were already running at 1080p when he said it, so they stay 1080p). Don't change a snippet whose node is already generated/running: check `jobs\*\job.json` for the gen name first. Related: [[feedback-video-batch-one]], [[feedback-flow-nodes-merge]].
