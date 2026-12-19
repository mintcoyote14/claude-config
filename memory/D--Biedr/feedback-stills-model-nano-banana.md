---
name: feedback-stills-model-nano-banana
description: "Stills default = Nano Banana (Artem 2026-12-14 evening: GPT Image looks like slop on realistic stills); GPT Image 2.5 only on his request"
metadata:
  node_type: memory
  type: feedback
  originSessionId: a6695d38-256b-4440-8f80-a3755bf9150c
  modified: 2026-12-19T14:22:15.518Z
---

Realistic stills (people, food, interiors, plate stills) are generated with Nano Banana. GPT Image 2.5 (Sunburst) only when Artem asks for it. No GPT + Banana pairs by default.

**Why:** on 2026-12-14 morning Artem switched stills to GPT Image («переходимо на майбутнє на генерації гпт а не банана») because Nano Banana drifted magenta on FISH; the same evening he reversed it on the piekarnik stills: «що це за слоп херня в гпт ... давай вернемося на банану, він реалістичніше робить».

**How to apply:** every new still node uses Nano Banana; keep its magenta drift in check in the prompt ([[feedback-colour-in-ae-artem]]). Video stays Seedance.
