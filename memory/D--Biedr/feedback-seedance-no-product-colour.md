---
name: feedback-seedance-no-product-colour
description: "Don't ask Seedance edit to change a product's colour — it shifts the colour of the whole frame, not the pack"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-09T13:54:33.107Z
---

In Seedance edit prompts, no colour instructions for a product (e.g. "the cream is lighter and warmer, label richer green"). Artem 2026-12-09 (GROCERIES 19 krem v3/v4): «воно просто робить колір всього кадру а не банки».

**Why:** the model applies the colour note to the whole frame grade instead of the one object.

**How to apply:** give the product colour only through the reference photo (real pack photo as Image 1) and describe shape/label/size in text; if the pack colour is still off, it gets fixed in AE (Artem grades, see [[feedback-colour-in-ae-artem]]). Related: [[feedback-seedance-gen-route]].
