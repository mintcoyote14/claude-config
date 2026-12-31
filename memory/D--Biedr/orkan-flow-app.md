---
name: orkan-flow-app
description: "Orkan-x Flow 0.1.27: how sessions work with it now (CLI + skill), what only Artem clicks, job records, standing habits"
metadata:
  node_type: memory
  type: reference
  originSessionId: a6695d38-256b-4440-8f80-a3755bf9150c
  modified: 2026-12-19T14:22:33.958Z
---

"Orkan" = **Orkan-x Flow**, the studio's Electron node app (developer Bartek Dąbkowski), installed at `%LOCALAPPDATA%\Programs\orkan-x-flow`, installers in `X:\3d_storage\orkan-flow\releases` (Artem installs). Documents `.ofl`: never edit the file. The central config `X:\3d_storage\orkan-flow\config` holds credentials: never read it.

- **How we work with it (since 12-23, CLI 0.1.27 on 12-30):** skill `orkan-flow` (source `D:\Claude\skills\orkan-flow`) and `D:\Biedr\_tools\flow_cli.py`. A session puts its node set on its page; the old «snippet → Artem copies and pastes» route and the paste-position logic are gone.
- **Artem's clicks only:** Generate / Regenerate, Finalize, Save, Approve, open in Flow. No session starts a generation, drafts included (Artem 12-30).
- **Job records:** `%APPDATA%\orkan-flow\jobs\<id>\job.json` (sourceName = gen node, state, outputs). Read only, never clean the folder (Bartek 12-18). The finalize job is named «Finalize Draft» and links to its draft by `plan.context.draftTaskId`.
- **Settings:** every conform option OFF (Artem, 0.1.23). Results, drafts included, must be downloaded within 24 h; Flow resumes pending jobs after a restart.
- **Document:** take it from the shot record / board settings, never from an old snippet (12-15: nodes landed in an old document). Production `AP_00x.ofl`, offers `AP_OFERTY_W<NN>.ofl`.
- **Pending set = same version (Artem 2026-11-30):** while vN has not been generated, new fixes go into that same vN; vN+1 only after vN ran.
- **He runs and re-runs nodes himself (12-15/12-16):** read the state (`flow_cli.py state`, job records) before answering; never ask whether he will run a node; tell him about new takes and failures unasked. A take he deleted is gone: do not link or copy it.
- **No assets talk (Artem 12-07):** do not raise Flow assets or the BytePlus «real person» rejection unless a job fails with that error.
- Notes for Bartek go through Artem.

Related: [[flow-tools-on-d]], [[feedback-seedance-gen-route]], [[feedback-snippet-batch-one]].
