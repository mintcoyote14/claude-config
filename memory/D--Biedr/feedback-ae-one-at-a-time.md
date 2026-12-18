---
name: feedback-ae-one-at-a-time
description: "Only one AE 2027 runs; spot branches use it strictly in turn, the main session hands out the AE slot"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-16T11:37:25.687Z
---

Artem 2026-12-16: «всі по черзі мають робити в ае». There is a single After Effects 2027 instance with the MCP; no second instance / resident agent (that would be his own decision).

**Why:** on 12-16 DAIRY could not start its per-shot split because FISH had a project open with unsaved changes; parallel AE calls from several branches would collide or lose work.

**How to apply:** the main session (2027) keeps the AE queue. A branch asks the main session for the AE slot, works, saves, closes its project (empty Untitled left open) and reports "AE free"; only then the main session hands the slot to the next branch. Nobody closes another branch's dirty project. The dirty=true flag appears after any MCP call even on an empty project — not real unsaved work; open with save=false. See [[feedback-shared-spot-project]].

**Enforced by the hook since 2026-12-16** (Artem: «роботи через мср треба ставити в чергу щоб агенти не перекривали одне одного»): `D:\_SCRIPTS_\_system\mcp_status_hook.js` PreToolUse denies any `mcp__aftereffects__*` call while another session's `mcp_status\<sid>.txt` is fresh (holder frees on its Stop/SessionEnd/UserPromptSubmit, or after 10 min without AE calls; a call still running counts 90 min). The denied session gets an «AE QUEUE» reason: wait / ask the main session, no retry loops. Log kind `wait` in events.log.

**Update 2026-12-18 (Artem, home0200): «не закривай проект, якщо нема на нього черги».** After AE work: save; if no other session is queued for AE, leave the project OPEN and report "AE free (project left open: <path>)"; close it (project.new save=false) only when someone is waiting for the slot.
