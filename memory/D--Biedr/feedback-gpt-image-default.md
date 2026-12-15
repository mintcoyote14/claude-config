---
name: feedback-gpt-image-default
description: Since 2026-12-14 all still generations in Flow use GPT Image 2.5 (Sunburst), not Nano Banana
metadata:
  type: feedback
---

Artem 2026-12-14: «переходимо на майбутнє на генерації гпт а не банана». Every new still node (product swaps, plate stills, clean plates, 1:1 label-fix crops, packshot stills) uses preset `gpt-image-2-5`, params `{"resolution": "2k"|"4k", "aspectRatio": ..., "quality": "high", "variant": "sunburst", "outputFormat": "png", "batchCount": 3}`, prompt in GPT brief form (Edit the input photo / References / Change / Keep unchanged / Look). Nano Banana only if Artem asks for it.

**Why:** Nano Banana 2.1 drifted magenta on the FISH fish stills (12-11/12-14); GPT Image 2.5 Sunburst kept colour and did the baked fish, the freezer fill and the label fixes well.
**How to apply:** default for all stills from now on; video stays Seedance. Related: [[feedback-colour-in-ae-artem]], [[feedback-label-fix-1to1-crop]].

**2026-12-14 evening — reversed for FISH piekarnik:** Artem: «що це за слоп херня в гпт ... давай вернемося на банану, він реалістичніше робить». GPT Image looked fake on the kitchen/oven/food stills; use Nano Banana for realistic live-action stills (people, food, interiors) unless he asks for GPT. Don't run GPT + Banana pairs by default any more.
