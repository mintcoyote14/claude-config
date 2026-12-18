# Seedance tests: frame stutter, draft vs 4K sharpness (Biedronka 2027, 2026-12-17/18)

Test reports from the main session "2027". Scripts are in `scripts/` next to this file (originals: `D:\Biedr\_tools\`, colleague copy `X:\_users\ArtemP\scripts\`).

## 1. Frame stutter in Seedance takes (2026-12-17)

**Why:** Piotr and the director Alan asked for no visible frame stutter in AI takes.

**Tool:** `scripts/take_stutter_check.py`, run with uv (numpy + OpenCV + ffmpeg).
- Usage: `uv run --quiet --script take_stutter_check.py TAKE [--ref SOURCE_24fps] [--out DIR]`.
- It measures frame-to-frame mean absolute difference (MAD) and Farneback optical-flow magnitude at 480 px.
- Flags:
  - DUP: a repeated frame.
  - FREEZE: motion drops below 0.35× the local median.
  - JUMP: motion above 1.7× the local median.
  - STUTTER: a hold followed by a catch-up within 2 frames.
  - PERIODIC: flags at even spacing.
- `--ref` compares the take's motion with the 24 fps source, so motion already in the plate is not flagged.
- Frame numbers are 0-based. Exit 1 = something to look at.
- Synthetic check: a duplicate + catch-up every 12 frames was caught as 8 DUP + 7 STUTTER. Slow tails no longer count as DUP (fix 12-17).

**Findings:**
- Full-AI image-to-video takes (FISH piekarnik v12, v16, v17_4k, v18, v19, v20) have a one-frame motion JUMP (about 2× the step) exactly every 24 frames, i.e. at every full second (24/48/72; 36/60/84 in v12). v15 was heavily choppy: freezes and jumps every 2–5 frames.
- Edit takes on plates (home0210 `MH210_ultra_vid_4k_v11`, home0220/0230 takes, `MG3_bg_vid_4k_v1`) were clean.
- WIECEJ CHARCUTERIE `_out` takes (colleague's) had two problems:
  - DUP exactly every 25 frames: a 24 fps take dropped into a 25 fps comp without a conform.
  - Seedance hitches every ~19–21 frames.
  - char0120 also drifted up to +5 frames, because the source was sent to Flow at 25 fps and Flow retimed it to 24.

**BytePlus AI MediaKit Video Smoothness Enhancement** (docs: https://docs.byteplus.com/en/docs/byteplus-vod/ai-mediakit-video-smoothness-enhancement):
- Async API `POST /api/v1/tools/enhance-video-smoothness`.
- Detects and repairs periodic stutter (inserts optical-flow frames) and duplicate frames (drops them).
- `align_source_fps` keeps the frame count by dropping low-variation frames.
- Input up to 4K; repair works on clips up to 35 s.
- Price: detection 0.03 USD/min, repair 0.30 USD/min.
- It changes or retimes frames, so it is never used on edit passes over plates (1:1 mapping). It is an option only for full-AI shots, through Bartek.

**Fix without generation (CHARCUTERIE "B1", 12-17):** re-time the colleague's take onto the plate with optical-flow (Pixel Motion) in-betweens and smooth time remapping.

| Shot | Drift IN / mid / OUT (frames) | Stutter in the edit | Sharpness | Notes |
|---|---|---|---|---|
| char0120 | from −0.4 / +3.3 / +4.1 to 0.02 / 0.01 / 0.42 | DUP/FREEZE 0; one JUMP at fr 12, outside the edit | about −20 % | faint double contour on fr 30 |
| char0130 | in sync | old `_out` 4 DUP + 6 JUMP → 0 | in-betweens 86–104 % of their neighbours | torn edge on fr 53 fixed with Frame Mix on 52–53 |
| char0150 | — | — | — | later replaced by a new conformed 4K generation `CHARC_0150_4k_v1` (stutter clean in 45–98) |

## 2. Draft → finalize vs direct 4K: sharpness (2026-12-18)

**Question from the team:** finalized drafts look soft; is it Orkan Flow or ByteDance?

**Tool:** `scripts/lapl_compare.py`.
- Variance of the Laplacian (OpenCV), averaged over the given frames, with every frame resized to 3840×2160.
- Measured on the whole frame and on the centre half.
- Usage: `uv run --quiet --script lapl_compare.py REF TAKE1 TAKE2 ... --frames 10,20,...,90`.

**Material:** groc0140 (MOJA MA GROCERIES), flour pass.
- Seedance 2.5 Edit Video: `omni_reference_task_type: edit`, model `dreamina-seedance-2-5-260628`.
- Video 1 = the previous Bernard 4K take (24 fps, 97 fr), plus 3 image refs, the same prompt everywhere.
- Flow jobs:

| Flow job | What | Id |
|---|---|---|
| `MG140_maka_v3_draft` | draft 480p | draft task `cgt-20261218021250-wmff3` |
| Finalize Draft | 4K finalize of that draft | job `8c7ee214` |
| `MG140_maka_4k_v3` | direct 4K, two runs | jobs `94251465`, `01554177` |

- Magnific: the same inputs (source MD5 = Flow input), refs and prompt on board AP 02, node `MG140_maka_mag_v3_4k`.

**Reference = the camera plate** `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\MOJA_MA_GROCERIES\groc0140\source\groc0140.mov` (ProRes from Resolve), cut from frame 10, 24 fps, 97 fr. Frames 10–90 in steps of 10.

| File | Full frame | Centre |
|---|---|---|
| plate (camera) | 100 % | 100 % |
| Artem's AE comp with effects (source render) | 116 % | 140 % |
| input: Bernard 4K take | 38 % | 57 % |
| Flow, direct 4K | 33 % | 47 % |
| Magnific, direct 4K | 27 % | 41 % |
| Flow, draft finalized to 4K | 21 % | 35 % |
| Flow, draft 480p | 10 % | 24 % |

**Same take?**
- Finalized vs its own draft, downscaled to 480p: correlation 0.99 and a mean difference of about 6 levels. It is the same take.
- Draft vs direct 4K: correlation 0.78–0.92 and a difference of 13–25 levels. The 4K is a new generation.
- The finalized file comes out 3840×2158.

**Conclusions:**
- Orkan does not degrade generations: direct 4K in Flow is not softer than on Magnific (33 % vs 27 %).
- The finalized draft keeps the draft's motion but is about a third softer than direct 4K. That comes from BytePlus' draft → finalize path: Flow only sends the draft task id, and Bartek confirms Orkan does not touch the files.
- Most sharpness is already lost in the first generation (the input take is at 38 %). Every chained pass costs more.
- In compo the sharpness can be brought back: the AE comp with effects measured 116 % of the plate.
- Magnific has Draft for Seedance 2.5 only in Video Generator (1080p/720p/480p/Draft/4K). Video Modify (edit) offers only 480p/720p/1080p/4K, so the finalize of an edit draft cannot be compared there. The board turns an unknown "Draft" value into 480p on run.

**Earlier data point (2026-12-09, DAIRY 1080p):** plate 100 %, direct 1080p pass 73 %, chained 1080p 66 %, finalized draft 42 %.

**Pitfall:** use the camera plate as the reference. An AE render or `*_src4K_*` source with effects measures above the plate and skews every percentage.

## 3. CORRECTION 2026-12-18 12:23: the soft finalize IS Orkan Flow (Bartek)

Bartek found the cause in Flow's **autoconform**.
- The input plate is scaled to the edit's target resolution: an edit at 720p gets a 720p input, 1080p gets 1080p.
- A draft is a special case: it generates at 480p but its final resolution is 4K, so the plate must NOT be scaled.
- Flow scaled the 4K plate down to 480p anyway. The model only ever saw 480p, and the finalize to 4K had no detail to work from (21 % vs 33 % for direct 4K).
- This matches the 12-09 observation: draft job `ca4db764` sent its 1080p source as 854x480.
- Bartek is shipping a Flow update.
- So the conclusion in section 2 holds only for direct 4K (Orkan = fine, 33 % vs Magnific 27 %). The finalize path was broken by Orkan's autoconform, not by BytePlus.
- **To do:** after the update, repeat the same test (same input, refs, prompt, `lapl_compare.py` vs the camera plate) and check whether the finalized draft gets close to direct 4K.
