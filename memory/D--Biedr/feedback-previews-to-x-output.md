---
name: feedback-previews-to-x-output
description: "Every preview for Artem (also edit-piece previews of a shot) renders straight to X: output\\_WIECEJ|_MOJA_MA\\<SPOT>\\<today>, never to D:\\Biedr\\_tmp"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-15T13:22:44.942Z
---

Previews Artem asks for («випусти превку», incl. a shot's piece of the edit, e.g. EDIT_WIECEJ_FISH_vs1_B work area 8.68–14.04 for fish_piekarnik) go to X: `output\_WIECEJ\<SPOT>\<YYYYMMDD today>\` (FISH spot folder in use: `output\_WIECEJ\FISH\`), 15 Mbps H.264, not to `D:\Biedr\_tmp\fish`. D:\Biedr\_tmp is only for TECH/check renders.

**Why:** 2026-12-15 I rendered the fish_piekarnik edit preview to D: (copying the v11/v12 queue items) and Artem asked «чому не на Х? … в сьогоднішній».

**How to apply:** if today's date folder is missing, my mkdir on X: is denied — give him the `New-Item -ItemType Directory` command, then render. Same name as the earlier release (WIECEJ_FISH_vs1_piekarnik_B.mp4) in the new date folder. Related: [[output-folders-2027]], [[feedback-preview-15mbps]], [[feedback-deletes-via-terminal]].
