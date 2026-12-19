---
name: output-folders-2027
description: "Previews and renders go to X: output\\_WIECEJ|_MOJA_MA\\<SPOT>\\<YYYYMMDD today>, H.264 15 Mbps, second variant _B; never to D:"
metadata:
  type: feedback
---

Every preview or release Artem asks for (also a shot's piece of the edit) renders straight to `X:\BiedronkaMojaMaWiecej2027_233050\output\_WIECEJ\<SPOT>\<YYYYMMDD>\` or `...\output\_MOJA_MA\<SPOT>\<YYYYMMDD>\`, with today's date.

- Spot folders that exist (use these names): `_WIECEJ`: CHARCUTERIE, DAIRY, FISH, FRUITS_VEGGIES, MEAT. `_MOJA_MA`: FROZEN, GENERIC, GROCERIES, HOMECARE, PIWO, PROMO_MECHANIZM, SNACKS_BEVERAGES_SWEETS.
- Creating the date folder in `output\` is allowed (Artem 2026-12-16); an existing one is reused. If mkdir is blocked, give Artem the `New-Item -ItemType Directory` command.
- Template "H.264 - Match Render Settings - 15 Mbps" (Artem 12-11: «на превки вистачить 15 мбпс»), resize 1920x1080, full comp span. A second variant of a shot preview gets `_B` (fish0080_B.mp4).
- ProRes `_out` (`vfx\_out\SHOT_SPOT\<SPOT>\<shot>.mov`) is separate: [[delivery-rules-2027-shot-spot]].
- `D:\Biedr\_tmp` is only for TECH / check renders ([[feedback-tech-renders-colour]]).

**Why:** Weronika (12-07) collects released shots per spot and date; on 12-15 Artem asked «чому не на Х? … в сьогоднішній» after a preview went to D:. Artur confirmed on 12-19 that we keep this scheme (the Katalog will read it).

**How to apply:** every render queue item that is a preview; naming and overwrite words in [[feedback-vypusty-render]].
