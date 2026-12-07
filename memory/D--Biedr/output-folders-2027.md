---
name: output-folders-2027
description: "Biedronka 2027 production renders go to output\\<WIECEJ|MOJA_MA>\\<SPOT>\\<YYYYMMDD>\\ (Weronika, 2026-12-07)"
metadata:
  node_type: memory
  type: project
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-07T11:18:59.708Z
---

Weronika (Teams, 2026-12-07): every shot released to X: output goes into the campaign folder, then the spot folder, then a folder with **today's date**:
`X:\BiedronkaMojaMaWiecej2027_233050\output\WIECEJ\<SPOT>\<YYYYMMDD>\` and `X:\BiedronkaMojaMaWiecej2027_233050\output\MOJA_MA\<SPOT>\<YYYYMMDD>\`.

Spot folders that already exist (use these exact names, don't invent new ones):
- WIECEJ: CHARCUTERIE, DAIRY, FISH, FRUITS_VEGGIES, MEAT
- MOJA_MA: FROZEN, GROCERIES, HOMECARE, PROMO_MECHANIZM, SNACKS_BEVERAGES_SWEETS (the breakdown sheet DRINKS_SNACKS = this folder; PROMO = PROMO_MECHANIZM)

Date format YYYYMMDD, as in the older `output\<YYYYMMDD>` folders (e.g. 20261207). The date folder is created on the release day; an existing one is reused, never overwritten.

**Why:** the team collects released shots per spot; the loose `output\<YYYYMMDD>` folders at the root were for tests.
**How to apply:** for every render queue / release of a production shot (AE output module path, copies for colleagues), build the path this way. Before writing, list the folder (X: rules). Related: [[biedronka-2027-production]], [[feedback-full-paths]].
