---
name: feedback-ae-labels
description: "AE label colours: woman pink, face crop fuchsia, man blue, product orange; old/off takes Brown; Sandstone only for precomps; 4K take above the old 1080p"
metadata:
  type: feedback
---

- **Per pass kind** (Artem 2026-12-08), on the layer and its footage item, every shot: woman actor swap Pink (4); face crop of that person Fuchsia (13); man actor swap Blue (8); product pass Orange (11). A new kind of pass gets its own unused colour; a crop/fix pass of the same subject a colour close to its parent. Graded plates stay Green (9).
- **Comps:** Yellow = IN PROGRESS, Green = DONE; TECH comps Purple ([[feedback-tech-renders-colour]]); backgrounds Sea Foam.
- **Sandstone (15) only for precomps** (12-17: «не робіть колір файлів в кольорі sand в афтері, в цьому кольорі робляться прекомпи»): never on footage or take layers. Existing Sandstone takes stay, don't redo them.
- **Old or disabled takes: Brown (12).**
- **4K over 1080p** (12-15: «позначай 1080 окремим кольором і над ним став 4к, 1080 тоді вимикай»): duplicate the 1080p take layer, replaceSource with the 4K take (keeps masks, matte, effects, label), start = plate frame of the 4K source / 25, fix X squeeze; the old 1080p layer goes Brown and off, kept under the 4K one. Check coverage against the latest edit XML in `offline\`, not old comp markers.

**Why:** several passes stack in one comp; one colour for all made them hard to tell apart, and Sandstone footage looked like precomps to him.

**How to apply:** set the label at import (`import_take.jsx` does it, [[pipeline-scripts]]). Related: [[feedback-ae-take-import-checklist]], [[feedback-ae-swap-keep-masks]].
