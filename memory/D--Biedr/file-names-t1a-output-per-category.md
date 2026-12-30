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

**How to apply:** new files only; existing files are not renamed by us (AE / Flow links, the Katalog reads both). Details in `D:\Biedr\_tools\cards\price_card_shot.md` «FILE NAMES AND FOLDERS». Replaces the folder part of [[output-folders-2027]].
