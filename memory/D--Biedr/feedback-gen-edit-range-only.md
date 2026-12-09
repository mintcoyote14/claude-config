---
name: feedback-gen-edit-range-only
description: "Seedance sources = edit range + small margin (min 4 s), not the whole grading file with handles; save generation length wherever possible"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-09T12:27:45.841Z
---

Generate only the part of the shot that is in the edit, plus a small margin. Shortest valid Seedance length that covers it: 97 fr (4 s), 121 (5 s)…

**Why:** Weronika, Teams 2026-12-09 13:10, to Jędrzej, Artem, Pavel, Michał: check which phase of the shot is in the edit and don't generate 12-second takes needlessly; a margin is fine, but don't overdo it. Artem the same day: «де можеш - заощадь».

**How to apply:**
- Grading plates (`grading\20261208\*_4K`) carry 1 s handles on each side, so the edit range is plate frames 25 … len−26. Centre the s×24+1 window on that range.
- This overrides the 2026-12-08 «whole grading file incl. handles» source rule in [[biedronka-2027-priorities-4k]].
- For a chained pass (product pass 2 from the mannequin take), trim the previous take the same way instead of using the whole take. This overrides [[feedback-chain-whole-take]] when the trim saves at least one 24-frame second.
- Note the start frame S in the snippet; in AE the take goes in at S/25 s.
- Takes already made stay as they are.
