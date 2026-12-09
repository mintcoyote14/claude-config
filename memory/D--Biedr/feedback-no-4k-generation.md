---
name: feedback-no-4k-generation
description: Seedance generations stay at 1080p; 4K exists in Flow but producers say it is too expensive (Artem 2026-12-09)
metadata:
  type: feedback
---

Generate Seedance video at **1080p**, never 4K, and don't propose 4K tests. Flow's Seedance 2.5 base supports 480p/720p/1080p/4k (draft finalization to 1080p or 4K), and in edit mode Flow conforms the source to the generation resolution, so a 4K source only matters for a 4K generation.

**Why:** Artem 2026-12-09: «ми не генеруємо в 4к бо це дорого по словах продюсерів, зараз йдемо в 1080».
**How to apply:** source cuts stay 1920x1080 24 fps (from the 4K plates); every kept pass 1080p, no drafts as sources ([[feedback-video-draft-480]]). For more detail on a face or product use a ×2 crop from the 4K plate generated at 1080p and put back at 50 % under a mask.
