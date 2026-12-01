---
name: feedback-video-batch-one
description: Video generator nodes (Seedance) start with batchCount 1; more takes only when Artem asks
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-01T14:57:12.822Z
---

Video nodes (Seedance in Orkan Flow) go out with `batchCount: 1` for the first round. Stills stay at 3 takes.

**Why:** Artem (2026-12-01) after a 3-video card with 2 takes each: "наступного разу став по 1 генерації відео на початок".

**How to apply:** every new `seedance-*` gen in a snippet → `"batchCount": 1`; raise it only on request or for a re-run of a shot that already works. Related: [[packshot-rules-2027]], [[feedback-flow-nodes-merge]].
