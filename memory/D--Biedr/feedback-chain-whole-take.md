---
name: feedback-chain-whole-take
description: "Chained swap passes (generating on a previous AI take) use the whole take file as source-video, no re-cut"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-07T12:20:21.029Z
---

When the next swap pass is generated on top of an earlier generation (e.g. Grzegorz on the Martyna v3 take, Luiza on the noboy take), use the **whole take file** (`WF_<clip>_<who>_vN.mov` as it came from Flow, padded frames included) as `source-video`. Don't cut it back to 121/169 frames.

**Why:** Artem, 2026-12-07: «якщо генеруєш з генерації, то бери цілий сорс».

**How to apply:** the first pass on camera footage is still cut to s×24+1 from his work area ([[ai-video-edit-pipeline]]). Every later pass points at the previous take file. In AE every take layer stays **full length (no trim to the work area)**, so all generations of one shot line up the same («щоб генерації були однакові», same day). Untrimmed: Martyna v3 3.68–9.16, noboy 6.12–13.52 (its tail still holds the invented cut). See [[feedback-one-shot-at-a-time]].
