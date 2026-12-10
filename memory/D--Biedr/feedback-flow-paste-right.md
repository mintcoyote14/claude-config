---
name: feedback-flow-paste-right
description: "Flow board pastes snippets right of all nodes on the shot's category page (column mode), not where he looked"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-08T14:37:43.036Z
---

Artem (2026-12-08): pasted snippet nodes go "somewhere right of all nodes, but not far". Board setting `paste_at = column` (set via POST /api/settings); `free_origin` in flow_board.py picks the page from the snippet's `shot` (WIECEJ_DAIRY_r075 -> page "WIECEJ DAIRY 01"), x = right-most node + 200 (Artem 2026-12-10: 600 too far, "зменш до 200 пікс відступ"), y = top of the nodes within 1500 px of the right edge.

**Why:** "view" mode used the viewport of the page named in the snippet ("video edit"), while his DAIRY work lives on "WIECEJ DAIRY 01", so pastes landed in odd places.
**How to apply:** keep column mode; production snippets carry `shot`; positions come from the saved .ofl, so he should Ctrl+S in Flow before copying. Related: [[orkan-mcp]].
