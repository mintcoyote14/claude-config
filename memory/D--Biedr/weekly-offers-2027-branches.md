---
name: weekly-offers-2027-branches
description: "2027 weekly offers run in the offers branch + per-week branches W01, W02…; not reported to 2027; output in vfx\\shots\\2027"
metadata:
  node_type: memory
  type: project
  originSessionId: 45761b89-cf4d-4650-89db-bdd2e3872117
  modified: 2026-12-20T13:36:37.779Z
---

Artem 2026-12-20: the weekly offers of the 2027 campaign (first WIĘCEJ NIŻ F&V, January W01A–W04B) are controlled by the offers branch via Artur's ORKA Katalog. Per-week branches are named W01, W02, … and are started/controlled by the offers branch. They work from documents and scripts to save credits (`D:\Biedr\_tools\offers_check.py`, `offers\plan_2027.json`, `offers_2027.md`, `cards\week_brief.md`). Weekly offers are NOT reported to 2027 (2027 does the production spots). Output goes to `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\2027\`. Frictions and tool ideas go to the Fable pipeline branch, which optimizes.

Delivery (Artur 12-20): finished packshots/stills → Katalog «Importuj» window (WIECEJ, FRUITS_AND_VEGGIES, 01 Styczeń, product name e.g. BOROWKA, podfolder genai) → program names them `WIECEJ_FRUITS_AND_VEGGIES_STYCZEN_<PRODUCT>_Vnn` into `vfx\shots\2027\…\01_STYCZEN\genai`. Artem drags them in. Tries + Orkan `.ofl` stay in `vfx\shots\PRODUCTION\<SPOT>\…` as before.

New format 2027 (Artem 12-20): only graphics (price cards, stickers) carry over from 2026; boards are generated anew in Orkan Flow. Pavel does borówka + pomidory; we do the other boards. Offers Flow board = same flow_board.py with `BOARD_PROFILE=offers` on http://localhost:8767/work (records `D:\Biedr\_tools\offers\board\records`, built by `offers_board.py`; snippets `offers\snippets`, "shot" = record id like W01B_TRUSKAWKA; gen node `FV_<katalog_name>_gen_vN` so ★ Pick lands in genai with the Katalog name).

**Why:** 2027 is busy with production spots; Artem wants a cheap, scripted weekly routine.
**How to apply:** don't route offer details through 2027; start week branches from `cards\week_brief.md`; send optimization points to Fable. Related: [[orka-katalog-naming]], [[feedback-kropka-write-on-command]], [[feedback-watch-process-optimize]].
