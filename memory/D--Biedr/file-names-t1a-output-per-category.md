---
name: file-names-t1a-output-per-category
description: "RULE 2026-12-23: plansza files = STILL_T1A_WIECEJ_CHARCUTERIE_SALAMI_V01 / VIDEO_…; shot tree 01_STYCZEN → T1; output has one folder per category, spot edits in output\\2027\\POZOSTALE\\_MONTAZE"
metadata:
  type: project
---

Artur 2026-12-22 23:38 (Teams), Artem 2026-12-23: «тримаємося такої системи назв файлів - це правило». Artur 12-23 09:51: «każda kategoria ma swój folder eksportu. Finalnie na tym stanęliśmy».

- Names: `STILL_T1A_WIECEJ_CHARCUTERIE_SALAMI_V01`, `VIDEO_T1A_WIECEJ_CHARCUTERIE_SALAMI_V01` = type, week + half (T1A / T1B), campaign, category, product, Vnn. No month, VIDEO instead of PREV.
- Shot tree: `vfx\shots\2027\<KAMP>\<KAT>\T1` … `T5` (was `01_STYCZEN`, `02_LUTY`…). Old paths in AE, Flow, notes are dead.
- Output: `output\MOJA_DRINKS_SWEETS_SNACKS | MOJA_FROZEN | MOJA_GROCERIES | MOJA_HOME_CARE | MOJA_MA_GENERIC_MIX | MOJA_PROMO_MECH | WIECEJ_CHARCUTERIE | WIECEJ_DAIRY | WIECEJ_FISH | WIECEJ_FRUITS_VEGGIES | WIECEJ_MEAT\<YYYYMMDD>\`. `output\WIECEJ` and `output\MOJA_MA` are gone. Spot edits since 12-29: `output\2027\POZOSTALE\_MONTAZE\<YYYYMMDD>\`; old `output\2026` = `output\2027` (archive).

**Why:** Artur standardises plansza names for everyone (Darya too) and the Katalog v07 is built on them.

**How to apply:** new files only; existing files are not renamed by us (AE / Flow links, the Katalog reads both). Details in `D:\Biedr\_tools\cards\price_card_shot.md` «FILE NAMES AND FOLDERS». Replaces the folder part of.

**History and rules that still hold (merged from output-folders-2027; every `output\WIECEJ\` / `output\MOJA_MA\` path in it is dead):**
**CHANGED 2026-12-23: one output folder per category, see [[file-names-t1a-output-per-category]]. Every `output\WIECEJ\` / `output\MOJA_MA\` path below is history; bitrate and date rules still hold.**

Since 2026-12-20 (Artur in Teams to Artem + Pavel: «róbmy tylko dwa foldery na output … a podfoldery to już daty»): every preview or release Artem asks for renders straight to `X:\BiedronkaMojaMaWiecej2027_233050\output\WIECEJ\<YYYYMMDD>\` or `...\output\MOJA_MA\<YYYYMMDD>\`, today's date. No spot subfolders any more, so the spot goes into the file name: `<SPOT>_<shot>.mp4` (e.g. `WIECEJ_FISH_fish0080.mp4`, `MOJA_MA_GROCERIES_groc0150.mp4`); no versions and no `_B` / `_C` (Artem 12-21): the preview is overwritten together with its `_out`; the next day it goes into the new date folder under the same name.

- Old scheme `output\_WIECEJ|_MOJA_MA\<SPOT>\<date>` was moved by Artur to `output\2026\` (paths in older notes/records point there now).
- Date folder: reuse if it exists; mkdir on X: is blocked for Claude, give Artem one `py -I D:\Biedr\_tools\x_block.py make outdirs_<YYYYMMDD> --mkdir <dir> --mkdir <dir>` block (2027 does it each morning for both); no hand-written PowerShell for X:.
- Template "H.264 - Match Render Settings - 15 Mbps" (Artem 12-11: «на превки вистачить 15 мбпс»), resize 1920x1080, full comp span.
- ProRes `_out` (`vfx\_out\SHOT_SPOT\<SPOT>\<shot>.mov`) is unchanged: [[delivery-rules-2027-shot-spot]].
- `D:\Biedr\_tmp` is only for TECH / check renders ([[feedback-tech-renders-colour]]).

**Why:** Artur: splitting by category is too much clicking; what matters in output is quick access to the files of a given day. He is reorganising output for good and adapting the Katalog to it. (Before: Weronika 12-07 per spot and date; 12-15 Artem «чому не на Х?» after a preview went to D:.)

**How to apply:** every render queue item that is a preview; rules in `D:\Biedr\_tools\cards\shot_tech.md` (Renders). Naming/overwrite words in [[feedback-vypusty-render]].

**Price-card variants (Artem 2026-12-20):** several card styles of one shot go into a product subfolder of the date folder (e.g. `output\WIECEJ\20261220\kawa\`), each file named fully like its comp so it is clear what it is: `<KAMPANIA>_<KATEGORIA>_<MIESIAC>_<PRODUKT>_<ACTUAL|SEMI_TRANSPARENT|WHITE>.mp4` — not bare `ACTUAL.mp4` like Pavel's borówka.

**2026-12-22 (Artem, answers to the night-job questions):** the product folder inside `output\<WIECEJ|MOJA_MA>\<YYYYMMDD>\` is `W<NN>_<KAT>_<product>` (e.g. `W01_F&V_pomidor_sliwkowy`), this is the standard now, not the bare `<product>`. Client alternatives of one still get a suffix after `_STILL`: `..._STILL_FOLIA`, `..._STILL_BEZ_FOLII`, `..._STILL_ETYKIETA` (scheme OK'd; what to do with a superseded genai `STILL_..._V01` is still not answered).

**New day = new date folder (Artem 12-22: «якщо йде поправка - не надписуємо вчорашні пліки; новий день - нова дата в аутпуті, випускаємо все туди»)**: a correction never overwrites files of an earlier date; everything released today (stills, alternatives, mp4) goes to `output\<WIECEJ|MOJA_MA>\<today>\W<NN>_<KAT>_<product>\` under the same file names. Only `_out` is still overwritten in place. Related: [[feedback-vypusty-render]], [[weekly-offers-2027-branches]].

**Numbers (Artem 2026-12-31):** «ми випускаємо першу версію до агенції - тому пишемо 01 всі ті версії що ми генеруємо не рахуються, лише випущені». Vnn = released versions only, first release V01; old released files keep their names.
Several good takes can go to the agency at once: «то їх теж можна нумерувати за послідовністю» = V01, V02, V03 (2026-12-31).

**Stills in output = 1920x1080 only, usual name (Artem 2026-12-31):** «не треба випускати версію 4к візок в аутпут і додавати що це 1080 … просто випускаємо з назвами як раніше, тільки в меншій роздільній здатності, собі лишаємо як є». 2-3 MB PNG in output, the 4K of the same name in our genai.
