# Snippet format, presets, Flow facts

## Snippet spec (`_tools\snippets\<NAME>_vN.json`, UTF-8)

```json
{
 "title": "WIECEJ FISH · 5 packshots v1",          // card title on the board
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

- Node **names must be unique on the Flow page**. Prefix refs per round (`D3_…`, `F1_…`) so a new version can be pasted next to the old ones; dedupe a ref used by several gens inside one snippet.
- Gen names drive the genai pick name: `<KATEGORIA>_Pnn_<produkt>_gen[_vN]` (or `<KAMPANIA>_<KATEGORIA>_…`). `_gen` / `_gen_vN` is stripped for the shot; `Pnn` is dropped from the product.
- `refs` order = image 1, 2, 3… in the prompt. Default port `references`; video presets also take `first-frame` / `last-frame` (`-image` mode), `source-video` (`-extend` / edit).
- Write JSON with the Write tool (bash heredocs mangle backslashes).
- Validate before telling Artem:
  ```
  cd <tools> && py -I -c "import json,sys,pathlib; sys.path.insert(0,'.'); import flow_clip; s=json.load(open('snippets/X.json',encoding='utf-8-sig')); print([n['path'] for n in s['nodes'] if n['type']=='ref' and not pathlib.Path(n['path']).is_file()]); b=flow_clip.build(s,group=s.get('label')); print(len(b['nodes']),len(b['edges']))"
  ```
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
- duration: string "4"…max ("-1" = auto); **minimum 4 s** (2.0 max 15, 2.5 max 30). Trim in AE (e.g. packshot 55 frames = 2.2 s).
- resolution 480p/720p/1080p/4k (base models; flash/fast/mini only 480p/720p) · aspectRatio (not for 2.5 `-image`/`-extend`: adaptive) · generateAudio (default true — set false for packshots) · draft (2.5 base) · videoOutputFormat mp4 (2.5).
- 2.5 reference mode: up to 30 images / 10 videos (flash 10/5); 2.0: 9/3.

Defaults we use for packshot stills: `nano-banana-2-1`, 2K, 16:9, thinkingLevel medium, batchCount 3.

## Paste / group facts (from Flow's code)

- Clipboard text = JSON `{"format":"orkan-flow-selection","version":1,sourcePath,documentId,pageId,nodes,edges,groups,assets,generationJobs}`. Ref image nodes: `kind` image, preset `seedream-5-0-lite`, `parameters {batchCount:1}`, `assetId` → external asset with absolute path + ffprobe `mediaMetadata`.
- Paste keeps the snippet's absolute positions (+40 px per repeated paste). The board reads the saved `.ofl` (read-only) + its own last paste and puts the new snippet `COLUMN_GAP` (900 px) right of the right-most node, top-aligned. Artem keeps versions as columns.
- **Groups may contain only image/video/asset nodes, and each member must carry `data.groupId`** — a group with generator nodes is rejected ("Groups may contain only their own image, video or library nodes"). So the version group wraps the refs column only. Group position = members' top-left − (24, 86).
- Job record (`jobs\<id>\job.json`): `sourceName` (= gen node name), `state` (succeeded / failed / canceled / submission_unknown = Magnific 502), `plan.payload` (prompt + params), `outputs[].path` / `tempPath` (doc's `TEMP` folder), `inputs`, `documentPath`.

## Board API (localhost:8766), if you need it from code

GET `/api/data` (jobs, state, targets, katalog, claude request) · `/api/snippets` · `/thumb?job=&i=` · `/media?job=&i=` · POST `/api/pick {job,i}` · `/api/unpick {job,i,path,delete}` · `/api/note {job,i,text}` · `/api/hide` · `/api/target {shot,campaign,category,month,product}` · `/api/copy_snippet {file}` · `/api/ask_claude` · `/api/settings {picks_dir}`.
