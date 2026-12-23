---
name: feedback-find-shots-in-edit
description: "Unknown shot from a client screenshot: look it up in the edit (mp4 with burned-in clip name/TC + XML) or Artur's Katalog, don't trust the spot label"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8e250284-7a88-451c-a9e0-5835e2447bc6
  modified: 2026-12-20T08:06:15.391Z
---

Artem 2026-12-20: «шоти можна шукати в монтажі … або в каталогу Артура». When a correction names a shot without a code (screenshot only), find it in the newest edit or in the ORKA Katalog before starting a branch.

**Why:** Piotr's labels can be wrong (item 12 of 20.12 was tagged DAIRY, it was MOJA MA GROCERIES groc0150). And the offline edit mp4 can show the ORIGINAL plate while Piotr screenshots our replaced `_out`: 2027 first matched it to the vs4 original A005C055 (khaki jacket); the screenshot was our groc0150 `_out` (Dominika, olive sweater). Compare actors/wardrobe against our `_out` files too before naming the shot. Asking Artem for codes is off the table ([[feedback-shot-names-camera-clip]]).

**How to apply:** the edit mp4s in `X:\BiedronkaMojaMaWiecej2027_233050\offline\<newest>\AAF_VIDEO\*.mp4` carry the camera clip name + source TC burned in: a 1 fps contact sheet (`C:\Program Files\FFmpeg\bin\ffmpeg.exe -vf fps=1,scale=320:180,tile=8x5`) finds the shot in one look; then the rec/TC range from the `*.state.md` or the XML. Also `py -I D:\Biedr\_tools\katalog_read.py spot <SPOT>` ([[orka-katalog-naming]]). A clip in neither the records nor the Katalog = new shot (folder via `py -I D:\Biedr\_tools\new_shot.py`).
