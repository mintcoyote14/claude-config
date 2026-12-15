---
name: feedback-no-foodstyling-ref
description: Never add the FOODSTYLING_TROUT ref to fish_piekarnik stills; describe the baked look in words instead
metadata:
  type: feedback
---

Artem 2026-12-15: «той всратий фуд стайл, забудь, не додавай його, він погано впливає на генерації, краще опиши». The ref `source\fish_piekarnik_AP\ref\FOODSTYLING_TROUT_left.png` must not go into any fish_piekarnik snippet again.

**Why:** it pulls the generations toward its look and makes them worse.
**How to apply:** for baked/roasted fish stills, give only the base frame as image ref and describe the doneness, skin, colour and garnish in the prompt. Related: [[packshot-rules-2027]].
