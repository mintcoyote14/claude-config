---
name: feedback-per-shot-ae-projects
description: Each shot is worked in its own AE project PRODUCTION\<SPOT>\<shot>\compo\<shot>_AP_v001.aep (since 2026-12-16); shared spot .aep kept untouched; all files per shot
metadata:
  node_type: memory
  type: feedback
  originSessionId: a6695d38-256b-4440-8f80-a3755bf9150c
  modified: 2026-12-19T14:22:15.390Z
---

Since 2026-12-16 (Artem: «розбили композиції в ае по окремих шотах … але загальний проект щоб зберегли») every shot has its own project `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\<SPOT>\<shot>\compo\<shot>_AP_v001.aep` (name with `_AP` confirmed 12-16; colleagues' projects there stay without it). The shared `vfx\shots\2027\<CAMP>\<SPOT>\01_STYCZEN\compo\*_STYCZEN_AP_v00N.aep` stays as it is and is not edited any more.

- Split method: copy the shared project and delete the other shots' comps and footage (keeps takes that are not on layers); frame check against the shared one.
- Structure, start TC, EDIT IN/OUT, OUT comp, labels and TECH renders: `D:\Biedr\_tools\cards\shot_tech.md` (section AE; reference project home0200_AP_v001.aep). The long old text is archived: `D:\Biedr\_tools\_archive\ae_new_shot_project_rules.md`.
- Every file goes into the shot's PRODUCTION folder (Artem 2026-12-10): work files (24 fps cuts, TECH renders, intermediate takes) → `source\`, refs → `source\ref\`, accepted takes → `genai\`.
- Refs are read straight from their originals on X: (Artem 2026-12-10); only derived files (crops, padded packs, marked stills) are written into `source\ref\`.

**Changed 2026-12-30:** new shot projects have no `AP` in the name; next free version only for a new round, after the producer got the shot and corrections came back («не кожна прям зміна, а глобальна зміна після того як ми віддали продюсеру і отримали поправки»); inside a round save in the same file, never over the delivered version; see [[feedback-offer-ae-project-names]]; existing `_AP_` files stay.

**Why:** branches collided in shared projects; the shot folders are the delivery structure ([[delivery-rules-2027-shot-spot]]).

**How to apply:** open only the shot's own project; take the AE slot first ([[feedback-ae-slot-lock]]).
