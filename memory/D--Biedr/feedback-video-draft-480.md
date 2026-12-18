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

**2026-12-18, Laplacian test, groc0140 maka v3 (script `X:\_users\ArtemP\scripts\lapl_compare.py`, plate = 100 %):**

| Take | Sharpness |
|---|---|
| input (Bernard 4K take) | 33 % |
| Flow 480p draft | 9 % |
| Flow finalized draft | 18 % (same take as the draft, corr 0.99) |
| Flow direct 4K | 29 % |
| Magnific direct 4K, same inputs and prompt | 23 % |

- Orkan doesn't degrade direct generations.
- The soft finalize comes from BytePlus' draft→finalize path: Flow only sends the draft task id.
- Magnific Seedance 2.5 edit has no Draft mode (480p/720p/1080p/4K only), so the finalize can't be compared there.
- **Reference for sharpness tests = the camera plate** `source\<shot>.mov` (ProRes from Resolve), cut to the same frames. Never an AE render or `*_src4K_*` source: Artem adds effects there (sharpening), so it measures 116 % of the plate. Corrected 12-18 numbers vs the plate:

| Take | Sharpness |
|---|---|
| input | 38 % |
| Flow 4K | 33 % |
| Magnific 4K | 27 % |
| Flow finalized draft | 21 % |
| Flow draft | 10 % |
- **CORRECTION 12-18 12:23 (Bartek):** the soft finalize is Orkan Flow's autoconform. It scaled the 4K input plate to the draft's 480p instead of keeping it, so the finalize had no detail. A Flow update is coming. After it, repeat the draft→finalize test before trusting drafts again. Direct 4K was never affected.

