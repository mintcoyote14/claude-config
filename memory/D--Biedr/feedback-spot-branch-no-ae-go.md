---
name: feedback-spot-branch-no-ae-go
description: "A spot/coordinator branch never tells a shot branch it may use AE (\"you hold the slot, go\"); only the main session 2027 gives \"go\""
metadata:
  node_type: memory
  type: feedback
  originSessionId: c22cf0c3-2928-4f2f-8c5b-f8cf7294e1b7
  modified: 2026-12-17T10:41:02.097Z
---

2026-12-17 (CHARCUTERIE): as spot branch I told char0130 "you have the slot, open v001 now" while 2027 had queued char0150 first. 2027: «only 2027 gives "go", otherwise two branches start at once».

**Why:** a hint from a coordinator looks like a slot grant; two branches in one AE collide.
**How to apply:** in messages to shot branches never grant, transfer or assume the AE slot, and don't ask branches to "tell the next one it can go"; say "ask 2027 for the slot" only. Related: [[feedback-ae-one-at-a-time]], [[feedback-ae-queue-via-main]].
