---
name: seedance-add-person-reframes
description: "Seedance edit that adds a person next to the plate actor can move him and reframe (A032C004 left v2: x1.23, no plate match)"
metadata:
  node_type: memory
  type: project
  originSessionId: 76fd5ab5-5820-4e94-8f4e-0872e0acff4c
  modified: 2026-12-19T16:45:49.309Z
---

A032C004_261217PU (2026-12-19): the Seedance edit that added the grandmother shoulder to shoulder in a tight frame moved the plate man aside and reframed the whole shot (~x1.23 tighter). The FRAMING lock and "the man does not move" in the prompt did not stop it. The take `MGA32_babcia_left_vid_v2_final4k` does not match the plate at any scale (corr < 0.65), so it went into AE as the full frame at 100 % with a `bars` mask. Artem approved it that way.

**Why:** an added person needs room the plate doesn't have; Seedance makes room by recomposing. Measured v2 (right side) was +3 % and compositable; left v1/v2 were not.
**How to apply:** after every add-a-person take, measure scale/offset vs the plate before planning a composite (bg template match). If it doesn't match, tell Artem it's a full-AI frame, not an overlay. Related: [[feedback-seedance-gen-route]], [[feedback-seedance-no-conflicting-refs]].
