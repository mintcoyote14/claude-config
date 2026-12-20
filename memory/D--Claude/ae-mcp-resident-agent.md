---
name: ae-mcp-resident-agent
description: AE MCP on the home PC (CM) runs through the resident agent so After Effects does not steal focus; how to revive it
metadata:
  node_type: memory
  type: reference
  originSessionId: 281e2937-24c9-4d95-b814-02ef663630db
  modified: 2026-12-19T18:31:30.939Z
---

Home PC (CM), 2026-12-19: `@kumoproductions/mcp-aftereffects` 0.3.3 (npx cache `D:\Cache\npm\_npx\6fba749ada058f41`). The agent stub sits in `%APPDATA%\Adobe\After Effects\27.0\Scripts\Startup\mcp-aftereffects-agent.jsx`.

How to check it is working: `npx -y @kumoproductions/mcp-aftereffects instances` must show `live <project>.aep`, and `ae_version_info` must return `agent.id` instead of `null`.

If no agent is live, run `_pipeline\mcp_agent_start.jsx`. Use a copy in `D:\Temp` (AfterFX `-r` silently fails when the path has spaces).

Run install/uninstall from the user's terminal (`run_in_terminal`). From this app's own shell, AppData may be an app-private copy.

`ae_version_info` marks the project dirty, so do not save after the check.

Instructions: `_pipeline\AE_AGENT_SETUP.md` (W-045). Reply sent as H-003. Still not verified: whether the agent loads by itself after an AE restart.
