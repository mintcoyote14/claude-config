---
name: orka-katalog-naming
description: "Artur's ORKA Katalog (2027 campaign file browser) — where it lives, folder structure and the file-naming scheme for genai/output files"
metadata:
  node_type: memory
  type: reference
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-11-30T14:26:10.443Z
---

**Program:** ORKA Katalog v03 by Artur Świerczewski (supervisor). Shortcut `X:\BiedronkaMojaMaWiecej2027_233050\ORKA_Katalog.lnk` → `vfx\assets\PRODUKTY\PROGRAM\v03\ORKA_Katalog.bat`. Docs: `PROGRAM\v03\CZYTAJ.txt`, config `PROGRAM\v03\config.json` (tag_tree, months, import_target). Artur asked everyone to keep naming tidy (2026-11-30).

**Folders:** `vfx\shots\2027\<KAMPANIA>\<KATEGORIA>\<MIESIAC>\genai\`
- KAMPANIA: `WIECEJ` (CHARCUTERIE, DAIRY, FISH, FRUITS_AND_VEGGIES, MEAT) · `MOJA_MA` (FROZEN, GROCERIES, HOME_CARE, PROMOTIONAL_MECHANISM, SNACKS_BEVERAGES_SWEETS)
- MIESIAC folders: `01_STYCZEN`, `02_LUTY`, `03_MARZEC`, `04_KWIECIEN`, `05_MAJ`
- other import subfolders allowed by config: art_direction, previews, dmp, source, compo (program only writes to genai by default).

**File name:** `[TYP_]KAMPANIA_KATEGORIA_MIESIAC_OPIS[_Vnn][_SUFIKS]` — uppercase, `_` only, no spaces, no Polish diacritics; MIESIAC in the name without the number (`STYCZEN`).
- Examples on disk: `WIECEJ_DAIRY_STYCZEN_SER_V01.png`, `WIECEJ_FRUITS_AND_VEGGIES_STYCZEN_WINOGRONA_JASNE_V03.png`, `MOJA_MA_HOME_CARE_STYCZEN_EDEN_V01.png`, `STILL_WIECEJ_DAIRY_STYCZEN_SER_DELIKATE`, `WIECEJ_DAIRY_STYCZEN_PIZZA_V01_FULL`.
- TYP optional: `STILL` / `PREV`. SUFIKS for boards: FULL, ALPHA, BLAT_TLO, TLO, BG, SHADOW, CIEN.
- Versions `_V01, _V02…` continue from the highest existing in the folder; never overwrite.

**Output:** `X:\BiedronkaMojaMaWiecej2027_233050\output\<WIECEJ|MOJA_MA>\<RRRRMMDD>\`. Wizki (product packshot PNGs) go to `vfx\assets\PRODUKTY\WIZKI_PNG_PSD` by brand.

**Don't touch** the shared catalog `PROGRAM\KATALOG\_katalog.csv` (tags, stars, Approved, notes; has its own lock/merge) — the program picks up new files in genai folders automatically (refresh ~3 s). Write-allowed paths for the program: `PROGRAM\v03\zapis_dozwolony.txt`.

Flow board «📨 Ask Claude» button (2026-11-30): writes `GRUDZIEN\ARTEM\_claude_request.json` (status waiting + new note keys). Keep a background watcher running: `py -I _tools\wait_request.py` (exits and prints the request + new notes). On wake: `py -I _tools\claude_status.py working "…"`, read notes/takes, write next `snippets\WIECEJ_<FILM>_packshots_vN.json` (gen nodes `_gen_vN`), then `claude_status.py done "vN nodes ready" --reply <jobId:i> "what I changed" …` (one short English reply per handled note — the board shows notes as ● not sent / ⏳ sent / ✓ Claude did it + reply) and re-arm the watcher. Artem wants this instead of typing «подивись коментарі».

Flow board (since 2026-11-30): ★ Pick copies the take straight into genai with this naming (target derived from the shot name, e.g. node `DAIRY_P01_mleko_gen` → `WIECEJ_DAIRY_STYCZEN_MLEKO_Vnn`; ✎ on the row overrides; stored in `_flow_board.json` → "targets"). So name Flow gen nodes `<KATEGORIA>_Pnn_<produkt>_gen` (or `<KAMPANIA>_<KATEGORIA>_...`) and make the product part match Artur's product names. See [[orkan-mcp]].
