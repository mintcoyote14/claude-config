---
name: output-folders-2027
description: "Previews go to X: output\\WIECEJ|MOJA_MA\\<YYYYMMDD today>\\<SPOT>_<shot>.mp4 (Artur 12-20: no spot folders), H.264 15 Mbps; never to D:"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8e250284-7a88-451c-a9e0-5835e2447bc6
  modified: 2026-12-20T10:04:45.712Z
---

Since 2026-12-20 (Artur in Teams to Artem + Pavel: «róbmy tylko dwa foldery na output … a podfoldery to już daty»): every preview or release Artem asks for renders straight to `X:\BiedronkaMojaMaWiecej2027_233050\output\WIECEJ\<YYYYMMDD>\` or `...\output\MOJA_MA\<YYYYMMDD>\`, today's date. No spot subfolders any more, so the spot goes into the file name: `<SPOT>_<shot>.mp4` (e.g. `WIECEJ_FISH_fish0080.mp4`, `MOJA_MA_GROCERIES_groc0150.mp4`); a second variant gets `_B`.

- Old scheme `output\_WIECEJ|_MOJA_MA\<SPOT>\<date>` was moved by Artur to `output\2026\` (paths in older notes/records point there now).
- Date folder: reuse if it exists; mkdir on X: is blocked for Claude, give Artem the `New-Item -ItemType Directory` line (2027 does it each morning for both).
- Template "H.264 - Match Render Settings - 15 Mbps" (Artem 12-11: «на превки вистачить 15 мбпс»), resize 1920x1080, full comp span.
- ProRes `_out` (`vfx\_out\SHOT_SPOT\<SPOT>\<shot>.mov`) is unchanged: [[delivery-rules-2027-shot-spot]].
- `D:\Biedr\_tmp` is only for TECH / check renders ([[feedback-tech-renders-colour]]).

**Why:** Artur: splitting by category is too much clicking; what matters in output is quick access to the files of a given day. He is reorganising output for good and adapting the Katalog to it. (Before: Weronika 12-07 per spot and date; 12-15 Artem «чому не на Х?» after a preview went to D:.)

**How to apply:** every render queue item that is a preview; rules in `D:\Biedr\_tools\cards\shot_tech.md` (Renders). Naming/overwrite words in [[feedback-vypusty-render]].

**Price-card variants (Artem 2026-12-20):** several card styles of one shot go into a product subfolder of the date folder (e.g. `output\WIECEJ\20261220\kawa\`), each file named fully like its comp so it is clear what it is: `<KAMPANIA>_<KATEGORIA>_<MIESIAC>_<PRODUKT>_<ACTUAL|SEMI_TRANSPARENT|WHITE>.mp4` — not bare `ACTUAL.mp4` like Pavel's borówka.
