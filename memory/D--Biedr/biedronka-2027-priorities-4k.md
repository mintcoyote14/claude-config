---
name: biedronka-2027-priorities-4k
description: "Weronika's spot priority (2026-12-07) and the decision to generate swaps at 2K/4K from camera-resolution plates (waiting for them)"
metadata:
  node_type: memory
  type: project
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-07T14:09:50.528Z
---

**Spot priority (Weronika, Teams 2026-12-07 14:41):** WIECEJ FRUITS VEGGIES, WIECEJ DAIRY, WIECEJ CHARCUTERIE, (MOJA MA) GROCERY. FISH and the rest come after. Artem's shots in the priority spots: DAIRY r057/r069/r075, GROCERIES r105/r111 (none of his in FRUITS VEGGIES / CHARCUTERIE per the 2026-12-07 breakdown).

**Resolution (Weronika + Artem, 2026-12-07 14:55–15:00):** the Full HD swaps garble pack labels (e.g. the cart in DAIRY A003C005). Agreed: work from the camera-resolution plates ("rozdzielczość kamerowa") and generate at **2K or 4K**; Artem waits for those plates. Current takes/previews are Full HD (ProResLT proxies). Other fallbacks Artem named: fix labels in compo, or generate zoomed-in crops (see ai-video-edit 4D crop/uncrop).

**Why:** labels must be readable for the client; 1080p Seedance can't hold small text.

**How to apply:** don't push new Full HD video swaps for label-heavy shots; when the camera plates arrive, cut sources from them and use Seedance 2.5 `resolution: "4k"` (base model supports 480p/720p/1080p/4k; draft 480p → finalize-draft at 4k). Work priority spots first. Related: [[biedronka-2027-production]], [[workflow-frames-first-2027]], [[ai-video-edit-pipeline]].
