---
name: seedance-stutter-byteplus-smoothness
description: "Seedance frame stutter (Piotr + director Alan: no stutter allowed); BytePlus AI MediaKit Video Smoothness Enhancement facts; edit pipeline stays as is"
metadata:
  node_type: memory
  type: project
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-17T10:10:06.699Z
---

2026-12-17: Marcin passed on Bartosz Dz.'s link to BytePlus **AI MediaKit Video Smoothness Enhancement** (https://docs.byteplus.com/en/docs/byteplus-vod/ai-mediakit-video-smoothness-enhancement). Piotr and the director Alan demand no frame stutter in Seedance takes, because it is very visible. Artem: «так як ми робимо відео поправки - нормально, пайплайн не міняємо». The known case was FISH piekarnik: full AI i2v, and the 4K regeneration came out «рваний» (see [[feedback-no-4k-generation]]).

What the tool does, from the docs:
- Async API: `POST https://mediakit.ap-southeast-1.bytepluses.com/api/v1/tools/enhance-video-smoothness`, then poll `GET /api/v1/tasks/{id}`. Needs a MediaKit API key. Input is a public URL, mediakit:// upload, vod:// or tos://.
- Input: mp4/avi/mov, up to 4K. Repair works on clips up to 35 s; detection-only has no duration limit.
- Detects and repairs, in this order:
  - **periodic stutter**: inserts optical-flow frames (`periodic_stutter_detect.periodic_stutter_repair`, `insert_frame_indices` to force frames);
  - **duplicate frames**: removes them (`duplicate_frame_detect.duplicate_frame_repair`).
- Each stage auto-skips if the repair wouldn't help.
- By default the output may have a higher fps or frame count. `align_source_fps: true` keeps frame count and duration by dropping "low-variation" frames, so frames can still shift in time.
- The result URL (`repaired.mp4`) is valid for 24 h. The output codec and bit depth are not stated; assume a re-encoded mp4.
- Price: detection only 0.03 USD/min, repair 0.30 USD/min.

**Why:** if a repaired take changes its frame count or retimes frames, it no longer maps 1:1 onto the plate. Our edit passes depend on that mapping: 24 fps N = s×24+1 source, take at 25 fps over the plate, masks keyed to plate frames. An optical-flow frame also softens detail, which we can't afford at 4K.

**How to apply:**
- Edit passes over plates: don't run the repair. Keep the pipeline.
- Full-AI shots (i2v, piekarnik type), where there is no plate to match: the tool is a candidate. Use detection-only as a cheap QC first; repair only on Artem's word.
- The API key and upload are Bartek's side (Flow); never send files to BytePlus ourselves.
- Artem 12-17: «так, для фул аі шотів» (BytePlus tool for full-AI shots, via Bartek) and «локально теж пригодиться». The local check is built.

**Local check (2026-12-17):** `D:\Biedr\_tools\take_stutter_check.py`, run with uv (numpy + OpenCV, ffmpeg).
- It computes frame-to-frame MAD and Farneback flow at 480 px and flags DUP / FREEZE / JUMP / STUTTER (a hold followed by a catch-up) and PERIODIC (even spacing). Frame numbers are 0-based.
- `--ref <24 fps source>` compares the take's motion with the source, for edit passes.
- It writes csv + png to `--out` (default %TEMP%\take_stutter; we pass `--out D:\Biedr\_tmp\stutter`) and takes about 6 s for 97 fr.
- Step 4 of [[feedback-ae-take-import-checklist]].

Findings from the first runs:
- Full-AI i2v piekarnik takes (v12, v16, v17_4k, v18, v19, v20) show a one-frame motion JUMP (about 2x the step) exactly every 24 frames, i.e. at each full second: 24/48/72, in v12 36/60/84. This is Seedance's per-second hitch.
- v15 is heavily choppy: freezes and jumps every 2–5 frames.
- The home0210 edit take (MH210_ultra_vid_4k_v11) is clean, with and without `--ref`.
- Synthetic test passed: a dup + catch-up every 12 frames was caught as DUP + STUTTER.
