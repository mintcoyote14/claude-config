---
name: feedback-branch-collect-handover-at-end
description: "Branches collect pipeline info in their own summary note and hand it to 2027 / WO 2027 once at the end, not message by message"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 40b6b5d4-31db-4663-99f1-adb64b6a7a39
  modified: 2026-12-20T16:44:31.029Z
---

A branch does not ping the main / control branch with each rule or finding. It collects everything (rules from Artem, measured facts, frictions, costs) in its own notes file and hands it over ONCE at the end of the task. Artem 2026-12-20 (price-card branch): «в 2027 передавай всю інфу в кінці, зараз поки її збирай по нашому пайплайну, щоб не сіпати головну гілку лишній раз».

**Why:** every cross-session message starts a turn in the main branch and interrupts its work.

**How to apply:** keep a running section in the branch's summary note (e.g. `D:\Biedr\_tools\notes\WIZKI_KAWA_CAFE_DOR_plansza_summary.md`); frictions for Fable go into `D:\Biedr\_tools\notes\price_card_pipeline_observations.md` («From the branches»), no message. Send one message with the note path when Artem says the task is done (or asks for the handover). Blockers that stop the work are the only exception. Related: [[feedback-pipeline-pieces-to-fable]], [[feedback-branch-hierarchy]].
