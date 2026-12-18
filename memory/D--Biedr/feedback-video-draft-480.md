---
name: feedback-video-draft-480
description: Seedance edit tries go out as 480p drafts first (draft:true); Artem finalizes the good one to 1080p in Flow
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-09T15:31:25.356Z
---

Artem (2026-12-08, DAIRY Gouda/serek edits): «давай пробувати ці кадри на 480, потім фіналізуватимемо». New Seedance 2.5 edit snippets get `"resolution": "480p", "draft": true` (batchCount 1). He clicks «Add finalization node» on the draft that works; AE and chained passes use only the final, never the draft.

**Why:** the edits needed many tries (Gouda v1–v4, serek v1–v4); drafts are cheaper and faster.
**How to apply:** from the next version on (v4s were already running at 1080p when he said it, so they stay 1080p). Don't change a snippet whose node is already generated/running: check `jobs\*\job.json` for the gen name first. Related: [[feedback-video-batch-one]], [[feedback-flow-nodes-merge]].

**Finalized drafts are soft (2026-12-09).** A finalized 480p draft is only upscaled, not regenerated: DAIRY 12 `WD_A003C005_gouda_graded_v5` (draft → final) kept 42 % of the plate's sharpness and looked hazy (lifted blacks, double edge); Weronika noticed it in the client check. Measured on the same fridge area: plate 100 %, Pawel 1080p pass 73 %, v4 1080p chained 66 %, v5 finalized draft 42 %. Rule: a take that goes full-frame into a comp or becomes the source of a further pass is generated at 1080p directly (`resolution 1080p`, no draft). Drafts only test whether the idea works. Fewer chained passes; where nothing changes, take the background from the plate under a mask. Fix used: `WD_A003C005_gouda_graded_v6` = the v5 node at 1080p.

**Artem 2026-12-09: «не роби більше генерацій з драфтів».** Never use a draft take (`*_draft480*`, or a finalized draft) as the source-video of a new snippet. Why it hurts: for a draft job Flow sends the source itself downscaled to 854x480 (job `ca4db764` input-0 = 854x480 although the v4 source was 1080p), so the model never sees the detail.
**2026-12-09 (GROCERIES 18 zoom v6):** I wrote the 480p test with `"resolution": "480p"` but forgot `"draft": true`, so the good take was a plain 480p job (`plan.settings.draft: false`) and could not be finalized; Flow's Seedance node has no seed setting, so the fix was the same prompt at 1080p as a new node (zoom v7), which may differ from the test. Always put `"draft": true` on 480p tests. (Same day Artem: the finalize button disappeared in Flow for everyone, a Flow problem.)
Flow's «Big file warning threshold» (default 20 MB, Settings) is only a warning for clipboard/TEMP/embedded media, not an upload limit; Flow transcodes inputs above the BytePlus limits itself.

**2026-12-18, Laplacian test, groc0140 maka v3 (script `X:\_users\ArtemP\scripts\lapl_compare.py`, plate = 100 %):**

| Take | Sharpness |
|---|---|
| input (Bernard 4K take) | 33 % |
| Flow 480p draft | 9 % |
| Flow finalized draft | 18 % (same take as the draft, corr 0.99) |
| Flow direct 4K | 29 % |
| Magnific direct 4K, same inputs and prompt | 23 % |

- Orkan doesn't degrade direct generations.
- The soft finalize comes from BytePlus' draft→finalize path: Flow only sends the draft task id.
- Magnific Seedance 2.5 edit has no Draft mode (480p/720p/1080p/4K only), so the finalize can't be compared there.
- **Reference for sharpness tests = the camera plate** `source\<shot>.mov` (ProRes from Resolve), cut to the same frames. Never an AE render or `*_src4K_*` source: Artem adds effects there (sharpening), so it measures 116 % of the plate. Corrected 12-18 numbers vs the plate:

| Take | Sharpness |
|---|---|
| input | 38 % |
| Flow 4K | 33 % |
| Magnific 4K | 27 % |
| Flow finalized draft | 21 % |
| Flow draft | 10 % |
- **CORRECTION 12-18 12:23 (Bartek):** the soft finalize is Orkan Flow's autoconform. It scaled the 4K input plate to the draft's 480p instead of keeping it, so the finalize had no detail. A Flow update is coming. After it, repeat the draft→finalize test before trusting drafts again. Direct 4K was never affected.
- **12-18: Artem turned OFF Flow «auto-conform references»** (`%APPDATA%\orkan-flow\preferences.json` `autoConformReferences: false`). Without it Flow no longer transcodes or scales sources, so our sources must be **H.264 MP4** (24 fps, N = s×24+1, yuv420p bt709, `libx264 -preset slow -crf 12..16`, well under ~200 MB: Flow's own inputs to BytePlus topped out at ~195 MB).
- State: **testing, not a rule yet.** Artem: «треба спробувати чи не відхилить і почекати на апдейт».
- Test snippet: `MOJA_MA_GROCERIES_groc0140_maka_v3_h264test` (node `MG140_maka_v3_h264_draft`, source `groc0140\source\MG140_bernard_4k_v1_h264_24fps_97fr.mp4`, 19 MB).
- Branches get the H.264 rule only after the test passes and Bartek's Flow update is in.
- 12-18 Artem: «потім будемо тестувати, спочатку апдейт». The H.264 test snippet waits; run it only after Bartek's Flow update.
- 12-18 Artem: after the update, first send a **ProRes** source with auto-conform off. Only if BytePlus rejects it, make H.264 MP4 sources. Bartek is not asked.
- **Plan (Artem 12-18):** after the Flow update, the FIRST generation is the draft test.
  - groc0140 maka v3, ProRes source first (H.264 test snippet as fallback): draft → finalize to 4K.
  - Measure with `lapl_compare.py` against the camera plate `source\groc0140.mov` (old: draft 10 %, finalize 21 %, direct 4K 33 %).
  - If the finalized draft is about as sharp as direct 4K, tell ALL branches that they may work through drafts again (draft to pick, then finalize). Otherwise keep separate 4K nodes.
- **Test material ready (12-18, Artem: «робити тест одразу з плейту»).**
  - The test runs on the CAMERA PLATE itself, not the Bernard take, so the result compares directly with the plate.
  - Sources: `groc0140\source\groc0140_plate_prores_24fps_f010_97fr.mov` (ProRes, 339 MB) and `..._plate_h264_24fps_f010_97fr.mp4` (H.264 CRF14, 21 MB).
  - Snippets: `MOJA_MA_GROCERIES_groc0140_platetest_prores` (ProRes, run first) and `..._platetest_h264` (fallback).
  - Each snippet has two nodes: `MG140_platetest_*_draft` (then Finalize Draft) and `MG140_platetest_*_4k`. Measure both against the plate.
  - The old `maka_v3_h264test` snippet was removed.

- **12-18 afternoon, Artem: the test runs on a real shot, home0200** (MOJA MA HOME CARE, man → Mikołaj Mongiało). The groc0140 platetest snippets are not the first test any more.
  - Source: ProRes cut from the camera plate. Generate the draft first, then finalize it to 4K.
  - If BytePlus rejects the ProRes, use the MP4 H.264 cut instead.
  - The home0200 branch reports the take path; 2027 measures the finalized take against the plate.
  - Only home0200 does this test. The other shots keep the current rules until the result is in. Artem: «затестуємо на хоум 200».
- **Draft test result, home0200 (12-18 evening).** Mannequin pass, plate source ProRes HQ 24 fps f015 97 fr, auto-conform OFF.
  - Flow still sent the source to BytePlus as H.264 4K (195 MB).
  - Draft MH200_aktor_manekin_draft_v1: 480p, job 2bdffab8. Finalized to 4K as job dcc011fd → `home0200\genai\MH200_aktor_manekin_final4k_v1.mov`.
  - lapl_compare against the source, frames 10-90:
    | take | full frame | centre |
    |---|---|---|
    | draft | 15 % | 29 % |
    | finalized | 46 % | 58 % |
  - The old groc0140 numbers were: finalize 21/35, direct 4K 33/47. The finalize is no longer soft, so Bartek's auto-conform fix works.
  - There is no direct 4K of the same pass to compare against. It's Artem's call whether branches switch back to draft → finalize.
- **DECIDED 12-18 evening, Artem «Так, повертаємо».** Draft → finalize is the normal route again for all branches. Snippets get a 480p Draft node, Artem finalizes the chosen draft to 4K, and a direct 4K node only on request. Sources: ProRes plate cut, MP4 only as fallback. HOME CARE was told live. Sleeping branches get it via digest G3.
- home0200 pass 2 (12-18 evening) is the 2nd generation of the chain: its source is the pass-1 finalized 4K. Measured against the plate:

  | Take | Full | Centre |
  |---|---|---|
  | pass-2 draft | 14 % | 27 % |
  | pass-2 finalized | 36 % | 51 % |
  | pass 1 finalized | 46 % | 58 % |

  Each chain step costs about 10 points of full-frame sharpness. The finalized pass 2 is still above the old direct 4K (33/47).
- **Sharpness check of all 12-18 takes, against the ProRes plate cuts** (frames 10-90, full frame / centre):
  - home0170 MH170_aktorka_manekin:

    | Take | Full | Centre |
    |---|---|---|
    | direct 4K v1 (13:21, before the rule) | 21 % | 15 % |
    | draft v2 | 11 % | 12 % |
    | **finalize of draft v2 (job 2c0c62cd)** | **53 %** | **56 %** |

    This is the best result so far; direct 4K was clearly softer than finalize.
  - home0200 direct draft: 15 % / 31 %.
  - Flow's own input-0 (the H.264 it sends to BytePlus) measures 162 % of our ProRes, so the encode adds grain and edges. Always measure against our ProRes cut, never against input-0.
