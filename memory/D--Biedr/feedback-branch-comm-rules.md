---
name: feedback-branch-comm-rules
description: Biedronka 2027 branch communication (Artem 12-18) — shots report only to Artem; spot never repeats shot milestones; no ack messages; file D:\Biedr\_tools\branch_comm_rules.md
metadata:
  node_type: memory
  type: feedback
  originSessionId: 38b1c285-b789-462c-ba43-cd219ebedaca
  modified: 2026-12-18T15:08:44.895Z
---

Artem 2026-12-18: «оптимізуй комунікацію між гілками. я конкретно в шоті працюю, якщо треба дати команду на всі шоти, то пишу в спот». Full rules: `D:\Biedr\_tools\branch_comm_rules.md` (hierarchy 2027 → spot → shot).

- Shot branch: acts on Artem's commands in its own window and reports to him there. It writes to 2027 directly only about the AE slot, sync conflicts or rule questions. It sends the spot ONE line, and only at milestones: take in AE, _out/preview released, DONE, blocked.
- Spot branch (me as coordinator): forwards Artem's all-shot commands to active shots at once; sleeping shots get them on wake. It does NOT repeat shot milestones to Artem or 2027, and messages 2027 only about spot-level changes (new edit or breakdown, new shot, shot out of the edit, spot-wide problem). It starts new shot branches.
- Everyone: no acknowledgement messages, one message per event to the one branch that needs it. First line = shot/spot code + topic. Between branches English and short, to Artem Ukrainian.

**Why:** Artem works inside each shot window; relays and acks doubled his reading and burned limits.

**How to apply:** when a shot note arrives, don't retell it to Artem unless it needs his decision from outside the shot. See [[feedback-broadcast-active-branches-only]], [[branch-wakeup-digest]].
