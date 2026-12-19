---
name: feedback-shot-folder-camera-name
description: "New 2027 shot folders are named after the camera clip (A032C004_261217PU), not a groc/home code"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 76fd5ab5-5820-4e94-8f4e-0872e0acff4c
  modified: 2026-12-19T14:35:22.242Z
---

New shot folders in `PRODUCTION\<SPOT>\` get the camera clip name (e.g. `A032C004_261217PU`), not a made-up code like groc0210. Artem 2026-12-19: «не роби код, а назву файлу з камери». Folder tree still comes from `_shotcode` via `D:\Biedr\_tools\new_shot_folder.md`.

**Why:** Artem wants the folder to match the camera file name; invented codes don't.
**How to apply:** use the clip name for the folder, the proxy (`<clip>_proxy`), the board record id and the AE project name. Don't take the DI prefix (`37_`) from the graded file name. Related: [[feedback-per-shot-ae-projects]].
