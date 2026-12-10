---
name: on-set-refs-catalog-20261209
description: "Use when generating new Biedronka shots/stills/packshots in a scene — 1464 categorised on-set photos (store, produce, home/loft sets, dishes, carts, props) in vfx\\assets\\REFS\\KATALOG_ON_SET_20261209 on X:, how to search, rules"
metadata:
  node_type: memory
  type: reference
  originSessionId: f40e6dbe-a30d-4e33-860b-c30fff46e864
  modified: 2026-12-09T16:17:32.927Z
---

**Folder:** `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\REFS\KATALOG_ON_SET_20261209\` (14.3 GB, 7935 files, MD5-verified 2026-12-09, read only). Built on Artur's request ("zrób takie same, ale na bazie zdjęć z planu, jako dodatkowy folder"; Artem 12-09: «зроби каталог тут .../vfx/assets/REFS, так як раніше, розбий на категорії, інструкція для агентів»).

- Source: `vfx\assets\_on_set\DAY_1..DAY_5` (1483 Nikon Z f JPEG, sRGB). Not included: `AKTORZY` (actor photos stay by name) and empty DAY_6/7. 1464 kept, 19 left out (`_POMINIETE.csv`: crew, equipment, defocused, accidental).
- Catalog copies are 3000 px long edge JPEG q93 with embedded sRGB, no crop/grade; originals in `_on_set` (path in `_INDEX.csv` column `orig`).
- `REFS\AGENTS.md` / `CLAUDE.md` (agent instructions, identical) and `INSTRUKCJA_PL.md` sit in `REFS\`.
- Layout: `_INDEX.csv` (`;`, UTF-8 BOM: file;orig;day;section;shot;people;product;tags;orient;orig_px;sharp;seria;seria_best;note), `_PRZEGLAD\` (66 contact sheets per section + TOP_PICK), `00_ALL`, `01_DZIALY_I_MIEJSCA\<SECTION>` (OWOCE_WARZYWA 189, DOM_KUCHNIA 184, DOM_STOL 163, SKLEP_OGOLNY 111, PRODUKT_PLAN 107, RODZINA_SCENA 83, PORTRET 80, DOM_SALON 80, KASA 73, MIESO_PREP 57, MROZONKI 46, SPOZYWCZE_SUCHE 46, SLODYCZE_PRZEKASKI 45, CHEMIA_KOSMETYKI 44, MIESO_WEDLINY 40, NABIAL 35, PIECZYWO 35, DANIE 30, KAWA_HERBATA 8, NAPOJE_ALKOHOL 8), `02_RAKURSY\<SHOT>` (WIDE_PRZESTRZEN, SREDNI, FRONT_POLKA, DETAL_CLOSE, TOP_FLATLAY, DLON_PRODUKT, POV_WOZEK, PORTRET), `03_LUDZIE`, `04_SWIATLO_LOOK` (BOKEH, SWIATLO_CHLODNE, SWIATLO_OKNO, EMOCJA), `05_PRODUKT_CZYTELNY` (374), `06_TOP_PICK` (205), `07_TLO_PUSTE_NA_PACKSHOTY\SKLEP|DOM_PLAN` (37 / 206), `08_SPECJALNE` (ZIELONE_SKRZYNKI, CENOWKA, SZEROKI_KADR, MIEKKIE_TLO), `09_SERIA_NAJOSTRZEJSZE` (714, one sharpest per burst). File name `<SECTION>_<SHOT>_<ORIG>.jpg` (`SKLEP_n` = day 1, `2_DAY_n`...`5_DAY_n`).

**How to apply:** filter `_INDEX.csv` (section/shot/tags/orient) or list a folder, look at the picture before using. Packshot in a home scene -> `07_TLO_PUSTE_NA_PACKSHOTY\DOM_PLAN` + DOM_STOL/DOM_KUCHNIA; in a store -> `...\SKLEP` or the department; vertical plates -> `orient = PION`. Complements [[shoot-20261129-reference-catalog]] (camera frames of 11-29); photos = high-res detail, home/loft, days 2-5.

**Rules:** tags were assigned from contact sheets by sub-agents, so verify visually. Pack faces/packshots come from Darya's BENCHMARK packshots, not these photos ([[packshot-rules-2027]]); people are stand-ins, not final talent. Source folder in [[on-set-photos-2027]]. Review/working files were on `D:\Biedr\_tmp\refs_onset` (deleted after copy).
