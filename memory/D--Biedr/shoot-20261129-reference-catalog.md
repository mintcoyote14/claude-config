---
name: shoot-20261129-reference-catalog
description: "Use when generating new Biedronka shots/stills/packshots or grading — 995 sharp reference stills from the 2026-11-29 shoot (PNG, no black bars) plus the CC grading-reel examples, both on X:, how to search them and what rules apply"
metadata:
  node_type: memory
  type: reference
  originSessionId: f40e6dbe-a30d-4e33-860b-c30fff46e864
  modified: 2026-12-01T14:52:35.083Z
---

**Folder:** `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\STILL_SHOT_KAMEROWE\` (~13 GB on X:, read only; copy what you need to your own working folder).
- `KATALOG_20261129\` — the catalog, 995 PNG 1620x1080, 12.5 GB, 6628 files, MD5-verified 2026-12-01. Built from the shoot clips (`offline\ProResLT\20261129`) with an exact BT.709 conversion, the 150 px black side pillars of the camera frames cropped.
- The first JPG build of this catalog (black side bars, small colour shift) was deleted and rebuilt as PNG on 2026-12-01 under the same name `KATALOG_20261129` (no "v2" in the name, Artem's wish); D: working copies were deleted too, so X: holds the only copies (folder now ~13 GB).
- `CC_PRZYKLADY_20261130\` — colour-grading (CC) reference from `output\20261130\1000_MojaMaWiecej2027_grading-v01.mov` (grading reel, 26.2 s) split into 16 shots (S01-S11 live/store/exterior, S12-S16 packshots): ProRes clips (stream copy), PNG stills 1:1 with the video, RGB parade / waveform / vectorscope sheets, `_grade_stats.csv`, `_shots.csv`, `CC_OPIS.md` (0.5 GB). Live shots carry the same black pillars as the video; sheets/stats use the picture area only.
- `AGENTS.md` / `CLAUDE.md` (agent instructions, self-contained), `INSTRUKCJA_PL.md` (Polish guide). Docs updated. A Polish colleague message was drafted in chat.

Catalog layout: `_INDEX.csv` (`;`, UTF-8-BOM: file;source_frame;reviewed_frame;section;shot;people;product;tags;note), `_OPIS.md`, `_PRZEGLAD\` contact sheets, folders 00_ALL, 01_DZIALY (NABIAL 223, SPOZYWCZE_SUCHE 179, OWOCE_WARZYWA 103, KAWA_HERBATA 94, KASA 93, MROZONKI 83, WEDLINY_LODOWKA 82, CHEMIA_PAPIER 63, PIECZYWO 50, KOSMETYKI 16, ZWIERZETA 9), 02_RAKURSY (WIDE_ALEJKA, MEDIUM_POSTAC, POV_WOZEK, TOP, POLKA_PRODUKT, DLON_PRODUKT, LOW_PRODUKT_FG, TASMA_KASA, CLOSEUP_TWARZ), 03_AKTORZY, 04_SWIATLO_LOOK, 05_PRODUKTY, 06_TOP_PICK (99), 07_TLO_PUSTE_NA_PACKSHOTY (100), 08_TORBA_WOZEK. File name `<SECTION>_<SHOT>_<CLIP>_f<frame>.png`; source clip `<CLIP>*.mov` at frame/25 s. Each still sits in several category folders (same file name), `00_ALL` has each once.

**How to apply when generating a new shot:** filter `_INDEX.csv` or list the folder, then look at the picture before using it. Typical picks: in-store packshot -> `07_TLO_PUSTE_NA_PACKSHOTY` + the matching department; hand taking a product -> `DLON_PRODUKT`; low wide product-in-foreground -> `LOW_PRODUKT_FG`; cart POV -> `POV_WOZEK`; aisle -> `WIDE_ALEJKA`; light/mood -> `04_SWIATLO_LOOK`; unsure -> `06_TOP_PICK`. Put chosen stills on the Magnific/Orkan board as references (downscaled copies) and combine with [[packshot-rules-2027]]. For colour matching use the CC folder (packshots vs S12-S16, live vs S01-S11).

**Why / rules:** Artem asked for a catalog of references from the shoot footage as the base for future generations; many frames per clip are fine; sharp subject, filmic background bokeh is wanted. Frames must match the video colour exactly (never alter colour; use explicit BT.709 conversion, `scale=in_range=tv:in_color_matrix=bt709:out_range=pc:out_color_matrix=bt709`, not ffmpeg's default for stills). Cast in the stills are benchmark talent that AI replaces (rights-purchased talent), so use refs for composition/camera/light/store look, not faces. New stills go into a new dated folder, never into an existing one.

**Gaps:** no meat/fish counters, no store exterior, few cosmetics/pet food; use `D:\_AI_\REFERENCJE` and the Magnific master board `BIEDRONKA REFERENCES AP`. Not uploaded to the master board (offer if asked). Related: [[orka-katalog-naming]]. Entry also in `D:\Claude\Orka\biedronka-reference-library.md`.
