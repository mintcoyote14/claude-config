---
name: orka-katalog-naming
description: "KROPKA = our codename for Artur's ORKA Katalog (2027 campaign file browser + task planner): where it lives, its data files I can read, naming scheme, what not to touch"
metadata:
  node_type: memory
  type: reference
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-19T13:51:25.055Z
---

**Update 2026-12-19 (full study: `D:\Biedr\_tools\orka_katalog_study.md`):** only v07 now (`PROGRAM\v07`, older in `PROGRAM\Old`). Shots = .mov in `vfx\_out\SHOT_SPOT\<KAT>\` → `KATALOG\_dane\ujecia.json` (camera clip + TC per shot, key `<_out folder>/<stem>`, e.g. `WIECEJ_CHARACUTERIE/char0150`). Tasks practically unused (2 test files). `_katalog.csv` stale (1096/1245 rows → missing files): don't use it as a file index. No breakdown, statuses or assignments in Katalog. Its output scheme `output\<WIECEJ|MOJA_MA>\<date>` ≠ ours `output\_WIECEJ\<SPOT>\<date>`. Read it with `py -I D:\Biedr\_tools\katalog_read.py shot|spot|check|wizki` (read-only; complements shot_index.py).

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

Flow board ★ Pick copies takes into genai with this naming (target from the gen node name, e.g. `DAIRY_P01_mleko_gen` → `WIECEJ_DAIRY_STYCZEN_MLEKO_Vnn`); KROPKA picks new genai files up by itself. Watcher / Ask-Claude details: skill `orkan-flow`. See [[orkan-flow-app]], [[biedronka-2027-production]].

**12-19 study:** see `D:\Biedr\_tools\orka_katalog_study.md`.
- Katalog v07 is a Python + Qt desktop app (`PROGRAM\v07`). Its shots are the `.mov` files in `vfx\_out\SHOT_SPOT`.
- `KATALOG\_dane\ujecia.json` holds the camera clip + TC. `_wizki.csv` maps wizki to brand and path. `_katalog.csv` is stale.
- Read-only helper: `py -I D:\Biedr\_tools\katalog_read.py shot|spot|check|wizki`. Shot branches run `shot <id>` at start (`cards\shot_tech.md`, Start).
- Open questions to Artur (Artem sends them): the output scheme, `_out` variant naming, our genai under PRODUCTION, Katalog tasks as the corrections tracker.

**Artur's answers (12-19, 14:56):**
1. Output scheme: he will fix the Katalog to read our `output\_WIECEJ|_MOJA_MA\<SPOT>\<date>`. We keep our scheme.
2. `_out` variants (`_b`, `_fix_v00N`): he will think about a readable grouping. For now keep the names.
3. genai: he doesn't scan `shots\PRODUCTION` on purpose (heavy folders, the production shots are not expected to change much). Approved still/video in the Katalog is only for packshots shown with price tags. So don't copy our Flow takes to `shots\2027`.
4. Tasks: «możemy spróbować wrzucić w program i zobaczyć czy ma sens». A trial of keeping the corrections as Katalog tasks. Write to the Katalog only on Artem's command.

**Artur's changes 12-20 (v07 code + CZYTAJ.txt 11:22):**
- Output now `output\<WIECEJ|MOJA_MA>\<RRRRMMDD>\` (overrides answer 1); subfolders inside a date folder allowed (e.g. spot); old tree moved to `output\2026\`, not in the Katalog sidebar. Ours: `<SPOT>_<shot>.mp4` in the date folder ([[file-names-t1a-output-per-category]]).
- `_out` variants grouped (answer 2): names differing only by `_a`/`_b` or `_v001`/`_v002` = one shot (main file + "+N wariantow"); other endings (`_fixed`, `_pot_fix`) stay separate shots. Card rule: alternative `_out` = `<shot>_b.mov` / `<shot>_v002.mov`.
- Tasks: "Kto wykonuje" is a name list (stored as login, names in config.json `osoby`: a.popyk Artem, p.radkevich Pavel, a.swierczewski Artur, p.klosowicz Piotr, a.smolinska Agnieszka, w.pawlowska Weronika); "W trakcie" on a Wszyscy task assigns the clicker. Tasks are in use now (Artur assigns, e.g. fish0080 → Pavel).
- Writing a task JSON into `_zadania` on X: is blocked for Claude by the org X: policy: prepare it on D: (UTF-8, CRLF, indent 1) and give Artem a Copy-Item line.

- Task paths (Artem 12-20): only the `_out` and the preview in `output\`; never genai takes, stills or the `.aep`.

**2026-12-22 (Artem): gen-node names are the SHORT scheme** `<CAT>_<produkt>_vN` (`FV_pomidory_v5`; no `Pnn`, no `_gen`), the one in skill orkan-flow `snippet-and-presets.md`; `flow_board.shot_of` strips `_vN` and `CAT_ALIASES` expands `FV` / `CHARC`. My reading (Fable): this is for nodes whose ★ Pick goes to genai (stills, packshots, offers); shot-edit takes keep `<P>_<what>_vN[_draft]` with the shot prefix. **Offers (Artem 12-22, verbatim answer «F&V_pomidor_sliwkowy_v1»; earlier that day via WO «фрукти і овочі можна позначати як F&V»):** offer gen nodes are `<CAT>_<produkt lower>[_<variant>]_vN`, video `..._vid_vN_draft`; fruits and vegetables = `F&V`. It replaces `<PRODUCT>_gen_vN` of 12-20. `snippet_new.py` emits it since 12-22; `flow_board.shot_of` reads `F&V` / `FV` / `F_V` as one key; `&` never reaches a file name (pick = Katalog name, `take_in.py` drops the category token). Whether Flow keeps `&` in a node name was not verified on 12-22.
