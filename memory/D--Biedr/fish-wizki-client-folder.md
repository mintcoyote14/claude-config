---
name: fish-wizki-client-folder
description: "Artem 2026-12-10: Marinero shrimp ref from client\\WIECEJ\\WIZKI_FISH; salmon from MARINERO 65109905438963 (client PSD too mixed); never delete a pasted ref"
metadata:
  node_type: memory
  type: project
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-10T13:48:35.460Z
---

Artem 2026-12-10: for WIECEJ FISH products, the shrimp (krewetki) ref comes from `X:\BiedronkaMojaMaWiecej2027_233050\client\WIECEJ\WIZKI_FISH\`.
- Krewetki: `18348872448747.jpg` there is Weronika's upright copy (1640x2658), updated 12-10 14:41.
- Łosoś porcja rodzinna (breakdown "wizka T48B"): NOT the client `CEN_LOSOS_PORCJA.psd` (Artem: "на псд все дуже змішане" — a promo board, pack ~270 px). Use `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\WIZKI_PNG_PSD\MARINERO\65109905438963.jpg` (padded copy `FR80_marinero_losos_65109905438963_pad.jpg` in `PRODUCTION\WIECEJ_FISH\fish0080\source\ref`). Artem: any pack photo is fine as long as it is the right product and works for generation.

**Why:** Weronika checks packs against the client folder; a pasted Flow node breaks if its ref file is moved or deleted (12-10: I deleted the padded salmon copy after Artem had pasted v2 -> ENOENT in Flow).
**How to apply:** never delete or rename a ref file once its snippet may be pasted; take FISH shrimp refs from that folder, straight from X:; derived crops go to the shot's `source\ref`. Weronika 12-10: on the shrimp tray the words KREWETKI / BIAŁE / GOTOWANE run along the LONG side. Related: [[packshot-rules-2027]], [[feedback-per-shot-ae-projects]].
