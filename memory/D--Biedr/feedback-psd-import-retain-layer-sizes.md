---
name: feedback-psd-import-retain-layer-sizes
description: "Every PSD goes into AE as Composition - Retain Layer Sizes (ImportAsType.COMP_CROPPED_LAYERS), never plain Composition"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 40b6b5d4-31db-4663-99f1-adb64b6a7a39
  modified: 2026-12-20T16:08:24.821Z
---

All PSD files (price cards / cenówki, boards, graphics) are imported into After Effects as **Composition - Retain Layer Sizes**: in scripts `ImportOptions.importAs = ImportAsType.COMP_CROPPED_LAYERS`, never `ImportAsType.COMP` (which makes every layer full-frame 1920x1080).

**Why:** Artem 2026-12-20 on the Cafe d'Or price-card AE project: «всі файли з псд імпортуються в ае як ретаін леєр сайз». Layers keep their own bounds (card 454x586, legal 1411x24), so they can be moved, scaled and animated around their own anchor.

**How to apply:** every PSD import in any AE project (offers price cards, production shots). After import, check a layer's width/height is its own size, not the comp size. Related: [[packshot-rules-2027]] (price card PSDs: disable the `plansza` group's bg + product), [[feedback-ae-labels]].
