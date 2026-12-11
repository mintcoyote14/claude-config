---
name: feedback-ae-swap-keep-masks
description: "When a new file replaces a layer in AE (still → PSD, take v1 → v2), carry over that layer's masks / matte; never drop it in unmasked"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-11T12:15:08.747Z
---

When I put a new file in place of an existing layer in an AE comp (e.g. fish0080 2026-12-11: Artem's label-fix PSD in place of the masked freezer still `WF80_losos_freezer_fill_v5_t3`), the new layer must get the old layer's masks (or matte / track matte setup), not sit unmasked over the plate.

**Why:** Artem: «ти підставляв псд, але не застосував до нього маски ... наступного разу зважай на це». He had to make a track matte himself.

**How to apply:** before swapping, read the old layer's masks / track matte / effects; copy masks with the scale-ratio method (vertices = newAnchor + (v − oldAnchor)·f, tangents and feather ·f; f = oldScale/newScale), or use `layer.replaceSource` when sizes match so masks stay; then render a frame to check before any TECH render. Related: [[feedback-ae-variants-one-comp]], [[feedback-tech-renders-colour]].
