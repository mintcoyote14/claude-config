---
name: feedback-tech-renders-colour
description: "Technical AE renders (not to output: Seedance sources, prep plates) get another colour — a Purple TECH_ wrapper comp in folder TECH"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-08T12:54:01.837Z
---

Artem (2026-12-08): «технічні рендери, не в аутпут, відзначай іншим кольором».

The AE render queue shows each item in its comp's label colour, and render-queue items have no label of their own (scripting: `RenderQueueItem.label` is undefined). So a technical render (Seedance source from a comp, prep plate, anything not going to `output\`) is made from a wrapper comp:
- folder `TECH` (root, label 10 Purple), comp `TECH_<comp>_<what>` (e.g. `TECH_10_A003C028_src`), label 10 Purple, same size/fps/duration as the source comp, the source comp nested at 0, comment says it is a technical render and where the file goes;
- output = temp on D: (`D:\Biedr\_tmp\...`) or the shot's `source\` folder, never `output\`.
Releases to `output\` stay on the `_MASTER` comps (yellow IN PROGRESS / green DONE).

Nesting changes pixels by ≤2/255 (16 bpc rounding), visually identical.

**Start them myself** (Artem 2026-12-08: «технічні рендери сам пускай»): queue the TECH item and call `render.start` without asking; releases to `output\` still follow the normal rule (only on «випусти» / his word). Before starting, set the item's time span to the full comp (`timeSpanStart=0`, `timeSpanDuration=comp.duration`): the default follows the comp's work area (2026-12-08 a TECH render came out 94 fr instead of 144 because comp 10 has Artem's EDIT work area). Check the frame count after.

**Why:** in the render queue Artem must see at a glance which items are releases and which are technical.
**How to apply:** every render that is not a release. Related: [[feedback-ae-edit-project-only-ours]], [[file-names-t1a-output-per-category]], [[feedback-keep-render-queue]].
