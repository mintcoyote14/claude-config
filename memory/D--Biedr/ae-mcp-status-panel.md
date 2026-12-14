---
name: ae-mcp-status-panel
description: "Docked AE panel \"MCP Status\" (red/green agent dot, tasks, log) + click/focus guard; fed by Claude Code hooks in ~/.claude/settings.json"
metadata:
  node_type: memory
  type: project
  originSessionId: 58d7c0ef-95c1-4f6f-9e6c-9880571643fe
  modified: 2026-12-14T14:45:25.415Z
---

Built 2026-12-09 for Artem: dockable AE panel **MCP Status** (Window > MCP Status.jsx in AE 2027) shows whether a Claude agent is working in After Effects.

- Panel: `D:\_SCRIPTS_\_system\mcp_status.jsx`, loader `_system\loaders\MCP Status.jsx` (copied to `%APPDATA%\Adobe\After Effects\27.0\Scripts\ScriptUI Panels`).
- Hook: `D:\_SCRIPTS_\_system\mcp_status_hook.js` (node), registered in `C:\Users\a.popyk\.claude\settings.json` (PreToolUse/PostToolUse on `mcp__aftereffects__*`, plan tools; Stop/SessionEnd/UserPromptSubmit clear). State files in `_system\mcp_status\` (gitignored).
- Guard: `mcp_guard.ps1` started via `mcp_guard_start.vbs` with `system.callSystem` (Artem chose callSystem over File.execute to avoid AE's "executing files" prompt). Red film over AE + returns focus when MCP pops AE to front; double-click film unlocks; runs while `guard.on` exists.

- Files are path-independent (hook uses __dirname, guard $PSScriptRoot, loader sets $.global.__mcpStatusRoot). Pixel mascot frames in `_system\mcp_status_art` (make_frames.ps1).
- Kit for colleagues: `_system\mcp_status_kit\` (install.ps1 / uninstall.ps1 / make_kit.ps1 -> MCP_Status.zip). Rebuild the zip after any panel change.

- Since ~2026-12-11 the org policy (`~/.claude/remote-settings.json`) has `allowManagedHooksOnly: true`, so the personal hook does not run and the panel stays green. Artem asked the admin (Polish email, 12-14) to add it as a managed hook; never work around the policy. Policy changes are watched by task "Claude policy watch" -> `D:\_SCRIPTS_\_system\policy_watch\` (CHANGES.log, snapshots gitignored).

**How to apply:** when Artem reports panel/guard problems, start from these files; any change to the hook affects all Claude Code sessions. Related: [[feedback-ae-undo-mismatch]].
