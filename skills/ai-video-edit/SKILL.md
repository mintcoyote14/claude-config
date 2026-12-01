---
name: ai-video-edit
description: Use when changing something inside existing live-action footage with AI (Seedance edit video: product swap on the shelf, swapping an actor for a test model; Biedronka SOKI / SEREK / DARYA tests): pick the section in After Effects, cut a 24 fps source clip, run Seedance 2.5 edit in Orkan Flow with assets (preferred) or Magnific Modify video, bring the take back into AE at 25 fps and check it over the original.
---

# AI video edit pipeline (AE → 24 fps → Seedance edit in Flow or Magnific → AE)

Artem's approved pipeline for editing shot footage with AI (confirmed 2026-12-01, same rule as Marcin's team note: conform the plate to 24 fps, generate, set the AI clip to 25 fps in AE → 1:1 with the original). Talk to Artem in Ukrainian; UI, names and comments in English, folders in Latin letters without Polish diacritics.

## Two routes — prefer Orkan Flow

| | **A. Orkan Flow with assets (preferred)** | B. Magnific Spaces (alternative) |
|---|---|---|
| Model | `seedance-2-5-reference`, Edit mode (BytePlus) | `video-modify-seedance2.5` |
| How Claude delivers | snippet JSON → board *Claude nodes* → Artem copies to clipboard → Ctrl+V in Flow | Claude builds nodes on the Magnific board via MCP |
| People in the video | Artem converts the video and photo nodes **to assets** himself before Generate (BytePlus asset library, moderation skipped). Without assets BytePlus rejects real people: `InputVideoSensitiveContentDetected.PrivacyInformation` | accepted as is |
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
| Flow (route A) | snippets in `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\GEN_AI\LOKACJA_SKLEP\TESTY\ARTEM\_tools\snippets\`, board `localhost:8766`, Flow doc `...\PROJEKT_ORKAN\GRUDZIEN\AP_001.ofl` (read only). Details: skill `orkan-flow` |
| Magnific board (route B) | **Ask Artem which board (Space) to work on** (e.g. the 2026-12-01 tests used **ai edit video** `a359be2a-b448-4351-94b2-6424b5db0c1f`, project folder `cad5c083-c861-4526-b572-b01c01897597`); upload into that board's project folder |
| ffmpeg / ffprobe | `C:\Program Files\FFmpeg\bin\` (not on PATH; in bash `"/c/Program Files/FFmpeg/bin/ffmpeg.exe"`) |

Drive X: is the company server: never overwrite or delete anything you did not just create, check before writing (`[ -e "$out" ] && exit`), MD5/size check after copies.

## 1. AE: pick the section

- First ask Artem which AE project to use (don't assume the last one), then check with `ae_project_info` **before every change** that exactly that file is open — Artem switches projects (on 2026-12-01 a comp landed in the open XMAS W50 work project by mistake and had to be undone). If the wrong project is open, don't close it (it may hold unsaved work): ask him to open the right one. In `eval.run` code guard with `if (app.project.file.name != '<expected>.aep') throw …`.
- In that project make a folder per task (`SOKI`, `SEREK`, `DARYA`) with a `footage` subfolder; one comp per clip, named `<TASK>_<clip>` (e.g. `SEREK_B003C008`).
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

## 3. Refs

Pick the **most accurate, highest-quality** refs, chosen **for the shot**:
- Products: show the pack from the angles it is seen in that shot (side label for cups facing a low camera, lid from above if lids are in frame, the face the hand turns towards camera). The real current pack design beats a generated image; a sharp large file beats a small screenshot. Sources: a photo Artem pastes, WIZKI_PNG_PSD, client packshots, approved genai packshots. See `D:\Claude\Orka\biedronka-reference-library.md`.
- **Few refs, matched to the video** — a few (2–3) are enough; more only dilutes. People (actor → test model): e.g. one smiling front, one three-quarter, one side/hair, picked to match the expressions and angles in the shot; skip photos of a different hair look.
- Size: Flow image refs 300–6000 px and aspect 0.4–2.5 (make 3000 px JPEG copies of big photos, pad thin packs); Magnific ≥300 px.
- Copy refs into the working `source\<TASK>_<clip>\ref\` (MD5 check), never into offline; originals untouched.

## 4A. Orkan Flow (preferred)

1. Write `_tools\snippets\<TASK>_<clip>_edit_vN.json` (format in skill `orkan-flow`, `references/snippet-and-presets.md`): `ref` nodes for the 24 fps source and the image refs (prefix names per round, e.g. `DY1_…`), one `gen` node `<TASK>_<clip>_edit_gen`, preset `seedance-2-5-reference`, params `{"referenceTaskType": "edit", "resolution": "1080p", "generateAudio": false, "videoOutputFormat": "mov", "batchCount": 1}`, refs `[{"name": "<src>", "port": "source-video"}, "<img1>", …]`. `note` says what to convert to assets and where the take goes in AE.
2. Prompt in the model's format: `EDIT Video 1 …`, `REFERENCES` (Video 1 = the shot, action in order; Image n = what each ref is for), `WHAT CHANGES`, `WHAT STAYS EXACTLY THE SAME`, `STYLE`, `AVOID`, "No scene cuts throughout, one continuous shot." See `seedance-prompting`.
3. Validate (all ref files exist, `flow_clip.build` runs, ports: one `source-video` + `references`) and check the board lists it (`GET localhost:8766/api/snippets`).
4. Report to Artem: source file and the edit range it covers, refs, node names, what the prompt changes, and **which nodes must become assets** (see below). He copies the snippet from the board, pastes it into Flow, converts them and generates.
5. Take the result — see "Taking a take from Flow" below.

### Assets in Flow: every file with a person must be an asset

- BytePlus rejects any **local** input that shows a real person: video → `InputVideoSensitiveContentDetected.PrivacyInformation`, photo → `InputImageSensitiveContentDetected.PrivacyInformation` ("may contain real person"). This covers the source video and every photo of a person (actor, test model, a generated image with someone in the background). Product-only images can stay local.
- The fix is a Flow **asset** (BytePlus asset library, registered with moderation skipped). **Artem converts the nodes to assets himself** in Flow; Claude cannot register assets and never edits the `.ofl`. Always list in the report which nodes he must convert.
- Claude can see the assets: `%APPDATA%\orkan-flow\asset-library\<account>\library.json` (read only; account `studio`). Each entry: `referenceName` (= node name it was made from), `mediaKind`, `providerAssetId`, `status` (`Ready` = usable), size/duration. `operations` = registrations still running. Check there that everything needed is `Ready` before telling Artem to generate.
- **First time → local node, Artem converts it by hand; asset already exists → use the ready asset.** In the snippet give each ref that may have an asset an `"asset"` key: `{"type": "ref", "name": "DY2_src", "path": "X:\\...\\src.mp4", "asset": "DY1_A009C013_src"}` — `flow_clip.build` puts in the Ready asset (matched by `referenceName` or `providerAssetId`, newest wins) and falls back to the local file if there is none yet. `{"type": "asset", "name": …, "asset": …}` without a path requires the asset. Look up names in `library.json` first; in the report say which nodes come in as assets and which Artem still has to convert.
- In a Flow document an asset node is `data.kind: "asset"` with `data.libraryRef` (the library entry without `status`), wired with `sourceHandle: "asset"` — `flow_clip.py` builds exactly that (since 2026-12-01).
- In a job record, inputs with `kind: "byteplus"` + `libraryRef` are assets; `kind: "local"` are plain files (→ the failure above if they show a person).

### Taking a take from Flow

1. Find the job: `%APPDATA%\orkan-flow\jobs\*\job.json` where `sourceName` = the gen node name (`grep -l '<TASK>_<clip>' */job.json`), newest `createdAt`, `state: succeeded` (`failed` → read `error`; `submission_unknown` = provider 502, ask Artem to retry). Check `inputs` (assets vs local) and tell Artem if he generated from another node than the latest version (e.g. the v1 node instead of v2).
2. File: `outputs[].path` = `jobs\<id>\output-N.mov` (a copy also sits in the doc's `TEMP` folder, `outputs[].tempPath`). HEVC 10-bit 4:4:4, 24 fps — check with `ffprobe -count_frames` that it has N frames.
3. Copy (never move — the job folder is Flow's) with MD5 check into the work folder `source\<TASK>_<clip>\` (or the shot's `genai`) as `<clip>_<task>_v001.mov` (next free version if one exists; never overwrite). Import that copy into AE (section 5). Look at the take only to check it imported, not to judge it.

## 4B. Magnific (alternative)

0. Ask Artem which board to use (don't assume the last one); take its `projectReference` from `spaces_get_nodes` / `spaces_state` as the upload folder.
1. Upload: `creations_request_upload` → `curl -X PUT -H "Content-Type: <mime>" --data-binary @file "<proxyUploadUrl>"` → `creations_finalize_upload` **one file per call** (batch finalize errored), `folderReference` = the board's project folder.
2. Nodes on the chosen board (below the previous task): panel `<TASK> · <clip> inputs` with `creation` nodes (source clip, refs); `video-modify` node named `<clip> <Product> edit` with `data.model: "video-modify-seedance2.5"` (not `slug`, it is ignored) and `data.resolution: "1080p"`; a `list` `<clip> <Product> takes · list` (itemType video, accumulate) to its right.
3. Wire: source `video-output` → gen `video`; refs `output` → gen `references`; gen `video` → list `videos`.
4. Prompt in `data.prompt` with mentions `@[<nodeId>:<label>:<port>]` (ids exactly as `spaces_create_node` / `spaces_get_nodes` returned — never type them from memory). Same structure as 4A in prose.
5. **Report to Artem before generating** and wait for "запускай". Then `spaces_run` (`downstream`, from the gen node). **1 take.** Do not look at the result unless asked; no credit talk.
6. Take: `creations_get` on the list item's creation → download the `type: original` URL (HEVC 10-bit 4:4:4 MOV, 24 fps, N frames) into `genai`/`source` as `<clip>_<task>_<product>_v001.mov`; check size against metadata and ffprobe frame count.

## 5. Check in AE

1. Import the take from the work folder into `<TASK>/footage`, **Interpret Footage → Conform to 25 fps** (`mainSource.conformFrameRate = 25`), add as the top layer `AI <what> v001 (25fps)` with `startTime` = AI IN time; its in/out must equal the AI IN/OUT markers. One version per take name; never overwrite.
2. Verify with `ae_render_frame` at a few times inside the range (AE decodes the HEVC fine). Rendering creates an empty `Solids` folder — remove it. Save the project.
3. Artem compares by toggling the AI layer; trimming and the final cut are his.

## Done log

- 2026-11-30 SOKI_DO_AI: TRANSFER_1 4 shots → Riviva orange juice, Magnific (`soki_do_ai_sh01..04_riviva_v001.mov`). Same in Flow without assets failed on the real-person filter.
- 2026-12-01 SEREK_DO_AI: B003C008 7:00–11:20 (121 fr) Fruvita → Delikate serek wiejski, Magnific (`B003C008_serek_delikate_v001.mov`), comp `SEREK_B003C008`.
- 2026-12-01 DARYA_DO_AI: A009C013 2:15–7:10 (121 fr, Artem's work area 2:15–7:03) woman → test model Darya, comp `DARYA_A009C013`. Flow v1 (5 photos) failed: video was an asset, photos weren't. v2 `DARYA_A009C013_edit_v2.json`: 3 photos matched to the shot. First take generated by Artem from the v1 node with all-asset inputs (video + 5 photos) → `A009C013_darya_v001.mov` (Flow job `output-0.mov`, HEVC 10-bit 4:4:4, 121 fr). v2 snippet then rebuilt on the ready DY1_ assets.
- 2026-12-01 KAT_KAMERY_DO_AI: A006C004 6:03–10:23 (121 fr, Artem's work area 6:03–10:18) lower camera angle, snippet `KAT_KAMERY_A006C004_v1.json` with two gens to compare: Edit (`referenceTaskType: edit`, video on `source-video`, keeps timing) and Reference (`referenceTaskType: reference`, video on `references`, `duration "5"`, freer camera). For camera changes Edit may stay close to the original framing — see which wins.
- 2026-12-01: SEREK and DARYA tests moved to `output\20261201\zmiana_ujec_testy\` (offline copies removed, AE + snippets relinked). KAT_KAMERY 24 fps cut moved from offline to `source\KAT_KAMERY_A006C004\`; from now on nothing goes into offline. SOKI_DO_AI (TRANSFER files + 4 takes) moved to `output\20261201\zmiana_ujec_testy\SOKI_DO_AI\`, takes also in `source\SOKI_TRANSFER_1\`; offline cleared of all our tests (`od_AI` and `20261130` are not ours).
- **Camera angle change = a new generation, not an edit.** v1 (Edit and Reference with only the video) stayed almost on the original angle. Approach that matches the CAMERA REPOSITIONING example (`X:\BiedronkaAITest_231450\output\20261117\RE_ai_v001.mp4`, 23–30 s): Seedance 2.5 `reference` mode, `duration "5"`, 16:9; Video 1 = action and timing ONLY ("do not copy its camera"), plus 3–4 stills pulled from the original (ProRes frames, pillarbox cropped: A006C004 picture is 1616×1080 at x=152) for the person, the hero product, the cart, the location; the prompt describes the new camera set-up concretely (height, where it stands, which way it looks, lens, move). Snippet `KAT_KAMERY_A006C004_v2.json`. **Lock left/right:** v2 (camera in front of her, shelf on frame-left) came out MIRRORED — reversed pack text, the other hand. Before writing the new set-up, work out from the original which side of the person the shelf is and which hand takes the product, keep that geometry possible from the new camera, and add a "LEFT AND RIGHT (keep exactly as in Video 1)" block + "avoid a mirrored image / reversed text" (v3: camera behind her over the right shoulder — Artem: the actress must be seen from the FRONT; v4: front, low, the shelf on frame RIGHT = her left, as the original geometry allows). When the camera faces the person, her left is frame right — write both in the prompt. If it still sticks to the old angle: first make a new-angle still (Nano Banana / Change Camera image) and give it as Image 1. Magnific also has a dedicated video Change Camera (`video_camera_angle`: rotate / vertical −30…90 / closeup), not available as a Spaces node.
- 2026-12-01 KAT_KAMERY takes (both modes) in `source\KAT_KAMERY_A006C004\A006C004_katkamery_low_{edit,ref}_v001.mov`, layers EDIT and REFERENCE over the original in `KAT_KAMERY_A006C004` at 6:03.
- 2026-12-01 comparison mp4 for Weronika (director): comp `SOKI_sh03_oryginal_vs_AI` — clean original 97 fr, then the AI take 97 fr at 25 fps — rendered H.264 15 Mbps to `output\20261201\zmiana_ujec_testy\SOKI_sh03_oryginal_vs_AI.mp4`.
