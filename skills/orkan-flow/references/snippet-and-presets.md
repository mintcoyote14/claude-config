# Snippet format, presets, Flow facts

## Snippet spec (`_tools\snippets\<NAME>_vN.json`, UTF-8)

```json
{
 "title": "WIECEJ FISH · 5 packshots v1",          // card title on the board
 "page": "packshots",                                // Flow page the nodes go to (placement), by page name
 "label": "WIECEJ FISH v1",                          // Flow group name around the refs column; also the v-badge
 "note": "what this round changes / why",            // card text + group annotation (≤500 chars)
 "doc": "X:\\BiedronkaMojaMaWiecej2027_233050\\production\\PROJEKT_ORKAN\\GRUDZIEN\\AP_001.ofl",
 "nodes": [
  {"type": "ref", "name": "F1_pack_krewetki", "path": "X:\\...\\pack.png"},
  {"type": "gen", "name": "FISH_P01_krewetki_gen", "preset": "nano-banana-2-1",
   "params": {"resolution": "2K", "aspectRatio": "16:9", "thinkingLevel": "medium", "batchCount": 3},
   "refs": ["F1_pack_krewetki", {"name": "F1_first", "port": "first-frame"}],
   "prompt": "..."}
 ]
}
```

- **Prompt as a text node — tried 2026-12-01, not used:** pasting a text node only adds a new node set, it cannot update an existing generator, so Artem keeps working with full snippets (new version = new column). Support stays in `flow_clip` but don't use it unless he asks. Details: Flow text node = `data.kind "text"`, output port `text` → generator input `prompt` (the generator then uses the text node as its prompt prefix). In a snippet: `"prompt_node": true` on a gen puts its prompt into a text node `<gen>_prompt` wired to Prompt (gen's own text left empty); a prompt-only fix is a snippet with just `{"type": "text", "name": "...", "text": "..."}` (optional `"for": "<gen name in the same snippet>"`), Artem wires it to the existing generator's Prompt and clears the generator's own text.
- **Since Flow 0.1.25 (2026-12-24):** a prompt-only fix no longer needs a text node or a new column: `py -I _tools\flow_cli.py prompt <gen name> --file p.txt [--param k=v]` rewrites the prompt and parameters of the generator already on the canvas (one Ctrl+Z). And `flow_cli.py put <snippet.json>` places a whole snippet on the active page without the clipboard. See `flow-cli.md`.
- Node **names must be unique on the Flow page**. Prefix refs per round (`D3_…`, `F1_…`) so a new version can be pasted next to the old ones; dedupe a ref used by several gens inside one snippet.
- **Keep node names SHORT so Flow shows the version** (Artem, 2026-12-01; the node header cuts at ~20 chars): gen `<CAT>_<produkt>_vN` (e.g. `FV_pomidory_v5`, `FISH_dorsz_v9`, `DAIRY_skyr_v8`), no `Pnn`, no `_gen`; F&V = `FV` (alias of FRUITS_AND_VEGGIES, also `CHARC` = CHARCUTERIE, see `CAT_ALIASES` in flow_board.py); short ref prefixes (`P5_wizka`, `D9_grade`…); group `label` like `F&V pomidory v5`; short `title`; `note` = one short line (it becomes the group annotation, e.g. "closer, more blur, refs: wizka + grade"); ref names ≤ ~14 chars (`P5_wizka`, `P5_stand`, `P5_grade`, `P5_kolor`). Shorten everything that shows in Flow. The board strips the trailing `_vN` for the shot name, so the genai product is `POMIDORY`, `DORSZ`…
- Gen names drive the genai pick name: `<KATEGORIA>_Pnn_<produkt>_gen[_vN]` (or `<KAMPANIA>_<KATEGORIA>_…`). `_gen` / `_gen_vN` is stripped for the shot; `Pnn` is dropped from the product.
- `refs` order = image 1, 2, 3… in the prompt. Default port `references`; video presets also take `first-frame` / `last-frame` (`-image` mode), `source-video` (`-extend` / edit). Reference mode with a video (fallback when edit cannot change the motion, Artem 2026-12-21): the clip is the FIRST ref on the default port (= Video 1), params `referenceTaskType` `reference` + `duration` (string, seconds of the clip) + `aspectRatio`; scaffold: `snippet_new.py … --kind video --src <clip> --src-as-ref`. It re-renders the whole frame, so check the take against the plate.
- **Wiring to nodes already in Flow (`existing` / `reuse_nodes`) was tried 2026-12-09 and reverted** at Artem's request (the board was more stable before). Snippets always carry their own ref nodes; backup of that code: `_tools\_backup\flow_clip_2026-12-09_post-reuse.py`, `flow_board_2026-12-09_post-reuse.py`.
- Write JSON with the Write tool (bash heredocs mangle backslashes).
- Validate before telling Artem:
  ```
  cd <tools> && py -I -c "import json,sys,pathlib; sys.path.insert(0,'.'); import flow_clip; s=json.load(open('snippets/X.json',encoding='utf-8-sig')); print([n['path'] for n in s['nodes'] if n['type']=='ref' and not pathlib.Path(n['path']).is_file()]); b=flow_clip.build(s,group=s.get('label')); print(len(b['nodes']),len(b['edges']))"
  ```
- **Since 2026-12-24 nodes go to the canvas through `flow_cli.py put` (rows layout, see `flow-cli.md`), not through the clipboard.** The clipboard facts below describe the retired paste path (`/work` still has Copy as a fallback).
- `flow_clip.py put <spec>` also puts a snippet on the clipboard directly, but prefer the board's *Copy to clipboard* (it also computes the free column). Artem tends to overwrite the clipboard — copy right before Ctrl+V.

## Presets (Flow 0.1.x, `generator-catalog` in app.asar)

Image, via Magnific (`batchCount` + controls):

| preset | refs | controls (default) |
|---|---|---|
| `nano-banana-2-1` | 14 | resolution 1K/2K/4K (1K) · aspectRatio auto,1:1,2:3,3:2,3:4,4:3,4:5,5:4,9:16,16:9,21:9,1:4,4:1,1:8,8:1 (1:1) · thinkingLevel minimal/medium/high · googleSearch bool |
| `gpt-image-2-5` | 16 | resolution 1k/2k/4k · aspectRatio auto… · quality low/medium/high/xhigh/max · variant flare/sunburst · outputFormat png/jpeg/webp · background auto/opaque/transparent · moderation auto/low |
| `ideogram-4-5` | 5 | aspectRatio · quality very_low/low/medium/high · magicPrompt auto/on/off · seed |
| `flux-2-pro` | 4 | width/height 256–1440 · seed · promptUpsampling |

Image, BytePlus: `seedream-5-5`, `seedream-5-0-pro|flash|lite` — imageSize auto_2K (lite) / auto_1.5K, aspectRatio auto, outputFormat png, layerDecomposition (pro, 5.5); 10 refs (lite 14).

Video, BytePlus Seedance: `seedance-2-5-{text,image,reference,extend}`, `seedance-2-5-flash-…`, `seedance-2-0[-fast|-mini]-…`.
- **Flow 0.1.25 adds `seedance-2-6-{text,image,reference,extend}`** (720p/1080p/4k, no 480p, **no `draft` control**, refs 30 img / 10 vid) **and `seedance-2-6-flash-{…}`** (480p/720p/1080p, no draft, refs 10/5). 2.5 base keeps `draft` (default true in Flow) and 480p–4k; 2.5 flash 480p/720p. Our default stays 2.5 with Draft until Artem says otherwise. Every `-reference` preset in edit mode (`referenceTaskType: "edit"`, port `source-video`) has duration `-1`, aspectRatio `adaptive`, `videoOutputFormat` default `mov`, and a new control `marginFill` blur/smear (default smear). `seedream-5-5` imageSize also takes `custom` + `customImageSize` `WIDTHxHEIGHT`. The live truth for any preset: `orkan-x-flow-cli.exe models --json` (Flow open).
- duration: string "4"…max ("-1" = auto); **minimum 4 s** (2.0 max 15, 2.5 max 30). Trim in AE (e.g. packshot 62 frames = 2.48 s).
- resolution 480p/720p/1080p/4k (base models; flash/fast/mini only 480p/720p) · aspectRatio (not for 2.5 `-image`/`-extend`: adaptive) · generateAudio (default true — set false for packshots) · draft (2.5 base) · videoOutputFormat mp4 (2.5).
- 2.5 reference mode: up to 30 images / 10 videos (flash 10/5); 2.0: 9/3.

Defaults for **all stills since 2026-12-14 evening** (Artem took back that morning's switch to GPT Image: «давай вернемося на банану, він реалістичніше робить»; confirmed 12-19): `nano-banana-2-1`, 2K, 16:9 (crops 1:1), thinkingLevel medium, batchCount 3; finals 4K + high. Keep its magenta drift in check in the prompt. `gpt-image-2-5` only when Artem asks: `{"resolution": "2k" (final/4K plates: "4k"), "aspectRatio": "16:9" (crops "1:1"), "quality": "high", "variant": "sunburst", "outputFormat": "png", "batchCount": 3}`, prompt in the GPT brief form (Edit the input photo / References / Change / Keep unchanged / Look). `snippet_new.py --kind still` writes the default (`D:\Biedr\_tools\cards\shot_gen.md`). Video (Seedance) nodes: **batchCount 1** for the first round (Artem, 2026-12-01), more only on request.

**Draft → finalize (Seedance 2.5, Flow 0.1.19, Artem 2026-12-07).** A gen node with `"draft": true` must be `"resolution": "480p"` (Flow refuses otherwise), and it works in edit mode too. The take comes out as a draft video (854×480, tag `draft`). If it works, Artem clicks «Add finalization node» on that draft. The `finalize-draft` node (input handle `draft`, exactly one draft video) re-renders the same BytePlus task (`draft_task` id) at 1080p or 4k. A snippet can't carry the finalize node, because it needs the generated draft. Use drafts when Artem asks for them (first used on `WF_A008C024_grzegorz_v1`). Chained passes and AE always use the **final**, never the draft. Whether the final matches the draft frame for frame is not checked yet; check it on the first pair.

## Paste / group facts (from Flow's code)

- Clipboard text = JSON `{"format":"orkan-flow-selection","version":1,sourcePath,documentId,pageId,nodes,edges,groups,assets,generationJobs}`. Ref image nodes: `kind` image, preset `seedream-5-0-lite`, `parameters {batchCount:1}`, `assetId` → external asset with absolute path + ffprobe `mediaMetadata`.
- Paste keeps the snippet's absolute positions (+40 px per repeated paste). The board reads the saved `.ofl` (read-only) and puts the new snippet `COLUMN_GAP` (200 px since 2026-12-10, Artem asked: 600 was too far) right of the right-most node of the snippet's page, top-aligned. **Give every snippet `"page": "<Flow page name>"`** (e.g. `"packshots"`, `"dairy"`, `"video edit"`): without it the board uses the page that was active at Flow's last save, and if Artem switched pages since, the nodes land far off-screen (happened 2026-12-01). The board only sees the **saved** file: nodes deleted or moved since Flow's last save still count, so tell Artem to press Ctrl+S in Flow before Copy (Flow does not autosave often). Its own last copy counts only if it is newer than Flow's last save and for the same page; re-copying the same snippet reuses its place (fix 2026-12-01: unpasted copies used to push every next paste ~900 px further right, nodes ended up far off-screen). Artem keeps versions as columns.
- **Groups may contain only image/video nodes, and each member must carry `data.groupId`** — a group with generator nodes is rejected ("Groups may contain only their own image, video or library nodes"). So the version group wraps the refs column only. Group position = members' top-left − (24, 86).
- **Since Flow 0.1.16 (2026-12-03) people need no assets:** Flow recovers from the BytePlus privacy rejection itself (built-in Seedance cache), so snippets just carry local files. **Flow 0.1.19 (2026-12-07) removed the `asset` node kind** (kinds: text, image, video, generate-image, generate-video, finalize-draft) and conforms video edit inputs itself (<4 s → frame hold, other aspect → padding, transcode above BytePlus limits, fps → 24 losslessly). `flow_clip.py` ignores `"asset"` keys and builds image/video nodes from `path`; `flow_check.py` checks the node-kind list. History before that:
- **Assets (BytePlus library):** any local input showing a real person (video or photo) fails with `Input{Video,Image}SensitiveContentDetected.PrivacyInformation`. Artem converts such nodes to assets himself; Claude only reads `%APPDATA%\orkan-flow\asset-library\<account>\library.json` (`referenceName`, `providerAssetId`, `status` Ready). Asset node = `data.kind: "asset"` + `data.libraryRef`, edge `sourceHandle: "asset"`. Snippet: add `"asset": "<referenceName|providerAssetId>"` to a `ref` node → `flow_clip` uses the Ready asset, else the local `path` (first time Artem converts by hand); `{"type": "asset"}` without path requires it. Full video-edit workflow: skill `ai-video-edit`.
- Job record (`jobs\<id>\job.json`): `sourceName` (= gen node name), `state` (succeeded / failed / canceled / submission_unknown = Magnific 502), `plan.payload` (prompt + params), `outputs[].path` / `tempPath` (doc's `TEMP` folder), `inputs`, `documentPath`.
- **Flow 0.1.25:** new jobs write `jobs\<id>\job.v3.json` only (same fields the board reads; outputs live only in the doc's `TEMP` folder, no `output-N` in the job folder). Read records through `flow_check.job_record(dir)`, never by a fixed file name.

## Board API (localhost:8766), if you need it from code

GET `/api/data` (jobs, state, targets, katalog, claude request) · `/api/snippets` · `/thumb?job=&i=` · `/media?job=&i=` · POST `/api/pick {job,i}` · `/api/unpick {job,i,path,delete}` · `/api/note {job,i,text}` · `/api/hide` · `/api/target {shot,campaign,category,month,product}` · `/api/copy_snippet {file}` · `/api/ask_claude` · `/api/settings {picks_dir}`.
