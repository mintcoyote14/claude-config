# ai-video-edit: old full text and test log (until 2026-12-31)

History only; branches do not read this. Current rules: ../SKILL.md.


# AI video edit pipeline (AE → 24 fps → Seedance edit in Flow or Magnific → AE)

Artem's approved pipeline for editing shot footage with AI (confirmed 2026-12-01, same rule as Marcin's team note: conform the plate to 24 fps, generate, set the AI clip to 25 fps in AE → 1:1 with the original). Talk to Artem in Ukrainian; UI, names and comments in English, folders in Latin letters without Polish diacritics.

## Two routes — prefer Orkan Flow

| | **A. Orkan Flow (preferred)** | B. Magnific Spaces (alternative) |
|---|---|---|
| Model | `seedance-2-5-reference`, Edit mode (BytePlus) | `video-modify-seedance2.5` |
| How Claude delivers | snippet JSON → board *Claude nodes* → Artem copies to clipboard → Ctrl+V in Flow | Claude builds nodes on the Magnific board via MCP |
| People in the video | plain local files; Flow handles the BytePlus real-person check itself (since 0.1.16; asset nodes are gone in 0.1.19) | accepted as is |
| Input conforming | Flow 0.1.19 conforms video edit inputs itself: shots under 4 s (frame hold), other aspect ratios (padding), video above BytePlus limits (transcode), any fps → 24 losslessly. We still cut 24 fps 1920x1080 ourselves so the take maps 1:1 onto the AE comp | — |
| Who presses Generate | Artem in Flow | Claude after Artem's "запускай" |

Use Magnific only when Artem asks for it or Flow is not available.

## 0. Where things live

| What | Path |
|---|---|
| AE project for cutting and checking | **Ask Artem which project to work in** before touching AE (it changes per job; e.g. the 2026-12-01 tests used `X:\BiedronkaAITest_231450\vfx\shots\ai_video_edit\compo\ai_video_edit_v001.aep`) |
| Camera originals (ProResLT, 25 fps, clean, no burned TC) | `X:\BiedronkaMojaMaWiecej2027_233050\offline\ProResLT\<shoot date>\<clip>.mov` |
| Offline | **Put nothing into `offline\` for now** (Artem, 2026-12-01) — it only holds the camera originals and the editors' own folders. Older `offline\<TASK>_DO_AI\` folders: don't touch unless told |
| Work folder (24 fps cuts, refs, takes) | `X:\BiedronkaAITest_231450\vfx\shots\ai_video_edit\source\<TASK>_<clip>\`: the 24 fps cut and takes in the root, refs in `ref\` (e.g. `source\KAT_KAMERY_A006C004\`) |
| Finished tests | when Artem says so, **copy** the cut + take to `X:\BiedronkaMojaMaWiecej2027_233050\output\<YYYYMMDD>\zmiana_ujec_testy\<TASK>_DO_AI\` (`src\`, `ai\`, MD5) and comparison mp4s there; if a file moves, relink the AE footage and snippet paths and save first; delete only on his word, file by file with literal paths, `rmdir` empty folders. A busy file: `app.purge(PurgeTarget.ALL_CACHES)` in AE releases it |
| Working files (refs, extra cuts, tests) | the shot's/project's `source` folder, e.g. `X:\BiedronkaAITest_231450\vfx\shots\ai_video_edit\source\<TASK>_<clip>\` (`ref\` inside) |
| Downloads (takes, web refs) | into the shot's or project's `genai` folder, or the work folder in `source` (MD5 check) |
| Flow (route A) | snippets in `D:\Biedr\_tools\snippets\` (since 2026-12-14; the X: `_tools` copy is read-only for Claude), board `localhost:8766`, Flow doc `X:\BiedronkaMojaMaWiecej2027_233050\production\PROJEKT_ORKAN\GRUDZIEN\AP_002.ofl` since 2026-12-14 (AP_001 before; read only). Details: skill `orkan-flow` |
| Magnific board (route B) | **Ask Artem which board (Space) to work on** (e.g. the 2026-12-01 tests used **ai edit video** `a359be2a-b448-4351-94b2-6424b5db0c1f`, project folder `cad5c083-c861-4526-b572-b01c01897597`); upload into that board's project folder |
| ffmpeg / ffprobe | `C:\Program Files\FFmpeg\bin\` (not on PATH; in bash `"/c/Program Files/FFmpeg/bin/ffmpeg.exe"`) |

Drive X: is the company server: never overwrite or delete anything you did not just create, check before writing (`[ -e "$out" ] && exit`), MD5/size check after copies.

## 1. AE: pick the section

- First ask Artem which AE project to use (don't assume the last one), then check with `ae_project_info` **before every change** that exactly that file is open — Artem switches projects (on 2026-12-01 a comp landed in the open XMAS W50 work project by mistake and had to be undone). If the wrong project is open, don't close it (it may hold unsaved work): ask him to open the right one. In `eval.run` code guard with `if (app.project.file.name != '<expected>.aep') throw …`.
- Project structure (Artem, 2026-12-02): `_MASTER\01_BAZOWE` = working comps, one per clip, original + AI takes stacked, named `BAZA_<clip>_<what changes>` (e.g. `BAZA_A004C020_osoba_kat_otoczenie`, `BAZA_A008C005_zmiana_produktu_pizza`); `_MASTER\02_DEMO_MP4` = presentation comps for the demo mp4, named `DEMO_<clip>_<what changes>`: the original section (121 fr = 4.84 s) followed by one 4.84 s segment per change (person → camera angle → environment / product), label text layers copied from an earlier demo (Futura Medium 40, white, drop shadow, pos 190,1030, Polish: ORYGINAŁ / AI zmiana osoby / AI zmiana kąta kamery / AI zmiana otoczenia), labels left OFF as in Artem's earlier demos; `FOOTAGE\ORIGINAL` = camera originals and editors' transfers; `FOOTAGE\AI` = AI takes. No per-task folders.
- Status by comp label colour + comment: **Green (label 9) `DONE`**, **Yellow (label 2) `IN PROGRESS`**. Set it when a test starts and when it is finished.
- Only OUR tests go into this project (made here: Flow jobs on this PC / our snippets). Tests by other people in `output\...\zmiana_ujec_testy` (e.g. Jędrzej's CHLEBEK, OWOCE A001C030, POSTAC A005C019 / B001C011) are not imported. If someone renames a take in output, relink it (`item.replace`, conform 25 again).
- Comp: 1920x1080, **25 fps, full length of the camera clip**, original layer from 0.
- The section: Artem either gives it in seconds ("from 7 to 12") or marks it himself as the comp's **work area** — then read `workAreaStart` / `workAreaDuration` and don't change his work area.
- Mark the AI part with comp markers `AI IN (src 24fps frame 0)` and `AI OUT (N frames)` (OUT on the last frame: `start + (N-1)/25`); set the work area to it only if Artem hasn't set his own.
- Look at the clip (contact sheet every 25 frames) before writing the prompt.

## 2. Cut the 24 fps source

Seedance edit source: **1920x1080, 24 fps, frames = seconds × 24 + 1** (4 s = 97, 5 s = 121, 6 s = 145), minimum 4 s. If Artem's section is not one of these lengths, take the next valid length from his In (the extra frames are a tail handle) and say so. The conform is **frame for frame** (no frame dropping or blending): source frame S at 25 fps becomes frame 0. So N frames cover `N/25` s of the edit (121 frames from 7:00 = 7:00–11:20, not to 12:00) — say so in the report.

```bash
FF="/c/Program Files/FFmpeg/bin/ffmpeg.exe"
"$FF" -v error -i "<clip>.mov" -map 0:v:0 -an -map_metadata -1 \
  -vf "trim=start_frame=<S>,setpts=N/24/TB" -r 24 -frames:v <N> \
  -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart \
  "X:/BiedronkaAITest_231450/vfx/shots/ai_video_edit/source/<TASK>_<clip>/<clip>_<task>_src_24fps_<in>-<out>s.mp4"
```

Verify with `ffprobe -count_frames` (24/1, nb_read_frames = N) and a contact sheet of the cut.

**Flow auto-conform OFF (since 2026-12-18).**
- Artem switched off Flow's «auto-conform references». It scaled a 4K source down to 480p for drafts, so finalized drafts came out soft (Bartek: Flow bug, update coming). Flow now sends our file as is.
- Sources must be ready as made: 24 fps, N = s×24+1 frames, plate resolution (4K stays 3840x2160).
- Keep ProRes. If BytePlus rejects it, remake as H.264 MP4: `libx264 -preset slow -crf 14 -pix_fmt yuv420p`, bt709, under ~190 MB.
- Flow still converts a ProRes source to H.264 for BytePlus by itself (home0200: 195 MB). Keep handing it ProRes anyway.
- **Draft → finalize is the normal route again (Artem, 2026-12-18 evening).**
  - Snippets get a 480p Draft node, batchCount 1. Artem picks a draft and finalizes it to 4K in Flow.
  - Add a direct 4K node only when he asks for one.
  - Test on home0200 (mannequin pass, ProRes plate source), measured with `lapl_compare.py` against the plate cut:

    | Take | Full frame | Centre |
    |---|---|---|
    | Finalized 4K | 46 % | 58 % |
    | Draft | 15 % | 29 % |
    | Old finalize (pre-fix) | 21 % | 35 % |
    | Old direct 4K | 33 % | 47 % |

  - The groc0140 platetest snippets were not needed.

## 3. Refs

Pick the **most accurate, highest-quality** refs, chosen **for the shot**:
- Products: show the pack from the angles it is seen in that shot (side label for cups facing a low camera, lid from above if lids are in frame, the face the hand turns towards camera). The real current pack design beats a generated image; a sharp large file beats a small screenshot. Sources: a photo Artem pastes, WIZKI_PNG_PSD, client packshots, approved genai packshots. See `D:\Claude\Orka\biedronka-reference-library.md`.
- **Few refs, matched to the video** — a few (2–3) are enough; more only dilutes. People (actor → test model): e.g. one smiling front, one three-quarter, one side/hair, picked to match the expressions and angles in the shot; skip photos of a different hair look.
- Size: Flow image refs 300–6000 px and aspect 0.4–2.5 (make 3000 px JPEG copies of big photos, pad thin packs); Magnific ≥300 px.
- Copy refs into the working `source\<TASK>_<clip>\ref\` (MD5 check), never into offline; originals untouched.

## 4A. Orkan Flow (preferred)

1. Every snippet carries `"page": "video edit"` (the Flow page for AI edits). Without it the board places the nodes right of the page that was active at Flow's last save (packshots, x≈55 000) — on 2026-12-02 ZMIANA landed far right. Also ask Artem to Ctrl+S in Flow before copying.
1. Write `_tools\snippets\<TASK>_<clip>_edit_vN.json` (format in skill `orkan-flow`, `references/snippet-and-presets.md`): `ref` nodes for the 24 fps source and the image refs (prefix names per round, e.g. `DY1_…`), one `gen` node `<TASK>_<clip>_edit_gen`, preset `seedance-2-5-reference`, params `{"referenceTaskType": "edit", "resolution": "1080p", "generateAudio": false, "videoOutputFormat": "mov", "batchCount": 1}`, refs `[{"name": "<src>", "port": "source-video"}, "<img1>", …]`. `note` says where the take goes in AE.
2. Prompt (rewritten 2026-12-23 after the official Seedance 2.5 guide, Artem: «Переписуй»): `EDIT Video 1: change A to B. Leave everything else in Video 1 unchanged.`, `REFERENCES` (Video 1 = the sole editing master; Image n = its role in one line, with an exclusion when something else in it could leak in; what a reference shows is not described again), `CHANGE` (A becomes B, positive words, time in whole seconds; for a swap of a person or a pack the takeover line: the new one takes over every appearance, movement, occlusion and exit of the original), `FRAMING`, `KEEP AS IN VIDEO 1` (a concrete list of what must stay, ends with "one continuous shot"). No `STYLE` and no generic `AVOID` block (one or two bans of a failure seen in the last take are fine inside CHANGE or KEEP); at most 300 words (`snippet_new.py --check <file>`). The skeleton and how to fill it: `D:\Biedr\_tools\cards\shot_gen.md`. Before 12-23 the format was `WHAT CHANGES / WHAT STAYS EXACTLY THE SAME / FRAMING / STYLE / AVOID`; old snippets still look like that.
   **FRAMING block in EVERY edit prompt (Artem 2026-12-18: «ми поправляємо кадри, не генеруємо нові»).** Same field of view, image size, positions and camera path as Video 1 in every frame; no zoom in, crop, reframing, re-centering on the person or stabilisation; black side bars stay pure black at the same width; where the person is small/far in Video 1 they stay small/far. Since 2026-12-23 the block is written in positive words only (the skeleton in `shot_gen.md`), without the AVOID line. Without it home0170 pass 1 (MH170_aktorka_manekin_4k_v1) came out zoomed ~1.8x on the woman with the bars gone.
   **One person per pass (2026-12-07):** A003C028 v1 and v2 tried to swap two people at once and failed both times (faces only drifted, hair/beard stayed); the single-person Darya swap (A009C013) worked first try. Swap one person, approve, then the next person on that take. Clothes: Biedronka 2027 swaps the outfit too, from the actor's AKTORZY fitting photos (Artem picks the outfit); use 4 refs from that one outfit: face close, front head+shoulders, full body, profile.
   **Actor swap (2026-12-07, A003C028 v1 failed):** never describe the ORIGINAL people's faces/hair/beard in the prompt, not even in AVOID ("no dark ponytail", "no full beard") — Seedance edit kept exactly those (her dark hair, his beard; faces only drifted). Name the new identity first and positively (face + hair from Images n-m, "keep nothing of the original faces or hair"), keep the shot description to the action only.
   **Flow pads edit sources to whole seconds** (0.1.19 build 2026-12-07: 169 fr → 8 s, hold of the last frame; the take had 185 fr). The take still maps 1:1 from frame 0 — use the first N frames.
3. Validate (all ref files exist, `flow_clip.build` runs, ports: one `source-video` + `references`) and check the board lists it (`GET localhost:8766/api/snippets`).
4. Report to Artem: source file and the edit range it covers, refs, node names, what the prompt changes. He copies the snippet from the board, pastes it into Flow and generates.
5. Take the result — see "Taking a take from Flow" below.

### Assets in Flow: history only (gone since 0.1.16 / 0.1.19)

> **Flow 0.1.19 (2026-12-07): the `asset` node kind no longer exists** (node kinds: text, image, video, generate-image, generate-video, finalize-draft); old library items open as image/video nodes. `flow_clip.py` ignores the `"asset"` key and always builds image/video nodes from the local `path` (a ref without `path` is an error). `flow_check.py` now checks Flow's node-kind list. **Since Flow 0.1.16 (2026-12-03) — no manual asset conversion needed (Artem).** Flow recovers from the BytePlus real-person rejection itself (its built-in Seedance cache: on `Input{Image,Video}SensitiveContentDetected.PrivacyInformation` it prepares and resends the rejected reference videos/images). Snippets carry plain local files; don't tell Artem to convert anything. If a job still fails on the privacy filter, report it (the edit board says "tell Claude"). (2026-12-03 `PR_B003C008_puszysty_v1`: 4 runs failed with `InputVideoSensitiveContentDetected` on the local source video, the 5th succeeded with the same local inputs — the recovery can take a few Generate presses.) The notes below are the history before 0.1.16.

- BytePlus rejects any **local** input that shows a real person: video → `InputVideoSensitiveContentDetected.PrivacyInformation`, photo → `InputImageSensitiveContentDetected.PrivacyInformation` ("may contain real person"). This covers the source video and every photo of a person (actor, test model, a generated image with someone in the background). Product-only images can stay local.
- The fix is a Flow **asset** (BytePlus asset library, registered with moderation skipped). **Artem converts the nodes to assets himself** in Flow; Claude cannot register assets and never edits the `.ofl`. Always list in the report which nodes he must convert.
- Claude can see the assets: `%APPDATA%\orkan-flow\asset-library\<account>\library.json` (read only; account `studio`). Each entry: `referenceName` (= node name it was made from), `mediaKind`, `providerAssetId`, `status` (`Ready` = usable), size/duration. `operations` = registrations still running. Check there that everything needed is `Ready` before telling Artem to generate.
- **First time → local node, Artem converts it by hand; asset already exists → use the ready asset.** In the snippet give each ref that may have an asset an `"asset"` key: `{"type": "ref", "name": "DY2_src", "path": "X:\\...\\src.mp4", "asset": "DY1_A009C013_src"}` — `flow_clip.build` puts in the Ready asset (matched by `referenceName` or `providerAssetId`, newest wins) and falls back to the local file if there is none yet. `{"type": "asset", "name": …, "asset": …}` without a path requires the asset. Look up names in `library.json` first; in the report say which nodes come in as assets and which Artem still has to convert.
- In a Flow document an asset node is `data.kind: "asset"` with `data.libraryRef` (the library entry without `status`), wired with `sourceHandle: "asset"` — `flow_clip.py` builds exactly that (since 2026-12-01).
- In a job record, inputs with `kind: "byteplus"` + `libraryRef` are assets; `kind: "local"` are plain files (→ the failure above if they show a person).

### Taking a take from Flow

1. Find the job: `%APPDATA%\orkan-flow\jobs\*\job.json` where `sourceName` = the gen node name (`grep -l '<TASK>_<clip>' */job.json`), newest `createdAt`, `state: succeeded` (`failed` → read `error`; `submission_unknown` = provider 502, ask Artem to retry). Check `inputs` (assets vs local) and tell Artem if he generated from another node than the latest version (e.g. the v1 node instead of v2).
2. File: `outputs[].path` = `jobs\<id>\output-N.mov` (a copy also sits in the doc's `TEMP` folder, `outputs[].tempPath`). HEVC 10-bit 4:4:4, 24 fps — check with `ffprobe -count_frames` that it has N frames.
3. Copy (never move — the job folder is Flow's) with MD5 check into the work folder `source\<TASK>_<clip>\` (or the shot's `genai`) as `<gen node name>.mov` (Artem 2026-12-07: names in AE = names in Flow, so the source is obvious; the AE footage item and its layer get the same gen node name, no suffixes; never overwrite). Import that copy into AE (section 5). Look at the take only to check it imported, not to judge it.

## 4B. Magnific (alternative)

0. Ask Artem which board to use (don't assume the last one); take its `projectReference` from `spaces_get_nodes` / `spaces_state` as the upload folder.
1. Upload: `creations_request_upload` → `curl -X PUT -H "Content-Type: <mime>" --data-binary @file "<proxyUploadUrl>"` → `creations_finalize_upload` **one file per call** (batch finalize errored), `folderReference` = the board's project folder.
2. Nodes on the chosen board (below the previous task): panel `<TASK> · <clip> inputs` with `creation` nodes (source clip, refs); `video-modify` node named `<clip> <Product> edit` with `data.model: "video-modify-seedance2.5"` (not `slug`, it is ignored) and `data.resolution: "1080p"`; a `list` `<clip> <Product> takes · list` (itemType video, accumulate) to its right.
3. Wire: source `video-output` → gen `video`; refs `output` → gen `references`; gen `video` → list `videos`.
4. Prompt in `data.prompt` with mentions `@[<nodeId>:<label>:<port>]` (ids exactly as `spaces_create_node` / `spaces_get_nodes` returned — never type them from memory). Same structure as 4A in prose.
5. **Report to Artem before generating** and wait for "запускай". Then `spaces_run` (`downstream`, from the gen node). **1 take.** Do not look at the result unless asked; no credit talk.
6. Take: `creations_get` on the list item's creation → download the `type: original` URL (HEVC 10-bit 4:4:4 MOV, 24 fps, N frames) into `genai`/`source` as `<clip>_<task>_<product>_v001.mov`; check size against metadata and ffprobe frame count.

## 4C. Product with a different silhouette: prep the plate first

Seedance **edit keeps the silhouette of every object in the source video**. A swap to a pack of another shape (low wide Fruvita tub → tall Delikate puszysty cup) works on the shelf, but the pack **in the hand** morphs back to the source shape, and no prompt fixes it (2026-12-04: v1 and v2 of `PR_B003C008_puszysty` were nearly frame-identical in the hand, v2 had a full shape-lock prompt). Fix:
1. In AE (comp `_MASTER\03_PREP\PREP_<clip>_<product>_plate`, 24 fps, N frames, the 24 fps cut as the bottom layer) paste a cut-out of the new pack (alpha PNG in `ref\…_alpha.png`; a white-background wizka can be keyed with a flood fill from the edges) over the held pack. Hand-keyframe position / scale / rotation every 3 frames from contact sheets with a coordinate grid; anchor at the pack's bottom centre, width ≈ the old pack's width. Fade in where she grabs it, out where it leaves the frame; motion blur on; Gaussian blur where the pack is near the lens.
2. Queue the comp to `source\<TASK>_<clip>\<cut>_prep_<product>_v001.mp4` (H.264 40 Mbps) and render it yourself (`render.start`; Artem allowed it for these prep plates, 2026-12-04). Check frame count (N, 24 fps).
3. Use that plate as `source-video`. The prompt says the held pack is already the new product but a rough paste-in (flat, floating, fingers hidden) and asks to make it a solid object in her hand, keeping its size, proportions and path exactly.

**Result 2026-12-04 (`PR_B003C008_puszysty_v3`): did not work.** The silhouette stayed tall, but Seedance edit kept the paste-in almost pixel for pixel (flat sticker, floating above the fingers, fingers not re-drawn), and the shelf cups grew taller and hid her hand. Seedance edit is too faithful to the source to integrate a rough comp. Next to try: a model that re-renders more freely — Kling 4.0 or Gemini Omni (product reference) via Magnific Modify video, on the original 24 fps cut.

**Width/offset check = our own scripts (Artem 2026-12-15 evening: «відключай той скрипт Бартека по перевірці шотів, наш метод був краще»).** Measure every take before it goes into AE with `D:\Biedr\_tmp\plates4k\take_xscale_fit_4k.py <24fps source> <take>` (4K; `take_xscale_fit.py` for 1080p; uv, numpy + opencv, ORB matches, linear fit source_x = f(take_x)); if sx differs from 1 by more than ~0.3 %, layer scale = [base*sx, base*sy], check one frame in Difference. Do not run Seedance_fix v4 any more (neither --spatial nor --exact) unless Artem asks. History below.

*Off since 2026-12-15 evening:* Seedance_fix v4 (Bartosz Dz.; Bartek recommended it for the X squeeze, 2026-12-15). Current copy: `X:\3d_storage\AI_scripts\Seedance_fix_v4\` (`seedance_dopasuj.bat` GUI, `seedance_align.py`; the old `Seedance_fix` folder is gone). Was run on every take, output to `D:\Biedr\_tmp\seedance_fix\`:
`uv run --quiet --with numpy --with opencv-python-headless python -I X:\3d_storage\AI_scripts\Seedance_fix_v4\seedance_align.py <24fps source> <take> --order orig-api --spatial --audio none --ffmpeg/--ffprobe "C:\Program Files\FFmpeg\bin\ff*.exe" -o D:\Biedr\_tmp\seedance_fix\<take>_spatial.mp4`
It prints `skala X sx, Y sy; przesuniecie X tx, Y ty` (take = s·orig + t, SIFT on ~33 frames, ~30 s for 4K 97 fr). In AE keep the HEVC take as the layer (the aligned mp4 is H.264 8-bit 4:2:0 with redrawn bars: only for checking) and set, with anchor at comp centre (cx, cy): scale = [base/sx, base/sy], position = [(cx − tx)/sx, (cy − ty)/sy]. Test 12-15 on WD60_anna_manekin_4k_v1: sx 0.9799 (→ X 102.05 %), our take_xscale_fit_4k gave 1.0211, aligned output re-measured sx 1.0005. It skips the frame analysis when take and source sizes differ (finalized drafts come out 3840x2158): then measure with take_xscale_fit_4k.py. v4 also has `--exact` (per-frame optical flow + tone, `--composite` writes original + changed areas and a change mask, `--diff-preview`). Tested 12-15 on the same take (~4 min for 4K 97 fr, all outputs H.264 8-bit 4:2:0 3840x2160): the change mask finds the swapped person well where the change is strong (f20: clean silhouette), but misses parts where the AI changed little (f60: the sweater stayed bright plate-yellow in patches → blotchy composite) and adds stray blobs (shelf door, ceiling). So: mask/composite = quick rough preview or a starting point for an AE mask, not a final matte; keep hand masks in AE.
Earlier note (v1, Bartek/Klaudiusz): re-times an AI take to the original frame by frame (inserts/drops frames where the generation skipped) and, with «wyrównaj kadr», fixes scale/offset (SIFT) and redraws the black bars. Output H.264 CRF16 8-bit next to the take (`_dopasowany_<N>kl.mp4`). Our 24 fps N-frame pipeline is already 1:1: test on `B003C008_AI_serek_puszysty_v002.mov` → 0 duplicates, scale 1.0000, offset 0.07 px. Use it only when a take drifts in time or framing (e.g. Magnific/other models, or a source not cut to N = s×24+1); keep our HEVC take as the master. Its bar detection found a 42 px bottom bar on B003C008 — check that it doesn't black out real picture. To run it without the .bat: `uv run --with numpy --with opencv-python-headless python -I seedance_align.py <orig> <ai> --order orig-api --spatial --audio none --ffmpeg/--ffprobe <Flow's resources\media-tools\ff*.exe> -o <out>`.

## 4C2. Face keeps the plate actor: mannequin route (works, Artem 2026-12-08)

Sometimes a person swap keeps the face of the plate actor. "Replace the face completely" prompts and face-crop passes did not help: they changed hair and clothes but not the face. Break the identity in two edit passes on the whole take:
1. **Mannequin pass:** the source is the current take (it already has the right hair and clothes). The prompt turns her face, ears and neck into a smooth matte white 3D mannequin head with no eyes, brows or skin texture, following the head's position, turns and timing. Everything else stays. Seedance also dropped the hair, and that is fine.
2. **Actor pass:** the source is the FINALIZED mannequin take, never its 480p draft (Artem 2026-12-19: «Тільки finalized»; same for every chained pass). The refs are 3 face photos (front smile, 3/4 smile, 3/4). The prompt gives the mannequin head the actor's face and hair from the refs, keeps the head motion, and puts in AVOID any white or plastic look and a bald head. Artem finalizes it. In AE it goes over the old take, and the old take is switched off.
Example: WIECEJ DAIRY r057 A003C028 Anna, `WD_A003C028_anna_manekin_v1` → `WD_A003C028_anna_zmanekina_v1`. The same idea on a held product (a blank white model of the new pack, then the print) was being tried on `WD_B003C012_puszysty_manekin_v1`.

**More results, 2026-12-10 (FISH fish0080, flat blue frozen pack -> clear Marinero salmon tray held by a girl, fast camera whip):** none of these changed the held pack:
- edit with a product sheet, with the stack of the new packs in the freezer, or with an in-shot Nano Banana frame as a ref: right while the pack lies in the freezer, but it turns back into the plate pack once lifted;
- edit on a static ×1.1 crop around the hands, where the pack fills much more of the frame: no help;
- edit on only the part after the whip (pack already in her hands), with the official BytePlus pattern «Editing task: Replace the X in Video 1 with the Y from Image 1»: not replaced at all;
- REFERENCE mode (`referenceTaskType: "reference"`, plate part as `references` video + Nano Banana first/last frames with the new pack + pack wizka + sheet): the take came back almost identical to the plate, the first frame was not even Image 1. With a live-action plate as the video ref, Seedance copies the plate.
So with a plate in the inputs, Seedance will not change a held object's silhouette. What is left: i2v from approved first/last frames without the plate video (motion only from text, so it drifts), or another model (Kling O1 edit, Luma Ray3 Modify with low structure adherence) via Magnific.

**Stutter / duplicate-frame check (2026-12-17; Piotr and the director Alan: no visible frame stutter).** Run on every take before reporting it: `uv run --quiet --script D:\Biedr\_tools\take_stutter_check.py <take> [--ref <24 fps source>] --out D:\Biedr\_tmp\stutter` (default out = %TEMP%\take_stutter, the script is colleague-safe).
- It flags DUP (repeated frame), FREEZE, JUMP (skipped motion phase), STUTTER (hold + catch-up) and PERIODIC (even spacing). It writes csv + png of the motion curve. Frame numbers are 0-based; exit 1 = something to look at.
- Edit passes: use `--ref` so motion already in the plate isn't flagged.
- Full-AI i2v shots: without `--ref`.
- First runs: piekarnik i2v takes jump exactly every 24 frames (each second); the home0210 edit take was clean.
- Report the findings with frame numbers, and never retime the take.
- BytePlus AI MediaKit Video Smoothness Enhancement (detect 0.03 USD/min, repair 0.30 USD/min, up to 35 s and 4K) only for full-AI shots and through Bartek. It inserts or drops frames, so it breaks the 1:1 mapping onto the plate: never for edit passes.

## 4D. Targeted fix of one zone: `scripts/ai_region.py`

`uv run --quiet --script D:\Claude\skills\ai-video-edit\scripts\ai_region.py <cmd> …` (numpy + OpenCV; ffmpeg from env FFMPEG or Flow's media-tools). Never overwrites without `--force`.
- `diff ORIG AI -o diff.mp4 --region x0 y0 x1 y1`: 3 panels (original | AI | change heatmap) at half size, `diff.csv` (per-frame % change, whole frame and zone), `diff_heat.png` (max change over the clip) and frame spans where the zone changes most. Also works take vs take. Read it both ways: red = AI changed it; **blue on an object that should have changed = AI kept the source** (B003C008 v1: the held cup stays blue at f060 while the shelf is red, i.e. Seedance kept the Fruvita silhouette). A small global colour shift shows as an even ~1–6 % everywhere; judge zones relative to each other.
- `crop SRC --box x0 y0 x1 y1 -o crop.mp4`: grows the box to 16:9, upscales to 1920×1080 (lanczos), keeps fps and frame count, writes `crop.json` with the box and the AE scale/position for putting it back. Check a contact sheet: the hand must stay inside the box on every frame (B003C008: 372…1119 cut off the hand at f060–f076, 200 226 1120 744 holds it, ×2.09).
- `uncrop CROP BASE --json crop.json -o out.mp4 [--feather 40]`: scales the crop back and composites it over BASE with a feathered box matte; quick preview only. Round trip tested 2026-12-04: no edge offset, ~1 % re-encode noise. The final comp is in AE: crop layer scale = box_w/1920×100 %, position = box centre (from `crop.json`), a feathered mask, conformed to 25 fps like any take.
**Result 2026-12-04 (`PR_B003C008_puszysty_v4`, Seedance edit on the ×2.09 hand crop of AI v001): no change**, the held cup came back frame-identical to the source. A bigger zone does not help: Seedance edit never changes an object's silhouette. For a new shape use a mode that re-renders (Seedance 2.5 `referenceTaskType: "reference"` with the crop as a motion reference, or Kling 4.0 / Gemini Omni in Magnific) and composite only the hand zone back in AE.
v5 (Seedance reference) also morphed back after the lift. **Kling 4.0 (Magnific Modify video, board «ai edit video», crop + packshot reference) worked**: the held cup stays tall, label text a bit soft/warped. In AE: crop take conformed 25 fps, startTime = AI IN, anchor 960 540, scale 47.917 %, position 660 485, rectangle mask inset 40 px with feather 80, over the AI take the crop was cut from (v001). No visible seam.
Crops go to `source\<TASK>_<clip>\crop\<clip>_crop_<zone>_v001.mp4`. Crop the take whose surroundings you keep (usually the best AI take), so the regenerated zone matches it at the seam.

## 4E. Readable shelf prices -> SUPER CENA tags (works, groc0090 2026-12-17)

Use it when every price label on the shelf rails must become the same SUPER CENA tag. Plain prompting is unstable: the tags come out bright yellow, white, or unchanged. What works is a detector draft, a label mask from it, a prefilled source and a luma matte in AE. Full steps, scripts (`scripts/supercena/`) and the rules are in `references/supercena-price-tags.md`.

## 4F. Several people in one pass: colour roto variant (option, char0150 2026-12-18)

An option for selected multi-person shots with clean roto (Jędrzej's setup); not the default. The mannequin route (4C2) stays the default for faces that stick.
- **Source:** the plate with one flat colour per person (and per area whose content changes, e.g. a fridge wall). Everything not filled stays as the plate. Fill each person fully, hair included: more cover gives a better likeness and fewer of the plate actor's emotions.
- **Prompt:** say the colours are **labels only, never clothes colours**, and that no mask tint may remain. Repeat both in AVOID. Refs: `image 1..N` = the order of the refs, colour roto = `Video 1`. Tie each person to their image and list the outfit item by item.
- **Watch:**
  - A negative in a person's line is not enough: «NO bag» still produced a bag. Phrase it positively («both hands free, hip bare») or run a short edit pass on the take.
  - For colours of small things, say «exactly as in image N» rather than naming a colour (glasses).
  - The AI fills the plate's pillarbox bars, so the take needs an X-scale against the plate.
  - Takes can come out brighter; grade in AE.
- Colour table, the full char0150 v1 prompt and a generic template: `references/colour-roto-multi-person.md`.

## 5. Check in AE

1. Import the take from the work folder into `<TASK>/footage`, **Interpret Footage → Conform to 25 fps** (`mainSource.conformFrameRate = 25`), add as the top layer `AI <what> v001 (25fps)` with `startTime` = AI IN time; its in/out must equal the AI IN/OUT markers. One version per take name; never overwrite.
2. Verify with `ae_render_frame` at a few times inside the range (AE decodes the HEVC fine). Rendering creates an empty `Solids` folder — remove it. Save the project.
3. Artem compares by toggling the AI layer; trimming and the final cut are his.

## 6. OneDrive mirror (Artem reviews at home in AE, since 2026-12-07)

X: stays the master; OneDrive (`D:\OneDrive\OneDrive - OTO FAMILY\BiedronkaMojaMaWiecej2027_233050`) is a 1:1 mirror. Since 2026-12-19 there is no separate sync session: each shot branch syncs its own project, only on Artem's «в дом» / «з дому», per `D:\Biedr\_tools\sync_protocol.md` (`D:\Biedr\_tmp\onedrive_pipeline\odp.ps1 push`). Do not push without his word. Instead, mention which category got new takes or renders. Status: `_pipeline\REPORT.cmd`.

Home edits of files that came from X: go back on sync (`odp.ps1 pull` / `sync`) and overwrite X:. The old X: version is backed up first to `D:\Biedr\_backup_onedrive\<stamp>\`. A file changed on both sides is a conflict that Artem decides.

So an .aep or take on X: may be replaced by its home version. After a sync, reopen the .aep in AE (do not save the old open copy over it). The sync itself relinks a home-saved .aep back to X: footage (`aep_relink.py`). New files made at home come in only through `_pipeline\_approved.txt` + `odp.ps1 promote`. Details: memory `onedrive-mirror-pipeline`.

## Done log

- 2026-11-30 SOKI_DO_AI: TRANSFER_1 4 shots → Riviva orange juice, Magnific (`soki_do_ai_sh01..04_riviva_v001.mov`). Same in Flow without assets failed on the real-person filter.
- 2026-12-01 SEREK_DO_AI: B003C008 7:00–11:20 (121 fr) Fruvita → Delikate serek wiejski, Magnific (`B003C008_serek_delikate_v001.mov`), comp `SEREK_B003C008`.
- 2026-12-01 DARYA_DO_AI: A009C013 2:15–7:10 (121 fr, Artem's work area 2:15–7:03) woman → test model Darya, comp `DARYA_A009C013`. Flow v1 (5 photos) failed: video was an asset, photos weren't. v2 `DARYA_A009C013_edit_v2.json`: 3 photos matched to the shot. First take generated by Artem from the v1 node with all-asset inputs (video + 5 photos) → `A009C013_darya_v001.mov` (Flow job `output-0.mov`, HEVC 10-bit 4:4:4, 121 fr). v2 snippet then rebuilt on the ready DY1_ assets.
- 2026-12-01 KAT_KAMERY_DO_AI: A006C004 6:03–10:23 (121 fr, Artem's work area 6:03–10:18) lower camera angle, snippet `KAT_KAMERY_A006C004_v1.json` with two gens to compare: Edit (`referenceTaskType: edit`, video on `source-video`, keeps timing) and Reference (`referenceTaskType: reference`, video on `references`, `duration "5"`, freer camera). For camera changes Edit may stay close to the original framing — see which wins.
- 2026-12-01: SEREK and DARYA tests moved to `output\20261201\zmiana_ujec_testy\` (offline copies removed, AE + snippets relinked). KAT_KAMERY 24 fps cut moved from offline to `source\KAT_KAMERY_A006C004\`; from now on nothing goes into offline. SOKI_DO_AI (TRANSFER files + 4 takes) moved to `output\20261201\zmiana_ujec_testy\SOKI_DO_AI\`, takes also in `source\SOKI_TRANSFER_1\`; offline cleared of all our tests (`od_AI` and `20261130` are not ours).
- **Camera angle change = a new generation, not an edit.** v1 (Edit and Reference with only the video) stayed almost on the original angle. Approach that matches the CAMERA REPOSITIONING example (`X:\BiedronkaAITest_231450\output\20261117\RE_ai_v001.mp4`, 23–30 s): Seedance 2.5 `reference` mode, `duration "5"`, 16:9; Video 1 = action and timing ONLY ("do not copy its camera"), plus 3–4 stills pulled from the original (ProRes frames, pillarbox cropped: A006C004 picture is 1616×1080 at x=152) for the person, the hero product, the cart, the location; the prompt describes the new camera set-up concretely (height, where it stands, which way it looks, lens, move). Snippet `KAT_KAMERY_A006C004_v2.json`. **Lock left/right:** v2 (camera in front of her, shelf on frame-left) came out MIRRORED — reversed pack text, the other hand. Before writing the new set-up, work out from the original which side of the person the shelf is and which hand takes the product, keep that geometry possible from the new camera, and add a "LEFT AND RIGHT (keep exactly as in Video 1)" block + "avoid a mirrored image / reversed text" (v3: camera behind her over the right shoulder — Artem: the actress must be seen from the FRONT; v4: front, low, the shelf on frame RIGHT = her left, as the original geometry allows). When the camera faces the person, her left is frame right — write both in the prompt. If it still sticks to the old angle: first make a new-angle still (Nano Banana / Change Camera image) and give it as Image 1. Magnific also has a dedicated video Change Camera (`video_camera_angle`: rotate / vertical −30…90 / closeup), not available as a Spaces node.
- 2026-12-01 KAT_KAMERY takes (both modes) in `source\KAT_KAMERY_A006C004\A006C004_katkamery_low_{edit,ref}_v001.mov`, layers EDIT and REFERENCE over the original in `KAT_KAMERY_A006C004` at 6:03.
- 2026-12-01 comparison mp4 for Weronika (director): comp `SOKI_sh03_oryginal_vs_AI` — clean original 97 fr, then the AI take 97 fr at 25 fps — rendered H.264 15 Mbps to `output\20261201\zmiana_ujec_testy\SOKI_sh03_oryginal_vs_AI.mp4`.
- 2026-12-02 ZMIANA_A004C020 (in progress): A004C020 3:15–8:10 (frames 90–210, 121 fr 24 fps), man at the deli/dairy glass-door fridges takes a pink ham pack with his RIGHT hand (fridge on his right = frame left), smiles, puts it in the cart, pushes towards camera. Cut + refs in `source\ZMIANA_A004C020\`. Snippet `ZMIANA_A004C020_v1.json`, three gens: `ZM_A004C020_darya_v1` (edit, man → Darya, DY1 assets), `ZM_A004C020_kat_v1` (reference 5 s, camera inside the fridge looking out), `ZM_A004C020_xmas_v1` (edit, Christmas-decorated store). Comp `MASTER\ZMIANA_A004C020` with AI IN/OUT markers at 3:15 / 8:10.
- 2026-12-02 ZMIANA v2 (`ZMIANA_A004C020_v2.json`, all video/Darya inputs as ready assets): `ZM_A004C020_darya_v2` — Darya also in HER clothes from the photos (white crew-neck tee, black jeans, silver watch; refs DY1 smile / front outfit / side); `ZM_A004C020_nabial_v1` — fridges + product → dairy, he takes a Fruvita Skyr malina-granat bottle (wizka + two person-free catalog crops of the dairy fridges, local). Christmas variant dropped by Artem.
- 2026-12-02 PRODUKT_A008C005 (in progress): A008C005 4:20–9:15 (frames 120–240, 121 fr), top-down freezer chest of Mintaj fish → girl takes a pack, camera rises, shows it to the family by the cart. Swap to Donatello Trattoria pizza (wizki from `vfx\assets\PRODUKTY\WIZKI_PNG_PSD\GUSTOBELLO_DONATELLO`, Peperoni hero + Quattro Formaggi). Snippet `PRODUKT_A008C005_pizza_v1.json`, source video must become asset `PR1_A008C005_src`. Comp `_MASTER\PRODUKT_A008C005`.
- 2026-12-02 ZMIANA takes in: `source\ZMIANA_A004C020\A004C020_zmiana_{darya_v001,darya_v002,kat_v001,xmas_v001,nabial_v001}.mov` (MD5 OK, 121 fr). Base comp renamed `BAZA_A004C020_osoba_kat_otoczenie`; demo `DEMO_A004C020_osoba_kat_otoczenie` (19.36 s: original fr 90 → darya v002 → kat v001 → nabial v001). Other comps renamed: BAZA_A009C013_zmiana_osoby_Darya, BAZA_B003C008_zmiana_produktu_serek, BAZA_A006C004_zmiana_kata_kamery, BAZA_TRANSFER_1_soki_zmiana_produktu, BAZA_A008C005_zmiana_produktu_pizza, DEMO_SOKI_sh03_zmiana_produktu_Riviva, DEMO_A006C004_zmiana_kata_kamery.
- 2026-12-02 ZMIANA v3 (`ZMIANA_A004C020_v3.json`): Artem's notes on v1/v2 takes. **Camera inside a fridge/shelf: packs are printed on ONE side** — from inside we see their backs (clear tray, small white sticker), never the logo; say it in a separate block. **Product swap on a shelf: the exact spot the hand reaches must hold a block of that same product** (he took skyr from among milk/kefir in nabial v1). Gens `ZM_A004C020_kat_v2`, `ZM_A004C020_nabial_v2`.
- 2026-12-02 A008C005: pizza v1 take in (`source\PRODUKT_A008C005\A008C005_produkt_pizza_v001.mov`, layer in BAZA_A008C005 at 4:20). Artem: the box lost its shape at the end → **rigid packs need their own block ("stays rigid to the last frame", never bends/sags/changes size)**. Snippet `PRODUKT_A008C005_v2.json`: `PR_A008C005_pizza_v2`, `PR_A008C005_darya_v1` (mother → Darya in her own clothes), `PR_A008C005_tlo_v1` (bakery behind → fruit & veg, person-free catalog stills A001C010 / A001C030 crop).
- 2026-12-02 ZMIANA v4 (`ZMIANA_A004C020_v4.json`): Artem — kat v1 take (reference mode) was much better than v2, and nabial v2 still had no yogurt section. **When a take is good except one detail, run a second EDIT pass on that take** (take = `source-video`, convert it to an asset) instead of regenerating from the plate: `ZM_A004C020_kat_v3` (only the pack's camera side → its plain back) and `ZM_A004C020_nabial_v3` (the fridge section at his hand → dense block of Fruvita Skyr bottles, all four coloured flavour bands from the biedronka.pl lineup so it reads as a different section from the milk).
- 2026-12-02 **Video-edit board: `localhost:8766/edit`** (`_tools\flow_edit.html`, button "🎬 Video edit nodes" on the main board). Lists only video-edit snippets (`"page": "video edit"` or refs under `ai_video_edit`), grouped by shot (file name up to the clip code, e.g. ZMIANA_A004C020), newest version first, older ones behind a toggle / shot tab. Per ref: `asset ✓` / `→ convert to asset` / `local` (from `library.json`); per gen: last Flow job state (done / failed with reason / running) and a hover-play preview of the take; Copy to clipboard as on the main board. Data: `GET /api/snippets?status=1`.
- 2026-12-02 boards show live status (Artem): per gen `not started` / `⏳ generating · m:ss` (live timer from generationStartedAt) / `✓ generated <time> · <runtime> · N takes` / `✗ failed · <reason>` (privacy filter → convert to asset, submission_unknown → retry); per snippet a summary chip (generating 1/3 · ✓ 2, generated 3/3, …); shot tabs get ⏳ while something runs; the edit board polls every 2 s while generating. The main board's "Claude nodes" drawer shows the same snippet chip.
- 2026-12-02 **Comments on a whole snippet** (edit board, "💬 Comment on this snippet" under each card): saved via `POST /api/snip_note {file, text}` into the board notes as key `snip:<snippet file>` (`source` = "snippet <label>", `shot` = group), status new / sent / done like take notes, Claude's reply shown under it. The edit board has its own 📨 Ask Claude (same request file, the watcher `wait_request.py` prints them as `NOTE snip:<file> | snippet … | text`). On such a note: write the next version of that snippet (new file, same shot), reply via `replies["snip:<file>"]`.
- 2026-12-02 **Comments on the edit board are sent on save** (Artem: "зберегти комент - одразу йде в запитати клауде, якщо таких запитів багато - вони стають в чергу"). Each generator row has "💬 Comment" (note on its newest take = the same `job:i` note as on the main board; before any take `gen:<snippet file>|<gen name>` via `/api/gen_note`), each snippet "💬 Comment on this snippet" (`snip:<file>`). Saving posts with `send: true` → `ask_claude([key])`. **While Claude is busy (request status waiting / working) the key is appended to the request's `"queue"`; the board server's `queue_loop` thread sends the queue as the next request once the status is no longer waiting/working.** So when Claude updates `_claude_request.json` (working / done, message, replies, done_at) he must read-modify-write it and KEEP `queue` and `held` — never rewrite it from scratch. Status chips: ● new · ⏸ queued · ⏳ sent · ✓ done (+ Claude's reply). The header button is now "📨 Send unsent" (older notes, e.g. main-board take notes, which still autosave without sending).
- 2026-12-02 (supersedes "sent on save") **Comments go per snippet, as one batch** (Artem: "щоб сніпети трималися разом, не розбивалися на окремі коменти"). Saving a comment (on a generation or on the snippet) only stores it (● saved · not sent yet). Under each snippet "📨 Send to Claude · N comments" sends all of that snippet's comments together: `POST /api/ask_claude {keys, snippets:[file]}`; the request carries `"snippets"` and the watcher prints `SNIPPETS …` and the NOTE lines grouped by snippet (`NOTE key | snippet | source | at | text`). While Claude is busy the batch goes to `queue` + `queue_snippets` and is sent after his `done`. **Answer each snippet batch with ONE new version of that snippet** (all its notes folded in), reply to every note key.
- 2026-12-02 **Paste placement = where Artem looks.** Flow pastes a selection at the clipboard coordinates (+40 px × paste count, `insertSelection` in the renderer) and ignores the mouse, so "paste at the cursor" is impossible from outside. But each page's `viewport` {x, y, zoom} is saved in the .ofl on Ctrl+S → `free_origin` now puts the snippet at the top-left part of that visible area (`settings.paste_at = "view"`, default; `"column"` = old "right of everything"). Artem: Ctrl+S in Flow on the spot he wants, then Copy on the board, then Ctrl+V.
