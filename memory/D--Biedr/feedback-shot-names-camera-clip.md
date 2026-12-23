---
name: feedback-shot-names-camera-clip
description: New shots are named by the camera clip file (A032C004_261217PU), never ask Artem for a groc/fish code; folder = copy of _shotcode
metadata:
  type: feedback
---

Artem 2026-12-19: «я не даю кодів шотам, це не моя задача, тому робимо по назві файлу».

- A new shot's folder in `PRODUCTION\<SPOT>\` gets the camera clip name, e.g. `A032C004_261217PU`. The board record is `<SPOT>_<clip>`.
- The folder tree is a copy of `_shotcode` (folders only). `py -I D:\Biedr\_tools\new_shot.py` builds it as an `x_block` that Artem runs (since 12-20; the old one-liner is archived).
- The clip name is also used for the proxy (`<clip>_proxy`) and the AE project name. Don't take the DI prefix (`37_`) from the graded file name. Artem 12-19: «не роби код, а назву файлу з камери» (merged 12-22 from the note `feedback-shot-folder-camera-name`).
- Never ask him to pick a groc/fish/home code. Existing coded shots keep their names.

**Why:** shot codes are the editors' / Artur's business, not his. Asking costs him time.

**How to apply:** every new shot brief and every new shot branch.
