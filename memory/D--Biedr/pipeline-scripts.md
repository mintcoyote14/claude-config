---
name: pipeline-scripts
description: "Pipeline scripts written 2026-12-19 (take_in.py, import_take.jsx, release.py, shot_index.py, edit_watch.py): what each is for; commands live in the rules files"
metadata:
  node_type: memory
  type: reference
  originSessionId: a6695d38-256b-4440-8f80-a3755bf9150c
  modified: 2026-12-19T14:21:43.976Z
---

Scripts in `D:\Biedr\_tools\` (AE script in `D:\_SCRIPTS_\_system\`), written 2026-12-19 and checked against hand-made numbers. Each has `--help`; usage is in digest G10 (`D:\Biedr\_tools\branch_wakeup_digest.md`), `D:\Biedr\_tools\branch_comm_rules.md` and `D:\Biedr\_tools\ae_new_shot_project_rules.md` §6.

- `take_in.py`: copies a finished Flow take into the shot (name, MD5, X-squeeze measurement) and prints the AE import command.
- `import_take.jsx`: imports a take into AE with squeeze fix, masks, label, old layer Brown.
- `release.py check|done`: checks the `_out` after the render (ffprobe frames/fps/TC vs plate) and records the release / DONE in the shot record.
- `shot_index.py build|state`: fills `facts` in the shot records and writes `D:\Biedr\_tools\spots\<SPOT>.state.md` (the source for edit ranges).
- `edit_watch.py`: compares the newest client edits in `offline\` with our records; 2027 runs it every morning, a shot runs it before every `_out`.
- `edit_watch.py` (12-20): honours `out_expect` (own-format replacement = info, not an alarm) and prints `OUTCHG` when an `_out` on disk is no longer the one the record saw (shown once, `--write` stores the new state).
- `x_block.py make|verify|show` (12-20): everything Artem must run on X: in a stage becomes ONE generated block (`pwsh -NoProfile -File D:\Biedr\_tools\x_blocks\<name>.ps1`): folders, a shot tree from `_shotcode`, copies with the source MD5 baked in, `--overwrite` only for `_out` / `_AP_` project / preview. `verify` checks it read-only and lists the D: sources to delete. Refuses places outside the allowed X: areas; never deletes or moves.
- `new_shot.py <SPOT folder> <plate>...` (12-20): new shot(s) by camera clip name: reads the plate header, finds the edit range, creates the record and `notes\<clip>_status.md`, builds one x_block (shot folder + plate copy). Existing records / notes are left alone.
- `new_shot_project.py <id>` + `D:\_SCRIPTS_\_system\new_shot_project.jsx` (12-20): the standard shot project in an empty AE project (16 bpc, Rec.709 G2.4, folders, `_MASTER\<shot>` with start TC = plate TC + 0.1 fr, EDIT markers, work area, `OUT_<shot>`, plate, refs). The py writes the json and prints the three MCP steps (project.new, eval.run, save as). Tested in AE 27.0 on a D: copy with the A027C011 plate: ProRes render from `OUT_` = 119 fr, TC 04:05:41:21 = plate, PSNR 65 dB on every frame. `displayStartFrame` then reads plate frames + 1 while the TC reads right: that is the expected state.
- Offer records (12-20): a record with spot `WIZKI`, id `WIZKI_...` or `kind: offer` is a generated shot without plate / edit / `_out`. `shot_index.is_offer()` decides; `shot_index build` and `state` skip it (summary says `N offer record(s) skipped`), `edit_watch` is silent, `release.py check|expect` and `new_shot_project.py` refuse it with a clear line. Backups `_backup\*_20261220_pre_offers.py`.
- Price-card tools (12-20, all in `D:\Biedr\_tools`): `card_zones.py zones|overlay|check <card.psd>` reads the card PSD without Photoshop (legal, `legal_ae` = legal stacked above the AI line as in our comp, date, card, stickers, badge, TV safe frame), prints the limits for the pack, draws the zones over a still / take / render, checks a product box (exit 1 when it touches a zone). `still_crop.py <still> --scale P --pos X,Y` crops the 4K still as framed in AE for the Seedance first frame (refuses a black edge or < 1920 px). `offer_check.py <mp4> [--card psd]` checks a price-card render (100 fr, 25 fps, 1920x1080, Katalog-style name) and writes the zones overlay. `x_block.py` also allows `client\PRZEDPRODUKCYJNE\<..CENOWKI..>\<KAMPANIA_KATEGORIA>\`. Pillow is in the user site-packages: these scripts add it themselves under `py -I`. Tested on the KAWA and MAKA cards, the KAWA still and the 12-20 renders.
- Offer mode of `snippet_new.py` and `take_in.py` (12-20; switched on by the record: spot `WIZKI`, id `WIZKI_...` or `kind: offer`). `snippet_new.py <id> <what> --kind still --ref <pack> [--card <card.psd>]`: Nano Banana 4K x3, gen node `<PRODUCT>_gen_vN` (product only), the LAYOUT lines of the prompt filled with the limits read from the card; `--kind video --first <cropped still>`: image-to-video `seedance-2-5-image`, 6 s, draft 480p, gen `<PRODUCT>_vid_vN_draft`, static-camera skeleton; doc = `--doc` > record > the shot's latest snippet > settings; versions continue from existing gen nodes. `take_in.py <gen node> --shot <offer id>`: copies the finalized take to `<record work>\source\<KAMPANIA>_<KATEGORIA>_<MIESIAC>_<gen>_final4k.mov` (MD5), stutter check, length check for the 4 s comp; no `--kind`, no import json. Backups `_backup\*_20261220_pre_offers.py`.
- Tests: `D:\Biedr\_tmp\x_block_test\run_tests.sh` (30) and `run_new_shot_tests.sh` (23), on a fake root on D: (env `X_BLOCK_ROOT`, `X_BLOCK_DIR`, `NEW_SHOT_DATA`).

Related: [[feedback-ae-take-import-checklist]], [[feedback-out-timecodes]], [[feedback-watch-offline-edits]].
