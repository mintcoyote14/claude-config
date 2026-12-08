---
name: biedronka-2027-priorities-4k
description: "Weronika's assembly brief (2026-12-08: FV/DAIRY/CHARCUTERIE, Artem 4 DAIRY, actors→send→product, graded 8.6K ProRes plates, 2K/4K out, edit on Wed 12-09)"
metadata:
  node_type: memory
  type: project
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-08T10:39:27.015Z
---

**Brief for 2026-12-08 (Weronika, Teams 2026-12-07 22:51):** today three WIECEJ spots: FRUITS VEGGIES, DAIRY, WĘDLINY (CHARCUTERIE). Tasks are in the cloud Excel (breakdown). Split: Pavel Radkevich 2 FV + 2 DAIRY; Jędrzej Sosnowik 4 CHARCUTERIE; **Artem 4 DAIRY**; Marcin Struniawski the last shots of all 5 WIECEJ spots. After that switch to other spots, e.g. MOJA MA GROCERIES. Earlier priority (2026-12-07 14:41): FV, DAIRY, CHARCUTERIE, GROCERY; FISH later.

**Wizki:** `X:\BiedronkaMojaMaWiecej2027_233050\client\WIECEJ\WIZKI_DAIRY` (bialy_twarog_delikate_klinek.jpg, ser_zolty_swiatowid_gouda_500g.jpg/.psd), `…\WIZKI_CHARCUTERIE`, `…\WIZKI_FISH`, `…\WIZKI_MEAT`, plus `…\client\WIECEJ\20261207_wizki` (delikate_klinek.jpg, delikate_smietankowy.jpg, W13B_Gouda_v03.psd, W_20B_Pstrag_v01.psd, W_35_B_Marinero.psd).

**Plates: "pracujcie na proresach po dzisiejszym kolorze"** = `X:\BiedronkaMojaMaWiecej2027_233050\grading\20261207_preCC\WIECEJ_<SPOT>_vsN\<order>_<clip>.mov` (DAIRY_vs1, FRUITS_AND_VEGGIES_vs1, CHARCUTERIE_vs2). ProRes HQ **8640×5760** (full camera res), 25 fps, only the edit range (DAIRY 76–95 frames). These are the camera-resolution plates Artem was waiting for. DAIRY_vs1: 1_B003C011, 2_A003C028, 3_B003C012, 4_A003C005, 5_A005C012, 6_A003C008. Short (<97 fr at 24) → Flow pads by frame hold; plan the cut length.

**Confirmed in Teams 2026-12-08 10:01 (Teams shows the author as Pavel Radkevich; to Jędrzej, Artem, Pavel):** `grading\20261207_preCC` = the ProRes after colour for WIECEJ FRUITS VEGGIES, DAIRY, WĘDLINY. Client wizki expected in the evening. Swap people and products from these graded files. Make the shot with the person swap; if you are happy with it, give it to the author and Piotr Kłosowicz for accept; after accept go to the product swap. **Goal by end of 2026-12-08: close these 3 WIECEJ spots, at least one still per shot with the new actor AND the new product for the client's accept.**

**Done 2026-12-08 (Artem: «працюємо на пофарбованих кадрах, візьми їх за основу, перероби композиції»):** DAIRY AE comps 10_A003C028 / 12_A003C005 / 13_B003C012 rebuilt: 3840×2160, plate `GRADED_<n>_<clip>` at 0 (scale 37.5 %, pillarboxed 3:2 like the proxy), comp length = plate (94 / 78 / 83 fr); old proxy + 1080p takes kept as disabled layers shifted by the TC offset (A003C028 −3.28 s, A003C005 −14.6 s, B003C012 −5.96 s). All 6 DAIRY plates are in FOOTAGE\ORIGINAL. 4K sources `source\<clip>_AP\<clip>_graded_src_24fps_4k_97fr.mp4` (3840×2160, plate → 3240×2160 + bars, last frame held to 97). Snippets `WD_A003C028_anna_4k_v1`, `WD_A003C005_pawel_4k_v1`, `WD_B003C012_pawel_4k_v1` (resolution 4k); takes go into the comp at 0 s, conform 25 fps. Same recipe for the other spots' plates.

**CORRECTED RELEASE 2026-12-08 (Piotr Kłosowicz, Teams 10:23: "wczoraj wypuściliśmy błędnie materiały"):** the correct plates are `X:\BiedronkaMojaMaWiecej2027_233050\grading\20261208\WIECEJ_DAIRY_vs1_4K` and `…\20261208\WIECEJ_CHARCUTERIE_vs2_4K` (20261208 also has 8640×5760 versions and FRUITS_AND_VEGGIES_vs1). Checked for DAIRY: picture and grade are identical to 20261207_preCC; the difference is **1 s handles each side** (new frame 25 = old frame 0, TC 1 s earlier). `_4K` = ProRes HQ **4096×3072**: the full 3:2 frame scaled to 4096×2731, letterboxed in 4:3 (≈170 px bars top/bottom). In AE: scale **79.1016 %** (3240/4096), position centre → picture 1:1 with the old one. **Comps follow the new timing (Artem: «піджени композиції під таймінг нових грейдінг файлів»):** comp length = full plate incl. handles (09: 126, 10: 144, 12: 128, 13: 133 fr), plate at 0, edit range = work area from 1 s + comp markers EDIT IN/OUT, **AI takes go in at 1 s**; old proxy/1080p takes shifted +1 s too. DAIRY .aep switched (items replaced), the 4K sources and 4K snippets stay valid. 4th DAIRY shot (new PDF `D:\Biedr\breakdown\BREAKDOWN POST WIECEJ_jmp.pdf`): **B003C011 = WIECEJ_DAIRY_r051, comp 09_B003C011, "AKTOR DO WYMIANY, PRODUKT OK", Paweł Krzosek**, snippet WD_B003C011_pawel_4k_v1 (prefix WD16).

**FHD + whole grading file (Artem 2026-12-08, later the same day, overrides the 4K parts above):**
- «треба з закладками секундовими, щоб генерація повторювала файл грейдінгу» → the Seedance source = the WHOLE grading file incl. 1 s handles, every plate frame 1:1 at 24 fps, 145 fr (6 s, tail held); the take goes into the comp at **0 s** (comp = full plate, edit range = work area from 1 s).
- «файли всеодно робимо в фулл хд, не 4к» → AE comps **1920×1080** (plate scale 39.55 %), sources `source\<clip>_AP\<clip>_graded_handles_src_24fps_145fr.mp4` (1920×1080, picture 1620×1080 + side bars, cut from grading\20261208\WIECEJ_DAIRY_vs1 8640×5760), Flow nodes `resolution: "1080p"`, snippets/nodes `WD_<clip>_<who>_graded_v1`. The 4K snippets were retired (copies in `D:\Biedr\_tmp\backup\snip1208_4k_retired`); the 4K source mp4s stay unused in the source folders.
- If a 1080p take garbles pack labels, the same node can be switched to 4k in Flow.

**v002 (Artem 2026-12-08 ~11:35):** `…\DAIRY\01_STYCZEN\compo\WIECEJ_DAIRY_STYCZEN_AP_v002.aep` = current. Holds only today's takes (`WD_<clip>_<who>_graded_v1`, in 10_A003C028 Pawel on top of Anna) + the 4 used `_4K` plates; yesterday's 1080p takes, ProResLT proxies and unused plates 5/6 removed from the project (files stay on X:). v001 and its extra files removed from OneDrive. Actor steps done for 09/10/12/13. **Products (Gouda, serek śmietankowy, twaróg klinek): "по іншому попрацюємо поки"** — on hold, don't write product snippets until Artem says how; prepared frames (`source\<clip>_AP\frames\*_graded_v1.png`) and wizki in `ref\` are ready.

**Rules (as agreed):** first swap the actors; if happy, send the shot to Weronika; after her OK swap the product / aisle. Product/aisle may be approved on a still or on the shot (aisle swap better on a still). Actors go straight to video ([[workflow-frames-first-2027]] updated).

**Output:** final ProRes at **2K / 4K**; on Wednesday 2026-12-09 it goes into the edit.

**Resolution reason (2026-12-07):** Full HD swaps garble pack labels → generate at 2K/4K from the camera plates (Seedance 2.5 `resolution: "4k"`; draft 480p → finalize at 4k), or fix labels in compo / zoomed crops (ai-video-edit 4D).

**How to apply:** for Artem's 4 DAIRY shots cut sources from the graded 8.6K plates (scaled to the gen size), swap actors one by one, send, then product with the wizka from WIZKI_DAIRY. Re-read the cloud Excel (Artem exports .ods to `D:\Biedr\breakdown\`) for the exact 4 rows. Related: [[biedronka-2027-production]], [[feedback-packs-labels-change-only-listed]], [[ai-video-edit-pipeline]].
