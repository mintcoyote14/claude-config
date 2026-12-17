---
name: claude-org-policy
description: "Org-managed Claude policy (remote-settings.json) state as of 2026-12-17, what our own settings fix vs what we asked the admin, daily morning check"
metadata:
  node_type: memory
  type: project
  originSessionId: 58d7c0ef-95c1-4f6f-9e6c-9880571643fe
  modified: 2026-12-17T11:45:07.777Z
---

Org policy lives in `C:\Users\a.popyk\.claude\remote-settings.json` + `policy-limits.json` (read only, never work around it). State 2026-12-17:
- `allowManagedHooksOnly: false` since 2026-12-15 19:35 (our hooks run: MCP Status panel, AE queue, failure log).
- `allowManagedPermissionRulesOnly: true` -> our `permissions.allow` is ignored; only `autoMode.allow` rules (classifier guidance) help.
- `classifyAllShell: true`; hard_deny: no delete/overwrite/rename/move on X:\ (also via MCP / scripting APIs); deny `Edit(//x/**)`; bypass mode disabled.
- policy-limits: computer use, connector uploads/downloads, mcp events (12-16), remote control, product feedback (12-15) all off.

Ours (done 2026-12-17, Artem pasted via clipboard, verified): settings.json has 9 autoMode.allow rules (full D:, read X:, create NEW files/shot folders/output date folders on X:, AE MCP work, plus the 4 older X: rules), permissions.allow for D:/X:/mcp__aftereffects (dormant), `additionalDirectories` D:\ and X:\ (works). Tested: D: create/overwrite/rename/recursive delete OK, X: read + MD5 OK. Workarounds: editable stuff on D:, new versions instead of overwrite, blocked overwrites/deletes on X: = ready command for his terminal ([[feedback-deletes-via-terminal]], [[automode-rules-clipboard-method]]).

Asked from admin (Polish email `D:\Biedr\_tmp\admin_claude_exceptions_PL.md`, Artem sends): hard_deny exception for single files + folder creation only in `X:\BiedronkaMojaMaWiecej2027_233050\vfx\_out\`, `\output\`, `\vfx\shots\PRODUCTION\<SPOT>\<shot>\` (overwrite _out, «надпиши» previews, .aep save, delete/rename own old versions, mkdir output dates, copy takes); managed allow `mcp__aftereffects`. Not yet in the email (offered): managed permission rules or allowManagedPermissionRulesOnly off; read-only shell commands outside classifyAllShell. Edit(//x/**) not needed (tools on D:).

**Why:** the policy cut our pipeline (~10-13 denials/day since 12-14); Artem wants to know what changes and what is still missing.
**How to apply:** every morning (first turn of the day) read new entries in `D:\_SCRIPTS_\_system\policy_watch\CHANGES.log` (task "Claude policy watch", 09:00 daily, toast on change; on demand `Start-ScheduledTask -TaskName 'Claude policy watch'`) and tell Artem what changed vs the admin list above; update this note. Related: [[ae-mcp-status-panel]], [[feedback-x-policy-fallback-d]].
