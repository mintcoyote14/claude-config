# Snippet format and presets (revised 2026-12-31)

Production shots: do not write this by hand, `D:\Biedr\_tools\snippet_new.py` does (`cards\shot_gen.md`). This file is for packshots, plansze and odd cases. Older facts (clipboard, assets, paste position, board API): `archive-2026-12.md`.

## Snippet (`D:\Biedr\_tools\snippets\<NAME>_vN.json`, UTF-8, written with the Write tool)

```json
{
 "title": "FISH dorsz v1",
 "shot": "<shot id from shots\\>",
 "page": "<Flow page>",
 "label": "FISH dorsz v1",
 "note": "one short line: what this round changes (video edit: source range, change, place in AE)",
 "doc": "<open .ofl, from the brief or the shot record>",
 "nodes": [
  {"type": "ref", "name": "F1_pack", "path": "X:\\...\\pack.png"},
  {"type": "gen", "name": "FISH_dorsz_v1", "preset": "nano-banana-2-1",
   "params": {"resolution": "2K", "aspectRatio": "16:9", "thinkingLevel": "medium", "batchCount": 3},
   "refs": ["F1_pack", {"name": "F1_first", "port": "first-frame"}],
   "prompt": "..."}
 ]
}
```

- `shot`, `page` and `doc` are required for the board and `put`.
- Names: generator names unique in the whole document; ref names may repeat. Short, because Flow cuts the header at about 20 characters: gen `<CAT>_<produkt>_vN` (`FV` = fruit and veg, `CHARC` = charcuterie), refs up to 14 characters (`P5_wizka`). The gen name drives the genai pick name; the trailing `_vN` is stripped. The older packshot form `<KATEGORIA>_Pnn_<produkt>_gen[_vN]` (or `<KAMPANIA>_<KATEGORIA>_…`) is still read: `Pnn` and `_gen` drop out.
- Order of `refs` = image 1, 2, 3 in the prompt. Default port `references`; video also `first-frame` / `last-frame` (`-image`), `source-video` (`-extend`, edit).
- Every snippet carries its own ref nodes; no wiring to nodes already in Flow, no prompt text nodes.
- Check: `py -I D:\Biedr\_tools\snippet_new.py --check <file>`, then `flow_cli.py put <file> --dry-run`.

## Defaults

- **Stills:** `nano-banana-2-1`, 2K, 16:9 (crops 1:1), thinkingLevel medium, batchCount 3; finals 4K + high. Watch its magenta drift. `gpt-image-2-5` only when Artem asks: `resolution` 2k (final 4k), `quality` high, `variant` sunburst, `outputFormat` png, `batchCount` 3; prompt as a GPT brief: Edit the input photo / References / Change / Keep unchanged / Look.
- **Video:** Seedance 2.5, `draft: true` + `resolution: "480p"`, `generateAudio: false`, batchCount 1. Artem finalizes the picked draft (4K MOV). Chained passes and AE use the final, never the draft.
- **Edit mode:** preset `seedance-2-5-reference`, `referenceTaskType: "edit"`, clip on `source-video`, `videoOutputFormat: "mov"`; duration and aspect follow the source; `marginFill` blur/smear (default smear).
- **Reference mode with a video** (fallback when the motion must change): the clip is the first ref on the default port, `referenceTaskType: "reference"`, `duration` as a string, `aspectRatio`.

## Presets

| preset | refs | parameters |
|---|---|---|
| `nano-banana-2-1` | 14 | resolution 1K/2K/4K · aspectRatio auto,1:1,2:3,3:2,3:4,4:3,4:5,5:4,9:16,16:9,21:9,1:4,4:1,1:8,8:1 · thinkingLevel minimal/medium/high · googleSearch |
| `gpt-image-2-5` | 16 | resolution 1k/2k/4k · aspectRatio · quality low…max · variant flare/sunburst · outputFormat · background · moderation |
| `ideogram-4-5` | 5 | aspectRatio · quality · magicPrompt · seed |
| `flux-2-pro` | 4 | width/height 256-1440 · seed · promptUpsampling |
| `seedream-5-5`, `seedream-5-0-pro\|flash\|lite` | 10 (lite 14) | imageSize (5.5 also `custom` + `customImageSize` `WxH`) · aspectRatio · outputFormat · layerDecomposition (pro, 5.5) |
| `seedance-2-5-{text,image,reference,extend}` | 30 img / 10 vid | duration "4"-"30" or "-1" · resolution 480p-4k · draft · generateAudio · videoOutputFormat |
| `seedance-2-5-flash-…` | 10 / 5 | 480p, 720p |
| `seedance-2-6-…` | 30 / 10 | 720p-4k, no draft |
| `seedance-2-6-flash-…` | 10 / 5 | 480p-1080p, no draft |
| `seedance-2-0[-fast\|-mini]-…` | 9 / 3 | up to 15 s |

Minimum video length is 4 s: trim in AE. No aspectRatio for 2.5 `-image` / `-extend`. `generateAudio` is on by default in Flow: set it to false. Live list of values: `flow-cli-internals.md` (`models --json`). Flow validates presets and parameters on `put` and refuses the batch on a mistake.
