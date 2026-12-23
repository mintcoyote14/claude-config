---
name: feedback-take-in-final-not-draft
description: Takes into AE = the 4K finalize; never pass take_in --draft unasked; finalize jobs are named «Finalize Draft»
metadata:
  node_type: memory
  type: feedback
  originSessionId: 64f67aaf-76ab-4151-bbc8-2ff68d294ec7
  modified: 2026-12-21T18:25:41.899Z
---

Artem 2026-12-21 (A016C021): «а ти чого затягнув драфт а не 4к?» I had passed `take_in.py --draft` and missed the finalize.

**Why:** Flow names the finalize job «Finalize Draft» (sourceName), not after the gen node; it links to the draft only via `plan.context.draftTaskId` = the draft job's `requestId`. A grep for the node name in `jobs\*\job.json` misses it. take_in.py finds it by itself.

**How to apply:** run `take_in.py <node>` without `--draft` (it picks the finalize when one exists; dry-run shows «Finalized draft: using …»). Use `--draft` only when Artem asks for the draft. When listing takes, also check «Finalize Draft» jobs. See [[feedback-ae-take-import-checklist]], [[feedback-check-flow-jobs-first]].
