---
name: feedback-verify-agency-data
description: Biedronka agency data (offer table, price cards, legal, names) is unreliable; verify against previous delivery and X: before using
metadata:
  type: feedback
---

Biedronka: nothing that comes from the agency is trusted as delivered. Artem, 2026-12-30: «візьмемо за основу що в агенції працюють дуже тупі люди, вони постійно роблять помилки і взагалі не часто знають чого хочуть, тому їх інформацію треба перевіряти краще».

**Why:** the agency changes the offer table without notice, sends the old AI legal after a new one was agreed, drops products that were already made.

**How to apply:** before work starts on agency input (table row, price-card PSD, legal, product name, dates, limits), compare it with the previous delivery and with the files on X:; report every mismatch to Artem first, never silently correct it. Tool for the offer table: `py -I D:\Biedr\_tools\katalog_tasks.py` (checks + diff against the last run). Keep this wording out of anything colleagues or the agency may read (my reading of his remark: it is internal).
