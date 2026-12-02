---
name: feedback-colour-in-ae-artem
description: "Artem fixes colour of stills/videos in After Effects himself; Nano Banana drifts to magenta — don't add colour effects in AE, only prevent it in prompts"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-01T16:01:35.916Z
---

Nano Banana 2.1 regularly drifts to a magenta cast (measured 2026-12-01: neutrals ~+2 magenta vs the real store's ~−4 green under fluorescent light). Artem corrects colour in After Effects himself (Levels, Selective Color, Add Grain, later Marcin Struniawski's plugin). Do NOT add colour-correction effects to his AE comps; when asked about colour, measure and report, and fix it upstream in the prompt.

**Why:** Artem (2026-12-01) after I added a green photo filter on the tomato still: "не треба, я сам поправлю в афтері".

**How to apply:** in Nano Banana prompts for store shots add a line that neutrals (ceiling, white lights, floor tiles) are neutral to very slightly green like a real fluorescent-lit store, never pink or magenta; skin natural, not pink. Leave AE grading to Artem. Related: [[packshot-rules-2027]], [[feedback-video-batch-one]].
