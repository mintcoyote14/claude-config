---
name: feedback-psd-artem-edits
description: "A PSD I hand to Artem for spot fixes is his once opened; never rebuild/overwrite it, add fixes into his file (his smart-object placeholders)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-14T11:41:08.520Z
---

2026-12-14 fish0080 `fish0080_f1748362_pstrag_v3_t1.psd`: I opened it in Photoshop for his spot fixes; he added a cut-out smart object placeholder `01` (1:1 crop of the sticker, 498 px). I then rebuilt the PSD from scratch with psd-tools and overwrote it, wiping his layer (the backup in `ref\_backup` saved it; restoring needed his OK).

**Why:** he works in the same file meanwhile; a size/mtime check minutes earlier is stale.
**How to apply:** once a PSD has been handed to Artem, never regenerate or overwrite it. Re-read its layers right before any change; deliver fixes as a separate file sized for his placeholder (Smart Object → Replace Contents), or add a layer into HIS file. Always back up first. Related: [[feedback-label-fix-1to1-crop]].
