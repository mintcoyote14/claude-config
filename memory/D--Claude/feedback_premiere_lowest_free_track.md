---
name: feedback_premiere_lowest_free_track
description: "Premiere — new clips/variants go on the lowest free track right above the current footage, never up on Video 7–9"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 281e2937-24c9-4d95-b814-02ef663630db
  modified: 2026-12-19T20:16:20.333Z
---

When placing new clips, graphics or variants in Premiere, put them on the lowest free video track(s) directly above the footage/current clip in that range — not on high tracks (Video 7/8/9), even if those are empty. Several variants stack on consecutive tracks starting just above the footage.

**Why:** Artem corrected this twice on the HR Camp edit (19.12.2026: "ти їх ставиш дуже високо", "не кидай ці плашки так високо"); high tracks make the timeline hard to read.

**How to apply:** before overwrite_clip/move_clip, list video tracks in the time range and pick the first empty one above the topmost occupied footage track.
