---
name: feedback-pipeline-pieces-to-fable
description: "When a new pipeline piece is being formed (new workflow, tool, Katalog feature, rule set), 2027 passes the info to Fable, the pipeline-optimisation session"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5e58ac08-cb66-4fe4-9661-b6544445b16b
  modified: 2026-12-21T18:37:39.722Z
---

Artem 2026-12-20: «фейбл займається оптимізацією, тому варто переказати подібну інформацію, коли ми формуємо пайплайн» (after the weekly-offers / ORKA Katalog branch was started).

**Why:** Fable (session «Fable Pipeline», id = the single line of `D:\Biedr\_tools\fable_id.txt`, it changes at every restart, BIEDRONKA 2027 section) reviews and optimises the whole Biedronka 2027 pipeline; it can only connect new pieces to records, tools and branches if it knows about them.

**How to apply:** whenever 2027 starts a branch or writes rules for a NEW kind of work (e.g. weekly offers via the Katalog, a new output scheme, a new tool), send Fable one message with the source file paths and what the piece is; ask for pipeline-side proposals. Not for routine shot corrections or status.

**Shot branches never message Fable directly** (Artem 2026-12-21: «ні, основним двом 2027, інші вже їм звітують»). Only the two main 2027 sessions talk to Fable; a shot branch puts findings in its notes and reports to 2027 (id in `D:\Biedr\_tools\2027_id.txt`, cases in `cards\shot_tech.md`). Related: [[feedback-watch-process-optimize]], [[orka-katalog-naming]].
