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

Related: [[feedback-ae-take-import-checklist]], [[feedback-out-timecodes]], [[feedback-watch-offline-edits]].
