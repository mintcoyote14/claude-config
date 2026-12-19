---
name: orkan-flow-app
description: "Orkan-x Flow (Bartek's node app, .ofl docs): installed 0.1.23 (12-18), all conforming OFF, doc AP_003.ofl, 4K queue, 24 h download window; workflow in skill orkan-flow"
metadata:
  node_type: memory
  type: reference
  originSessionId: a6695d38-256b-4440-8f80-a3755bf9150c
  modified: 2026-12-19T14:22:33.958Z
---

"Orkan" = **Orkan-x Flow**, the studio's Electron node-canvas app (developer Bartek Dąbkowski), installed at `%LOCALAPPDATA%\Programs\orkan-x-flow`, installers in `X:\3d_storage\orkan-flow\releases`. Documents `.ofl` (gzip JSON); never edit an open .ofl. The central config `X:\3d_storage\orkan-flow\config\config-main-v2.json` holds credentials: never read it.

- Workflow (snippet → Flow board `localhost:8766/work` → Artem copies and pastes into Flow, runs Generate → takes): skill `orkan-flow` (source `D:\Claude\skills\orkan-flow`). Board and snippets live in `D:\Biedr\_tools` ([[flow-tools-on-d]]).
- Current doc: `X:\BiedronkaMojaMaWiecej2027_233050\production\PROJEKT_ORKAN\GRUDZIEN\AP_003.ofl` (since 12-17); new snippets take `doc` from the board settings.
- Job records: `%APPDATA%\orkan-flow\jobs\<id>\job.json` (sourceName = gen node, state, outputs). Don't delete the jobs folder by hand (Bartek 12-18).
- **0.1.23 (12-18):** Artem switched OFF every conform option (Seedance Edit Conforming: Oversize, Timing, Aspect; auto-conform references; Copy to TEMP). Flow sends sources as they are and only reports inputs over the limits; the draft-finalize fix is in.
- 4K jobs queue at BytePlus with a priority (0.1.21). Results, drafts included, must be downloaded within 24 h; Flow resumes pending jobs after a restart, so reopen it within that window. Finalize refuses a too-old draft.
- New/Open opens the doc in the current editor (12-17); the arrow opens a new editor. Old background windows caused the AP_002 "Save failed / EBUSY" lock.
- Flow MCP: Bartek is building it. Ask about it when the time comes, don't push. Until then our bridge stays read-only towards Flow (no .ofl edits, no config, no direct provider calls). Our notes for Bartek: `D:\Biedr\UWAGI_Flow_dla_Bartka.md` (Artem passes them on).

Related: [[feedback-seedance-gen-route]], [[feedback-check-flow-jobs-first]].
