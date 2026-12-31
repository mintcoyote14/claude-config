---
name: feedback-new-node-version-per-change
description: "Flow node already reported ready: a new round of Artem's changes = new version vN+1, never edit the old node"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1fd0e57d-cf6a-4a30-b1e7-b571cef10323
  modified: 2026-12-31T08:53:00.789Z
---

Once a Flow node was reported to Artem as ready, his next change goes into a new node vN+1, even if vN has no takes yet (Artem 12-31, plansza WIZKI_KONSERWY: «зроби в3, чому ти в2 поправляєш»).

**Why:** he treats a reported node as a fixed version; this overrides the flow-cli.md line about folding notes into an ungenerated snippet.

**How to apply:** copy to the next version number, `flow_cli.py put`, leave the old node as it was.
