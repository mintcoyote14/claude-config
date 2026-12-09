---
name: feedback-video-draft-480
description: Seedance edit tries go out as 480p drafts first (draft:true); Artem finalizes the good one to 1080p in Flow
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-09T15:31:25.356Z
---

Artem (2026-12-08, DAIRY Gouda/serek edits): «давай пробувати ці кадри на 480, потім фіналізуватимемо». New Seedance 2.5 edit snippets get `"resolution": "480p", "draft": true` (batchCount 1). He clicks «Add finalization node» on the draft that works; AE and chained passes use only the final, never the draft.

**Why:** the edits needed many tries (Gouda v1–v4, serek v1–v4); drafts are cheaper and faster.
**How to apply:** from the next version on (v4s were already running at 1080p when he said it, so they stay 1080p). Don't change a snippet whose node is already generated/running: check `jobs\*\job.json` for the gen name first. Related: [[feedback-video-batch-one]], [[feedback-flow-nodes-merge]].

**Finalized drafts are soft (2026-12-09).** A finalized 480p draft is only upscaled, not regenerated: DAIRY 12 `WD_A003C005_gouda_graded_v5` (draft → final) kept 42 % of the plate's sharpness and looked hazy (lifted blacks, double edge); Weronika noticed it in the client check. Measured on the same fridge area: plate 100 %, Pawel 1080p pass 73 %, v4 1080p chained 66 %, v5 finalized draft 42 %. Rule: a take that goes full-frame into a comp or becomes the source of a further pass is generated at 1080p directly (`resolution 1080p`, no draft). Drafts only test whether the idea works. Fewer chained passes; where nothing changes, take the background from the plate under a mask. Fix used: `WD_A003C005_gouda_graded_v6` = the v5 node at 1080p.

**Artem 2026-12-09: «не роби більше генерацій з драфтів».** Never use a draft take (`*_draft480*`, or a finalized draft) as the source-video of a new snippet. Why it hurts: for a draft job Flow sends the source itself downscaled to 854x480 (job `ca4db764` input-0 = 854x480 although the v4 source was 1080p), so the model never sees the detail.
**2026-12-09 (GROCERIES 18 zoom v6):** I wrote the 480p test with `"resolution": "480p"` but forgot `"draft": true`, so the good take was a plain 480p job (`plan.settings.draft: false`) and could not be finalized; Flow's Seedance node has no seed setting, so the fix was the same prompt at 1080p as a new node (zoom v7), which may differ from the test. Always put `"draft": true` on 480p tests. (Same day Artem: the finalize button disappeared in Flow for everyone, a Flow problem.)
Flow's «Big file warning threshold» (default 20 MB, Settings) is only a warning for clipboard/TEMP/embedded media, not an upload limit; Flow transcodes inputs above the BytePlus limits itself.
