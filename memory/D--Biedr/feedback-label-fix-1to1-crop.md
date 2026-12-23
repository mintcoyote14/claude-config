---
name: feedback-label-fix-1to1-crop
description: "Garbled logos/labels after a Biedronka generation -> spot fix with the Castorama 1:1 crop method, not a new full-frame pass"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-11T11:30:52.227Z
---

Artem, 2026-12-11 (fish0080 freezer fill): «прочитай у гілці касторама метод поправок стілок 1:1» → «це якщо під час генерації попливуть логотипи і написи, тобто точкова правка».

The method is in skill `castorama` §4–6 and `ai-patch-retouch`:
1. Cut a fixed-size 1:1 square around the broken label (it fills 60–70 % of the square).
2. Edit only that crop. Prompt segments: Edit the input photo / Change only / References / Change / Keep unchanged / Look.
3. Put it back in place, align with Difference, open only the label with a mask.
4. One fix per pass; if it fails, rewrite the whole prompt.

**Why:** Piotr's rule is that labels must be 100 % readable ([[review-rules-piotr-20261211]]). A spot fix keeps the rest of the generation, where a new full pass would drift.

**How to apply:**
- Generate stills normally (full frame).
- If a pack logo or label comes out garbled, offer a 1:1 crop spot-fix snippet for just that label, with the real pack photo / wizka as the reference.
- Don't use it by default as the main generation route.

**Plansza stills (Artem 2026-12-22, evening, replaces the same day's «small print does not block»):** «перед відправкою до агенції треба звіряти чительність логотипів і дрібних написів на візках. якщо щось поплило - робити патч поправку». Check logos and small print at 1:1 against the wizka before the still goes to output; anything garbled = 1:1 patch fix. Never warp the packshot label by eye or script. Steps: `D:\Biedr\_tools\cards\price_card_shot.md` step 4a. Who does what (Artem 12-22, final): branch = check, flat PSD, PSD into AE as footage, takes all his patches (squares 1:1, Smart Objects) into 1:1 nodes, puts the generations into the same Smart Object fitted to its size; Artem = cuts the patches, runs the nodes, adjusts and saves the PSD.
