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

If no agent is live, run `_pipeline\mcp_agent_start.jsx`. Use a copy in `D:\Temp` (AfterFX `-r` silently fails when the path has spaces).

Run install/uninstall from the user's terminal (`run_in_terminal`). From this app's own shell, AppData may be an app-private copy.

`ae_version_info` marks the project dirty, so do not save after the check.

2026-12-20 failure mode: the agent loaded at AE start (11:32), made ~527 ticks, then its scheduled task stopped while `$.global.AE_MCP_AGENT` stayed set. `instances` showed nothing, every call went the old `-r` way and AE popped up again. `mcp_agent_start.jsx` does nothing then (the global guard returns), so use `D:\Temp\mcp_agent_restart.jsx` (stops the old task, clears the global, re-evaluates the stub); best run by the user via File > Scripts > Run Script File. Always call npx with the same spec as the config (no `@0.3.3`): with `@0.3.3` `agent-status` falsely says "stale" because that is a different npx cache folder (a07a… vs 6fba…). A second AfterFX.exe without a window is the Premiere Dynamic Link server.

Instructions: `_pipeline\AE_AGENT_SETUP.md` (W-045). Reply sent as H-003. Still not verified: whether the agent loads by itself after an AE restart.

2026-12-21: died again (instances empty, AE popped up on every call). Fixed without the user: copy `D:\OneDrive - STUDIO PRODUKCYJNE ORKA Sp. z o.o\Claude\mcp_agent_start.jsx` (current copy of the instruction `AE_AGENT_SETUP.md` lives in the same folder) to `D:\Temp\mcp_agent_start.jsx`, then `ae_do eval.run` with `$.evalFile(...)` on it: one last pop-up, then `instances` showed `live`.
