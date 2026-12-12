---
name: feedback-no-4k-generation
description: "Resolution of Seedance generations: FISH goes 4K since 2026-12-10 (draft 480p first, then a 4K node with the same prompt, no finalize); other spots stay 1080p"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-11T17:00:09.598Z
---

**FISH (WIECEJ), since 2026-12-10 — Artem: «переходимо в генерацію в 4к… поки лише в фіш».**
- Input plates for generation are 4K: `PRODUCTION\WIECEJ_FISH\<shot>\source\<shot>_src4K_24fps_f015_<N>fr.mp4` (3840x2160, 24 fps, cut from the graded `<shot>.mov` like the 1080p cuts).
- The AE project is `vfx\shots\2027\WIECEJ\FISH\01_STYCZEN\compo\WIECEJ_FISH_STYCZEN_AP_v002.aep`, all comps 3840x2160 (1080p takes sit at ~200 %); v001 stays the 1080p version.
- Generation: «спочатку спробуємо в драфті, якщо вона вийде норм, то пустимо 4к з того ж промпта, а не фіналізацію». So a 480p draft node (`"resolution": "480p", "draft": true`) first; if it works, a NEW gen node with the same prompt and refs at `"resolution": "4k"`, not «Add finalization node». Artem gives the instructions for each generation.

**Other spots: 1080p.** Artem 2026-12-09: «ми не генеруємо в 4к бо це дорого по словах продюсерів, зараз йдемо в 1080». Source cuts there stay 1920x1080 24 fps; for more detail use a ×2 crop from the 4K plate generated at 1080p and put back at 50 % under a mask.

**Chains (Artem 12-11):** every pass of a chain goes 4K. zmanekina v5 4k came out soft («мило») because its source was the 480p mannequin draft (Flow only upscaled it). Order: all passes as drafts first; when they work, regenerate pass 1 at 4k from the prompt, then pass 2 at 4k on that 4k take. Never finalize.

**Exception (Artem 12-11, fish_piekarnik side v9, FULL AI image-to-video):** the 4K regeneration came out choppy («рваний») and with different action, so he finalized the 480p draft instead. A fresh 4K node is a new take, not the approved motion; when the draft's motion is the point, finalization may be his call — follow his word per shot.

**Why:** producers judged 4K too expensive in general; FISH is the first spot where Artem switched to 4K (12-10). Finalized drafts are soft ([[feedback-video-draft-480]]), hence a fresh 4K node instead of finalizing.
**How to apply:** check which spot before choosing the resolution; don't extend 4K to other spots without Artem's word. Related: [[feedback-video-batch-one]].
