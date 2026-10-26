---
name: feedback_prompt_discipline
description: "How to write Magnific/Nano Banana prompts for Artem so they work — short, one change per iteration, no stacked refs"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-10-26T11:01:36.059Z
---

Artem told me (2026-10-26) to re-check my prompting skills because results were poor. Rules to apply (from nano-banana-prompting, camera-shot-language, ai-patch-retouch):

- Keep prompts SHORT: one paragraph of scene, then camera recipe in this order: height/angle → shot size → lens → light/mood. No stacks of competing terms ("cinema camera, vintage prime, halation, grain…"); never contradicting lens/DoF terms.
- Change ONE variable per iteration (angle OR plate position OR room), not several at once.
- Edits: use the patch form — "Change only X. Result: … Keep everything else exactly the same." A second reference image (e.g. the master shot) pulls its camera angle/composition into the edit; for angle-sensitive edits drop it or state the camera explicitly.
- Fewer refs per node (Pro: 6 object + 5 character + 3 style); look refs (interior/grade/food style) are STYLE refs, not objects.
- Tall pack/bag refs and "full-frame without black bars" phrasing correlated with black side bars; bag shown in MASTER keeps reappearing big.
- Artem's direction habits: scenes of one spot must be linked (same room via a MASTER frame) but each shot needs a clearly different camera angle so it reads in the edit; leave clean calm side zones for supers; no packs; packaging lies flat if shown.

**Why:** rounds 1–3 were too long, changed many things per run, and used 5–7 refs. **How to apply:** all further scene prompts for [[biedronka-wiecej-charcuterie]].
