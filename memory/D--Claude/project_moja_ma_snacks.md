---
name: project_moja_ma_snacks
description: "Spot MOJA_MA_SNACKS_BEVERAGES_SWEETS (song-driven stillomatic) — board, audio, AE, render, pipeline, status"
metadata:
  node_type: memory
  type: project
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-10-27T12:23:01.258Z
---

New spot (27.10.2026) **MOJA_MA_SNACKS_BEVERAGES_SWEETS**, 30 s, to the song. Audio `X:\BiedronkaAITest_231450\audio\20261027\moja ma opcoes 25 oct 02 DRINKS SWEETS SNACKS.wav` (30.0 s); lyrics image `…\audio\20261027\drinks sweets snacks.jpeg`, text in `X:\_users\ArtemP\temp\songsMojaMa.pdf`. Magnific board `MOJA_MA SNACKS BEVERAGES SWEETS AP 01` = space a314b572-3eea-4f8d-a425-78b6ca3ddbde in project 48fb43fd (same as MEAT). Refs from master board in 3 panels (store interior 01/013/014/014_01/015/019/021/03/05/09, brand+grade+torba, storefront+1250555). Part 2 of the WIĘCEJ-style Biedronka campaign: verses = home/outdoor, chorus (S10–S12) = store.

**Why:** Artem makes the Moja Ma series (earlier: OWOCE, BAKERY, GROCERIES etc.). **How to apply:** follow stillomatic-creation + [[reference_master_ref_board]] + [[feedback_stills_casting_look]]; storyboard lives in chat; timing under the vocal is set by Artem himself.

**Pipeline:** Nano Banana 2 (`imagen-nano-banana-2`), 2K, 16:9, one generator per scene → "— stills" list (accumulate). 3 gens per scene = 3 parallel `spaces_run` with mode "singular". Never rework a finished generation (relight/patch gave poor results) — rewrite the base prompt and rerun; ALL gens must land in the scene list (no side generator nodes). Artem extracts the pick as a Creation node (#N, right of the list); I read its creationIdentifier from spaces_state, download render.png via creations_wait url, save as new file name in `genai\20261027`, import to AE, `layer.replace_source` (keeps timing). Store scenes: private-label packs, no competitor logos (Milka/Hershey's/Lay's were a problem), colours warm and filmic like Piotr's reference (not teal-hospital), visible grain, less ceiling/floor, people smiling.

**AE (27.10.2026):** `X:\BiedronkaAITest_231450\vfx\shots\MojaMa_Drinks_Sweets_Snacks\compo\mojama_dss_still_v001.aep` (comp `mojama_dss` id 40, 1920x1080, 25 fps, 30 s; STILLS folder id 263). 12 stills S01–S12 (+S03 mama_sok, S08_v2, S09b_v2, S10b/c/d/e, S11b) in `genai\20261027`. Layer order near the end: …S11b, S10c, S10e, S10d, S12, audio. S10d now = `S10d_sklep_para_zakupy_v2.png` (couple from S12 with full cart, shelves on one side, Piotr's lighting).

**Render:** `X:\BiedronkaAITest_231450\output\20261027\mojama_dss\mojama_dss_v001.mp4` (H.264 + AAC, 30 s, 1920x1080, 25 fps, ~58 MB), rendered 27.10 on Artem's explicit command; it still has the old S10e with Milka/Hershey's and old S10d.

**Open:** S10e (boy with mum) has competitor brands in the AE version; 3 competitor-free gens await Artem's pick. Piotr's feedback (Teams, 27.10): penultimate shot = aisle closer, one side only, the couple from the exit shot with full shopping — done as S10d v2.
