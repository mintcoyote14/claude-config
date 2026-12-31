---
name: feedback-ae-variants-one-comp
description: "In AE put new variants (stills, video takes) as layers stacked in the product's one comp, not as separate test comps"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-01T16:25:32.311Z
---

When trying a new still or video take under the price card in After Effects, add it as a new layer in that product's existing packshot comp (e.g. `WIECEJ_FRUITS_AND_VEGGIES_POMIDORY_SKLEP_v001` in `ae\WIECEJ_PACKSHOTY_prezentacja_v001.aep`), named `VAR still vN (gen NN)` / `VAR video …`, placed under the card, switched off unless asked; don't create TEST_ comps. Keep what is rendered unchanged unless Artem says which variant to use.

**Why:** Artem (2026-12-01): "можна просто поставити різні варіанти одним над одним в одній композиції, не треба багато цих композицій".

**How to apply:** copy layers (copyToComp) so his effects (Levels, Selective Color, grain) come along; one comp per product. Related: [[feedback-colour-in-ae-artem]], [[feedback-offer-ae-project-names]].
