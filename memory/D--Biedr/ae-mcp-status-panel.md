---
name: ae-mcp-status-panel
description: "Docked AE panel \"MCP Status\" (red/green agent dot, tasks, log) + click/focus guard; fed by Claude Code hooks in ~/.claude/settings.json"
metadata:
  node_type: memory
  type: project
  originSessionId: 58d7c0ef-95c1-4f6f-9e6c-9880571643fe
  modified: 2026-12-15T18:36:30.292Z
---

Built 2026-12-09 for Artem: dockable AE panel **MCP Status** (Window > MCP Status.jsx in AE 2027) shows whether a Claude agent is working in After Effects.

- Panel: `D:\_SCRIPTS_\_system\mcp_status.jsx`, loader `_system\loaders\MCP Status.jsx` (copied to `%APPDATA%\Adobe\After Effects\27.0\Scripts\ScriptUI Panels`).
- Hook: `D:\_SCRIPTS_\_system\mcp_status_hook.js` (node), registered in `C:\Users\a.popyk\.claude\settings.json` (PreToolUse/PostToolUse on `mcp__aftereffects__*`, plan tools; Stop/SessionEnd/UserPromptSubmit clear). State files in `_system\mcp_status\` (gitignored).
- Guard: `mcp_guard.ps1` started via `mcp_guard_start.vbs` with `system.callSystem` (Artem chose callSystem over File.execute to avoid AE's "executing files" prompt). Red film over AE + returns focus when MCP pops AE to front; double-click film unlocks; runs while `guard.on` exists.

- Files are path-independent (hook uses __dirname, guard $PSScriptRoot, loader sets $.global.__mcpStatusRoot). Pixel mascot frames in `_system\mcp_status_art` (make_frames.ps1).
- Kit for colleagues: `_system\mcp_status_kit\` (install.ps1 / uninstall.ps1 / make_kit.ps1 -> MCP_Status.zip). Rebuild the zip after any panel change.

- 2026-12-11..12-15 the org policy (`~/.claude/remote-settings.json`) had `allowManagedHooksOnly: true` and the hook did not run (panel stuck green). Admin set it to false on 2026-12-15 19:35; hook verified working again. If it breaks again, check that flag first; never work around the policy. Policy changes are watched by task "Claude policy watch" -> `D:\_SCRIPTS_\_system\policy_watch\` (CHANGES.log, snapshots gitignored).

- 2026-12-16: the hook also runs the AE queue lock (denies AE calls while another session holds AE), see [[feedback-ae-one-at-a-time]]. Kit zip not rebuilt for it yet.

**How to apply:** when Artem reports panel/guard problems, start from these files; any change to the hook affects all Claude Code sessions. Related: [[feedback-ae-undo-mismatch]].
- 2026-12-17: the AE queue idle hold was shortened from 10 to 3 min (IDLE_STALE_MS in mcp_status_hook.js). Branches send "AE free" mid-turn, but the hook releases on Stop/SessionEnd or after the idle window, so for up to 10 min others were blocked. Backup: D:\Biedr\_tools\_backup\mcp_status_hook_20261217.js.
