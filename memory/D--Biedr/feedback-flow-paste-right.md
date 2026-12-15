---
name: feedback-flow-paste-right
description: "Flow board pastes a snippet right UNDER the latest snippet on the shot's category page (since 12-10 evening), not far right"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-08T14:37:43.036Z
---

Artem (2026-12-08): pasted snippet nodes go "somewhere right of all nodes, but not far". Board setting `paste_at = column` (set via POST /api/settings); `free_origin` in flow_board.py picks the page from the snippet's `shot` (WIECEJ_DAIRY_r075 -> page "WIECEJ DAIRY 01"), x = right-most node + 200 (Artem 2026-12-10: 600 too far, "зменш до 200 пікс відступ"), y = top of the nodes within 1500 px of the right edge.

**Why:** "view" mode used the viewport of the page named in the snippet ("video edit"), while his DAIRY work lives on "WIECEJ DAIRY 01", so pastes landed in odd places.
**How to apply:** keep column mode; production snippets carry `shot`; positions come from the saved .ofl, so he should Ctrl+S in Flow before copying. Related: [[orkan-mcp]].

**Update 2026-12-10 evening:** «дуже далеко вставляє ноди… роби прямо недалеко». He works at zoom ~3, where the screen shows only ~630 canvas px, so «right of all nodes» quickly runs off-screen (he had moved zmanekina v4 under v3 by hand). Now column mode STACKS: x = refs column of the right-most generator (gen x - 380), y = bottom of that column + 230 + 200; a copy made after Flow's last save stacks under that copy (last_paste.max_y). Old right-of-everything logic stays only as a fallback for pages with no generator.

**Update 2026-12-15:** AP_002 pages are short-named `WF 02` / `WD 02`; the full-name match failed, so FISH snippets fell back to the active page (WD 02, under DAIRY). `shot_page_match` now also accepts W/M + category initial; and the stack goes under the right-most generator of the snippet's own prefix (`WF80_`), not just any right-most one.
