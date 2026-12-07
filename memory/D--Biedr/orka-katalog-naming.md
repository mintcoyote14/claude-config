---
name: orka-katalog-naming
description: "KROPKA = our codename for Artur's ORKA Katalog (2027 campaign file browser + task planner): where it lives, its data files I can read, naming scheme, what not to touch"
metadata:
  node_type: memory
  type: reference
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-07T08:42:39.987Z
---

**Codename: KROPKA** (Artem asked for one on 2026-12-07) = ORKA Katalog by Artur Świerczewski (supervisor), built with Jędrzej (IT). Versions side by side in `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\PROGRAM\v04|v05|v06\` (each has `app\WERSJA.txt`, e.g. `2026-12-04.v06`, and `CZYTAJ.txt` = full manual). Shortcut `X:\BiedronkaMojaMaWiecej2027_233050\ORKA_Katalog.lnk`. Python app; naming rules in `app\naming.py`, task rules in `app\tasks_core.py` — I can import/read them, never edit.

**Shared data (all read-only for me unless Artem + Artur agree):** `PROGRAM\KATALOG\`
- `_katalog.csv` (`;`, UTF-8): sciezka;nazwa;folder;format;kampania;kategoria;miesiac;typ;opis;wersja;ujecie;tagi;wizki;uzyta_w;marka;…;ocena;approved — ~890 files. Has its own lock/merge (`_katalog.lock`) → never write it.
- `_log.csv`: who did what when (import, tags…). `_wizki.csv`: wizka number, brand, used on which boards.
- `_zadania\<id>.json`: tasks (fields tytul, opis, kampania, artysta, zlecil, status Do zrobienia/W trakcie/Gotowe, priorytet, sciezki, wynik, zdjete, komentarze). v06 can move tasks to a server (`zadania_serwer` in config.json, empty on 2026-12-07) + Teams notifications.
- `_on_set\AKTORZY\<NAME>\` = actors (vfx\assets\_on_set); write-allowed paths: `PROGRAM\v0x\zapis_dozwolony.txt`.

**Folders:** `vfx\shots\2027\<KAMPANIA>\<KATEGORIA>\<MIESIAC>\<genai|art_direction|previews|dmp|source|compo>\`
- KAMPANIA: `WIECEJ` (CHARCUTERIE, DAIRY, FISH, FRUITS_AND_VEGGIES, MEAT) · `MOJA_MA` (FROZEN, GROCERIES, HOME_CARE, PROMOTIONAL_MECHANISM, SNACKS_BEVERAGES_SWEETS); months `01_STYCZEN`…`05_MAJ`.

**File name:** `[TYP_]KAMPANIA_KATEGORIA_MIESIAC_OPIS[_Vnn][_SUFIKS]` — uppercase, `_`, no diacritics, month without number (`STYCZEN`). TYP STILL/PREV (UI says VIDEO). Board suffixes FULL, ALPHA, BLAT_TLO, TLO, BG, SHADOW, CIEN. Versions continue from the highest in the folder, never overwrite. Shot-level names for the 10 spots: Weronika + Artur still deciding (2026-12-07).

**Output:** `X:\BiedronkaMojaMaWiecej2027_233050\output\<WIECEJ|MOJA_MA>\<RRRRMMDD>\`.

Flow board ★ Pick copies takes into genai with this naming (target from the gen node name, e.g. `DAIRY_P01_mleko_gen` → `WIECEJ_DAIRY_STYCZEN_MLEKO_Vnn`); KROPKA picks new genai files up by itself. Watcher / Ask-Claude details: skill `orkan-flow`. See [[orkan-mcp]], [[biedronka-2027-production]].
