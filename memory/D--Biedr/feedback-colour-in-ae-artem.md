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

**How to apply:** in Nano Banana prompts for store shots add a line that neutrals (ceiling, white lights, floor tiles) are neutral to very slightly green like a real fluorescent-lit store, never pink or magenta; skin natural, not pink. Leave AE grading to Artem. Related: [[packshot-rules-2027]], [[feedback-seedance-gen-route]].

**Chained edits stack the cast (fish_piekarnik 2026-12-11):** each Nano Banana edit made from the previous take adds magenta: mean (R+B)/2−G went +0.025 (v1) → +0.040 (v2) → +0.050…0.057 (v3), against +0.018 in the real previous shot; Artem: «нано банана пішов в мадженту сильно». In every edit-from-a-take prompt add a COLOUR block (match the target shot's balance, warm = yellow-orange not pink, whites/greys/shadows neutral) and measure the result against the target before chaining further.
