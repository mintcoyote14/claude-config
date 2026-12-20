---
name: feedback_magnific_results_in_lists
description: "On Magnific boards, wire new generators into a List node so results are collected there; the user reviews variants in lists"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 281e2937-24c9-4d95-b814-02ef663630db
  modified: 2026-12-19T19:45:39.008Z
---

When generating variants on a Magnific board, always connect the generators to a List node (one list per shot or task, with a clear name) **before** running them. Name the generators clearly, e.g. `SH01 START swim A`.

**Why:** On 2026-12-19 (HR Camp), the user stopped a run with "в списках" and asked for the results to be laid out on the board so they could look at them.

**How to apply:** Put the generators in a row and place the List to their right ([[feedback_board_spacing_for_picks]]). Connect the output to the list's `images` input. Run only after that, then give the user the board link. This builds on the rule that an edit reuses the same generator ([[feedback_magnific_blocks_panels]]).
