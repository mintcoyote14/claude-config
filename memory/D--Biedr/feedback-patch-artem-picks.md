---
name: feedback-patch-artem-picks
description: "Patch fix: Artem picks/cuts the patches; give a flat PSD, import into AE as one file (footage), never as a composition"
metadata:
  node_type: memory
  type: feedback
  originSessionId: f1318437-c93e-412b-b47e-f89677efe161
  modified: 2026-12-22T17:08:51.573Z
---

For a 1:1 label patch fix Claude does not cut patches. It makes a flat PSD of the picked take, puts it into AE as a single file (footage, not a composition, no own patch layers); Artem chooses and cuts the patches, Claude then works with his patches.

**Why:** Artem, 2026-12-22 (gouda), after I cut three patches myself and imported a layered PSD as a composition.

**How to apply:** same as card step 4a. [[feedback-psd-import-retain-layer-sizes]] is for design PSDs, not for this patch still.
Patches are all done in Photoshop inside that PSD; AE only picks up the saved changes (reload footage). Once copied to X:, never overwrite that PSD (Artem 2026-12-22).
After patches Artem may also colour-correct inside the same PSD; the release is exported from that saved PSD with the corrected colour. Claude does not grade it (2026-12-22).

**One snippet (Artem 2026-12-31):** «поправки патчів робимо одним сніпетом»: all patches of a shot, and each round of corrections, in one snippet with a node per patch.

**1 take first (Artem 2026-12-31):** «робимо поправки патчів спочатку по 1 генерації, воно заазвичай добре працює»: batchCount 1 per patch, more only where it failed.
