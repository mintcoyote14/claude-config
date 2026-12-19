---
name: feedback-branch-hierarchy
description: Hierarchy main 2027 → spot branch → shot branch; new shot branches are started only by the spot branch, never by 2027
metadata:
  type: feedback
---

Artem 2026-12-18: «наступні шоти створюй в гілках спотів. ти - гілка споту - гілка шоту».

The hierarchy is: main session 2027 → spot branch (e.g. WIECEJ FISH, MOJA MA HOME CARE) → shot branch (e.g. fish0060 · WIECEJ FISH).
- When Artem wants a new shot, 2027 does not start the session itself. It messages the spot branch, and the spot branch starts the shot branch under itself.
- Shot branches are named like `<shot> · <SPOT>`.
- A sleeping spot branch is woken first and reads the digest.
- Since 12-18, autoMode rule 13 allows spot branches to start shot branches.

**Why:** 12-18 I started fish0060 from 2027 at the top level. Artem wanted it under FISH like in the other spots and deleted mine.
**How to apply:** for every new shot, message the spot branch with Artem's words and the facts I have. Never call start_session for a shot myself. Related: [[branch-wakeup-digest]], [[feedback-broadcast-active-branches-only]].

**Communication (Artem 12-18: «я конкретно в шоті працюю, якщо треба дати команду на всі шоти, то пишу в спот»):** the rules are in `D:\Biedr\_tools\branch_comm_rules.md`.
- Shots report only in their own window and message 2027 directly about AE. They send the spot one line at milestones.
- The spot forwards all-shots commands at once.
- No acknowledgement messages.
- 2027 does not repeat a shot's result to Artem. Pass it on only if it needs his decision or affects the whole project.
- **12-18, Artem «ти теж не читай все від гілок, тільки коли вони звернуться до тебе».**
  - The app's turn-end notes about other sessions ("finished a turn…") are not for me. I don't read them, relay them or comment on them; at most I note a waiting branch silently.
  - I act only on cross-session messages addressed to 2027: AE slot, SYNC LOCK/UNLOCK, rule questions.
  - Then I reply to that branch and give Artem one line, and only if it needs him.
- **12-18, Artem «якщо гілка має статус готово (done) то переходить в сплячку, поки не розбудимо».** A DONE branch gets no messages or broadcasts; it reads the digest on wake. As of 12-18 evening fish0060 and all HOME CARE shots are DONE and asleep.
