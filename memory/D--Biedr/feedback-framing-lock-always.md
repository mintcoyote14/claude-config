---
name: feedback-framing-lock-always
description: "Every Seedance edit prompt gets a FRAMING lock block — we fix existing frames, never generate new framing"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 51a1c0cd-afeb-43d5-932c-8ccd923c6ee1
  modified: 2026-12-18T13:38:55.453Z
---

Artem 2026-12-18: «в нас завжди має бути фіксація кадру, ми поправляємо кадри, не генеруємо нові».

**Why:** home0170 pass 1 (MH170_aktorka_manekin_4k_v1, mannequin + sweater) came out reframed: ~1.8x zoom on the woman, pillarbox bars gone — unusable over the plate.
**How to apply:** every edit snippet (any shot, any pass) has a `FRAMING` block before STYLE: same field of view / image size / positions / camera path as Video 1, no zoom-in, crop, reframing, re-centering on the person or stabilisation, black side bars stay black at the same width, a far/small person stays far/small. AVOID adds "a zoomed-in or cropped frame, a closer framing than in Video 1". Also in skill `ai-video-edit` (section 4A step 2). Related: [[feedback-no-i2v-exact-frame]], [[seedance-take-x-squeeze]].
