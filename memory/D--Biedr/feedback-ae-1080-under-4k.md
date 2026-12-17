---
name: feedback-ae-1080-under-4k
description: "When a 4K take replaces a 1080p one in AE: 4K layer right above it (same masks/fx/label), old 1080p layer gets label Sandstone (15) and is disabled"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-15T14:42:10.049Z
---

4K swaps (DAIRY/FISH 12-15): duplicate the 1080p take layer, replaceSource with the 4K take (keeps masks, matte, effects, label), set start = plate frame of the 4K source / 25, fix X squeeze; then the old 1080p layer → label 15 (Sandstone) and enabled = false, kept in the comp under the 4K one.

**Why:** Artem 2026-12-15: «позначай 1080 окремим кольором і над ним став 4к, 1080 тоді вимикай».

**How to apply:** every 4K replacement; check coverage against the LATEST edit in offline (XML in offline\<newest>\AAF_VIDEO), not the comp's old EDIT markers. Related: [[feedback-ae-take-import-checklist]], [[feedback-ae-swap-keep-masks]], [[feedback-edit-timecodes]].

**2026-12-17:** Sandstone is reserved for precomps ([[feedback-ae-sandstone-precomps-only]]). The old 1080p or disabled take no longer gets Sandstone; it gets Brown (label 12).
