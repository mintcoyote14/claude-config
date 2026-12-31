---
name: ai-video-edit-pipeline
description: "Approved pipeline for AI edits of shot footage (AE section → 24 fps cut → Seedance edit in Orkan Flow, preferred, or Magnific → back in AE at 25 fps); since Flow 0.1.16 no manual assets; full steps in user skill ai-video-edit"
metadata:
  node_type: memory
  type: project
  originSessionId: 0f9cee4a-5bd4-4cf7-a901-9b0abc8a8a93
  modified: 2026-12-07T09:07:13.395Z
---

Artem approved (2026-12-01) the pipeline for changing things in live-action footage: AE project (ask him which one each time) → cut the section → encode 24 fps frame-for-frame (seconds×24+1) → Seedance 2.5 edit → take into the work folder → import in AE, conform 25 fps, layer over the original.

Two routes, **Flow preferred**: (A) Orkan Flow — Claude writes a snippet, Artem pastes it via the board's clipboard copy and generates; (B) Magnific Modify video on a board he names (ask which).

**Assets: since Flow 0.1.16 (2026-12-03) not needed** — Flow handles BytePlus's real-person rejection itself (built-in Seedance cache). Snippets carry local files; don't ask Artem to convert. **Flow 0.1.19 (2026-12-07) removed asset nodes entirely** (Artem: "Бартек це обійшов"); flow_clip ignores `"asset"` keys. Source and resolution rules: [[feedback-seedance-gen-route]] (Flow conforming is OFF since 12-18). Before 0.1.16 every file with a person had to be converted by hand.

Folders: put NOTHING into `offline\` for now (Artem 2026-12-01); 24 fps cuts, refs, takes → `X:\BiedronkaAITest_231450\vfx\shots\ai_video_edit\source\<TASK>_<clip>\`; finished tests and comparison mp4s → `output\<YYYYMMDD>\zmiana_ujec_testy\` when he says.

Flow takes: job record `%APPDATA%\orkan-flow\jobs\*\job.json` (sourceName = gen node, outputs[].path = output-N.mov) → copy with MD5 to the work folder.

Refs: few (2–3), the most accurate, best-quality images, matched to what the shot shows (angles/expressions as in the shot).

**Why:** the 24→25 trick keeps the take 1:1 with the plate; Flow is the studio's tool with accounting.

**How to apply:** load skill `ai-video-edit` (source `D:\Claude\skills\ai-video-edit`, junction in `~/.claude/skills`). Related: [[orkan-flow-app]], [[feedback-offer-ae-project-names]], [[feedback-ae-edit-project-only-ours]].
