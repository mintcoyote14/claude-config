---
name: feedback-wo2027-milestones-only
description: "WO 2027 doesn't read branch details: branches log milestones in offers\\plansza_status.md; WO handles pipeline, Katalog, general matters"
metadata:
  type: feedback
---

Artem 2026-12-21 to WO 2027: «не читай проміжні етапи гілок, ти вирішуєш загальні справи і пайплайн, контролюєш каталог, дрібниці я вирішу безпосередньо в гілці … супер короткий чек-звіт. нехай краще взагалі записують статус у файл, а ти будеш це контролювати якщо тобі буде треба».

**Why:** WO 2027 must not get overloaded with branch details; Artem settles small things in the branch himself.

**Changed 12-22 (Artem): branches report to WO 2027 at three points only, by one short message + a line in the status file: sent to the agency; still approved and copied to `Approved STILL` (one report); video released to `Approved VIDEO`. WO relays each to Artem in one line at most. This replaces the milestone list below.**

**How to apply:** plansza branches append one line per milestone to `D:\Biedr\_tools\offers\plansza_status.md` (STILL DONE · STILL IN OUTPUT · APPROVED + CARD · SHOT DONE · BLOCKED) and don't message WO 2027. When a branch's turn-end note arrives, don't open its transcript (no list_events); relay at most one line, only for a milestone or a block that needs Artem. Read the status file when a pipeline / Katalog decision needs it. WO 2027 keeps: card/pipeline, Katalog tasks, table rules, starting branches. Related: [[weekly-offers-2027-branches]], [[feedback-pipeline-pieces-to-fable]].

**Credits (Artem 12-21: «гілок буде багато, нам не треба спалити всі кредити»):** WO 2027 needs from branches only the milestone lines; on a branch turn-end note: no tool calls, at most one line to Artem if it is a milestone or a block. No rule broadcasts to every branch: the card changes, branches read it at their next start; a running branch gets one line only if the change breaks what it is doing now. New plansza branches start on Sonnet (`model` in start_session) unless Artem asks for Opus; brief = record id + «read cards\price_card_shot.md», nothing retold. Fable: findings into `notes\price_card_pipeline_observations.md`, messages only for decisions.

**Fable's credit analysis 12-21** (`notes\price_card_pipeline_observations.md` «Credit analysis…», tool `py -I D:\Biedr\_tools\session_cost.py`): cost = turns x context. Do: detach a plansza branch right after starting it (`mcp__ccd_session_mgmt__detach_session`; no turn-end notes, status only from the file); one branch per product AND per stage (stage B = new branch from record + status note, never resume the old one); WO restarts from its handover (`D:\Biedr\_tools\offers\account_switch_WO2027.md`) when its context passes ~150k; heavy looking (contact sheets, edit frames) only in a branch or subagent; briefs ask branches to batch independent commands and cut long outputs. Sonnet for stage A, Sonnet first for stage B too.


**Sidebar (Artem 12-21):** WO 2027 and all plansza branches sit in the sidebar section `BIEDR WO`; the WO session title starts with `#` so it stays at the top (Artem set it). Keep the `#` on every WO restart; file new plansza branches into `BIEDR WO` (move_sessions).

**Branch titles (Artem 12-21, for new branches only; existing ones keep their names):** plansza branches are named `W<NN><A|B> · <PRODUCT with Polish letters> · <WIĘCEJ|MOJA MA>`, e.g. `W01A · POMIDOR ŚLIWKOWY · WIĘCEJ`. Set the title when starting, file it into `BIEDR WO`.

**Hand over and stop (Artem 12-22: «ти забув що ти не контролюєш процес? передав на гілку і все»):** after starting a branch, tell Artem one line with the link. No to-do list, no questions about the shot, no status of the branch: the branch asks him itself.

**Review of finished branches (Artem 12-22: «як я роблю сесію в статус готово - дивися на нашу роботу з нею і роби висновки для себе щодо пайплайну»):** the one exception to "don't read transcripts". When a plansza session is finished, review it once: its `notes\<record id>_status.md` + the transcript through a subagent (Artem's corrections, rejected versions, wasted steps, blocks), then put the lessons into `cards\price_card_shot.md` / memory and tell Artem in a few lines. While a branch is still running, keep out. The sidebar "completed" mark is NOT visible to tools (reads as `idle`); visible = archived (`list_sessions` group `BIEDR WO`, `include_archived: true`) or his word «готово». Check for newly archived ones when he writes to WO. Reviewed so far: none.

**Model (Artem 12-22):** new plansza branches start on Sonnet 5.6 (`model: "claude-sonnet-5-6"` in start_session, not 5.5); he switches a branch to Opus himself, never suggest or do it.
