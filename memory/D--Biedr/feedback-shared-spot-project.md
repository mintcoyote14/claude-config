---
name: feedback-shared-spot-project
description: "Work in one shared AE project per spot; per-shot projects go to PRODUCTION shot folders later, on command"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-16T11:40:52.833Z
---

Artem 2026-12-10: we work in the shared spot project (`vfx\shots\2027\<CAMP>\<SPOT>\01_STYCZEN\compo\<CAMP>_<SPOT>_STYCZEN_AP_v001.aep`), comps named by shot (`_MASTER\fish0070`, `OUT\OUT_fish0070`), plates from `vfx\shots\PRODUCTION\<SPOT>\<shot>\source\<shot>.mov`. Later I split it out / update the per-shot projects that live in the shot folders, not in the spot's compo folder.

**Why:** one place to work now; the shot folders are the delivery structure (ProRes etc., see [[delivery-rules-2027-shot-spot]]).

**How to apply:** don't create per-shot .aep files in the spot's compo folder. When asked to split/update, save per-shot copies into `vfx\shots\PRODUCTION\<SPOT>\<shot>\compo\` (the folder already exists in every shot; colleagues use `groc0000\compo\Moja_ma_Groceries_v01.aep`), reduced to that shot's comps (project.reduce), and keep them current from the shared project.

**Split ordered 2026-12-16:** «розбили композиції в ае по окремих шотах vfx - shotXXX - compo, але загальний проект щоб зберегли». DAIRY / FISH / GROCERIES branches got the task: shared .aep kept as is (backup), per-shot copies reduced to the shot → `PRODUCTION\<SPOT>\<shot>\compo\<shot>_AP_v001.aep` (name confirmed by Artem 12-16: «так, з _AP»; colleagues' own projects there stay without _AP), frame check vs shared, then work continues in the per-shot projects. HOME CARE (new branch 12-16) stays in one shared project until he says.

**Files always per shot (Artem 12-10 13:25):** «загальний проект це тільки щоб нам зручно було на 2 шотах працювати, всі файли йдуть конкретно по шотах, які ми потім переробимо кожен в окремий проект ае». The shared .aep is only a convenience; every file (24 fps cuts, TECH renders, intermediate takes, refs, accepted takes) goes into that shot's PRODUCTION folder: work files -> `vfx\shots\PRODUCTION\<SPOT>\<shot>\source\` (refs in `source\ref\`), accepted takes -> `genai\`. Nothing new into the shared `01_STYCZEN\source\` folders, so each shot project can be split out self-contained.

**Refs straight from X: (Artem 12-10 13:35):** «рефи можеш брати на пряму з Х, а не копіювати в папки з шотами» + «тільки наступні, якщо ти обрізаєш, то можеш норм класти на Х». From now on snippet ref nodes point at the original files on X: (e.g. `vfx\assets\_on_set\AKTORZY\<Name>\...iPhone_NNN.jpg`, 3024x4032 = within Flow limits), no plain copies/resizes. Only a derived file (crop, padded pack, marked still) is written, into the shot's `source\ref\`. Existing refs/snippets stay as they are.
