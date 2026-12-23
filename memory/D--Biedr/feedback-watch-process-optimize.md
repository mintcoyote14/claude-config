---
name: feedback-watch-process-optimize
description: Artem 12-19 — 2027 watches the workflow and proposes optimizations; log in D:\Biedr\_tools\optimization_log.md, top 1-3 in the morning note, no extra scheduled runs
metadata:
  type: feedback
---

Artem 2026-12-19: «контролюй процес нашої роботи і пропонуй методи оптимізації».

**Why:** credits and speed. Frictions (round trips, blocks, manual steps, repeated mistakes) cost more than the work itself.

**How to apply:**
- While coordinating, log each friction with a proposal in `D:\Biedr\_tools\optimization_log.md` (status: proposed / accepted / done / rejected).
- Bring the top 1–3 open proposals to Artem at the daily restart / morning note. Bring an urgent one at once.
- Don't add recurring scheduled reviews beyond the one daily morning check Artem allowed on 12-20 (below): they cost credits.
- Related: [[feedback-branch-hierarchy]].

**2026-12-20, standing task for the Fable session "pipeline-review" (id = the single line of `D:\Biedr\_tools\fable_id.txt`, it changes at every restart):** Artem: «твоє завдання - далі стежити і оптимізовувати мої пайплайни і роботу». That session keeps the role after the 12-19 review: on each of his turns there, look at what changed since the last look (`D:\Biedr\_tools`: cards, handover, corrections lists, notes, `optimization_log.md`, hook log `D:\_SCRIPTS_\_system\mcp_status\events.log`), fix pipeline scripts itself (backup in `_tools\_backup`, tests, exit codes kept), and pass rule / card / handover changes to 2027 (id in `D:\Biedr\_tools\2027_id.txt`). 2027 keeps logging frictions as before. Scope confirmed the same day: «так, працюй ширше, на всі роботи» (all his work, not only Biedronka 2027).

**Daily morning check (Artem 2026-12-20: «можеш раз вдень зранку перевіряти зміни»):** one check a day, in the morning, in the pipeline-review session. It runs at 08:30 (Artem: «на 8-30 став»): a session-only CronCreate job, cron `0 8 * * *` because the scheduler adds a 30 min per-job delay (check the reported "Next run"): it is lost when the app or the session restarts and expires after 30 days, so at the first turn of a day check `CronList` and re-create it if missing. Report short: what changed, what was fixed, top 1-3 proposals.

**Environment fact (Artem 12-20):** «у нас компи завжди включені і не йдуть в сплячку. я просто блокую свій коли виходжу з роботи». Scheduled and background jobs keep running at night and while he is away; he only locks the screen.

**What "optimize" means (Artem 2026-12-20):** «твоя задача - оптимізація процесів. тобто все що можна вивести в доки і скрипти». Every step sessions repeat by hand becomes a script; every rule or how-to that gets re-explained in chats becomes a card / doc. Judge a proposal by that: does it move work out of conversation into a file or a tool. 2027 passes new pipeline pieces to this session when they form (first one: weekly offers via the ORKA Katalog, `D:\Biedr\_tools\cards\weekly_offers_sources.md`).

**Restart of the pipeline session (Artem 2026-12-21: «Перезапускай»):** the pipeline session is restarted from `D:\Biedr\_tools\fable_handover.md` whenever its context passes ~150k (measured 12-21: at 370k every step cost about four times a fresh one; 19.3M units on 12-20). The handover holds the role, the limits, the open items and the full prompt of the 08:30 morning check; the new session re-creates the CronCreate job from it. Update the handover before each restart; the session that started the new one detaches it (`mcp__ccd_session_mgmt__detach_session`) so it is not woken by turn-end notes.
