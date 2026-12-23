---
name: ae-mcp-resident-agent
description: AE MCP on the home PC (CM) runs through the resident agent so After Effects does not steal focus; how to revive it
metadata:
  node_type: memory
  type: reference
  originSessionId: 281e2937-24c9-4d95-b814-02ef663630db
  modified: 2026-12-20T14:22:56.003Z
---

Home PC (CM), 2026-12-19: `@kumoproductions/mcp-aftereffects` 0.3.3 (npx cache `D:\Cache\npm\_npx\6fba749ada058f41`). The agent stub sits in `%APPDATA%\Adobe\After Effects\27.0\Scripts\Startup\mcp-aftereffects-agent.jsx`.

How to check it is working: `npx -y @kumoproductions/mcp-aftereffects instances` must show `live <project>.aep`, and `ae_version_info` must return `agent.id` instead of `null`.

If no agent is live, run `<OneDrive>\Claude\mcp_agent_start.jsx` (moved out of `_pipeline` on 2026-12-21, W-059). Use a copy in `D:\Temp` (AfterFX `-r` silently fails when the path has spaces).

Run install/uninstall from the user's terminal (`run_in_terminal`). From this app's own shell, AppData may be an app-private copy.

`ae_version_info` marks the project dirty, so do not save after the check.

2026-12-20 failure mode: the agent loaded at AE start (11:32), made ~527 ticks, then its scheduled task stopped while `$.global.AE_MCP_AGENT` stayed set. `instances` showed nothing, every call went the old `-r` way and AE popped up again. `mcp_agent_start.jsx` does nothing then (the global guard returns), so use `D:\Temp\mcp_agent_restart.jsx` (stops the old task, clears the global, re-evaluates the stub); best run by the user via File > Scripts > Run Script File. Always call npx with the same spec as the config (no `@0.3.3`): with `@0.3.3` `agent-status` falsely says "stale" because that is a different npx cache folder (a07a… vs 6fba…). A second AfterFX.exe without a window is the Premiere Dynamic Link server.

Instructions: `<OneDrive>\Claude\AE_AGENT_SETUP.md` (W-045; moved from `_pipeline` on 2026-12-21, W-059). Reply sent as H-003. Verified 2026-12-21: after an AE restart the agent loaded by itself.

2026-12-21: died again (instances empty, AE popped up on every call). Fixed without the user: copy `D:\OneDrive - STUDIO PRODUKCYJNE ORKA Sp. z o.o\Claude\mcp_agent_start.jsx` (current copy of the instruction `AE_AGENT_SETUP.md` lives in the same folder) to `D:\Temp\mcp_agent_start.jsx`, then `ae_do eval.run` with `$.evalFile(...)` on it: one last pop-up, then `instances` showed `live`.

2026-12-21 23:49: agent dead again, last heartbeat 31 s after AE start, about when a project was opened (cause not proven; likely `app.open`). Practice: right after opening a project through MCP, eval `D:/Temp/mcp_agent_start.jsx`; if AE pops up, first check `npx -y @kumoproductions/mcp-aftereffects instances`.

**22.12:** AE still jumped to the front because the agent died after opening a project. The home hook was the old version without the watchdog; replaced with `D:\_SCRIPTS_\_system\mcp_status_hook.js` (restarts a dead agent before an AE call). Old copy: `mcp_status_hook_before_20261222.js` next to it. A heartbeat of `ae-*` older than ~20 s = dead.

**23.12, root cause fixed (CM):** opening a project cancels the agent's repeating `scheduleTask`. `D:\_SCRIPTS_\_system\mcp_agent_start.jsx` now replaces it with a self-renewing chain of one-shot tasks (survives `app.open` from MCP and from outside, tested). `%APPDATA%\Adobe\After Effects\27.0\Scripts\Startup\mcp_agent_keepalive.jsx` loads it at every AE start (written from inside AE, so not app-private). Hook retry 3 min -> 30 s. Test: AE restart + open + 4 calls, AE in front 0 times. Old versions: `D:\Temp\mcp_fix_backup`. Not done on the work PC (D326). If AE is closed, the first MCP call still starts an AfterFX; start AE first.
