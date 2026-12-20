---
name: ae-mcp-fork-dirty-patch
description: AE MCP runs from a patched local fork (D:\_SCRIPTS_\_system\mcp-aftereffects-fork) so read-only calls don't mark projects dirty; re-patch on upgrade
metadata:
  type: project
---

On 2026-12-18 Artem asked «виправ ту проблему з незбереженим проектом».

**Cause.** @kumoproductions/mcp-aftereffects 0.3.3 wraps every request in `app.beginUndoGroup`. In AE 2027 the begin alone sets `app.project.dirty = true`, even for pure reads like ae_version_info. Tested: a clean project.open (ungrouped) reports dirty false, and the next version_info reports true. On top of that, ae_render_frame adds a temporary OCIO layer.

**Fix.**
- The package was copied to `D:\_SCRIPTS_\_system\mcp-aftereffects-fork\` and patched by `D:\_SCRIPTS_\_system\patch_ae_mcp.py` (idempotent, lines marked `ORKA PATCH`):
  - read-only tools, save_project and render_frame run without an undo group;
  - ae_do ops with `readOnly` run without an undo group;
  - render_frame skips OCIO and calibration in "Rec.709 Gamma 2.4" projects. Raw capture equals the viewer there: mean diff 0.2/255.
- `%APPDATA%\Claude\claude_desktop_config.json` → aftereffects now runs `node.exe <fork>\...\dist\index.js` instead of `npx -y`. Backup: `D:\Biedr\_tools\_backup\claude_desktop_config_20261218_pre_aefork.json`.
- It takes effect only after a Claude app restart.

**Why:** branches kept reporting Artem's saved projects as unsaved, which blocked the AE queue.

**How to apply:**
- After a restart, verify: open a project, read, save, read → dirty must stay false.
- To upgrade the MCP, copy the new npx cache dir into the fork, run `patch_ae_mcp.py <fork pkg dir>`, and node --check the patched files.
- Mutating calls still mark the project dirty, which is correct. Related: [[ae-mcp-status-panel]], [[feedback-ae-slot-lock]].

**Tested after the restart, 12-18 ~15:00.** The first theory was wrong: undo groups do NOT dirty the project. A grouped eval read leaves it clean, and save + project_info leaves it clean too. There are two real culprits:
- **ae_version_info** adds and removes a `__probe__` comp on every call. It is patched (patch 4 in patch_ae_mcp.py), and the patch takes effect after the NEXT Claude app restart. Until then, avoid ae_version_info on an open project that should stay clean.
- **ae_render_frame OCIO layer.** Fixed: the patched render returns "untagged 16-bit → 8-bit sRGB-tagged" and the project stays clean.

The old OCIO path also left an empty `Solids` folder in home0200. I removed it and saved.

The ungroup patches (1, 2) are harmless but not needed. They stay in place.

**Verified 12-18 after the 2nd restart:** open → ae_version_info → eval read: dirty stays false. All four patches are live.

**Resident agent, no focus steal (2026-12-19, Artem: AE jumped to the front on every MCP call and broke his typing).**
- Cause: the default "push" transport runs `AfterFX.exe -r dispatcher.jsx` per call, and that activates the AE window (measured: AE took the foreground twice per call).
- Fix: the package's own "pull" mode. `node <fork>\dist\index.js install-agent --version 27.0` wrote the stub `%APPDATA%\Adobe\After Effects\27.0\Scripts\Startup\mcp-aftereffects-agent.jsx`; it loads `jsx\agent.jsx` from the fork at every AE start. The agent polls its mailbox (`%TEMP%\mcp-aftereffects\runtime\instances\<id>\`) from a scheduled task, so nothing is spawned. The MCP server picks pull by itself whenever exactly one agent has a live heartbeat; no config change, no Claude restart. Measured after: 0 foreground changes to AE over version_info, project_info, eval and render_frame; project stays clean.
- Start it in an already running AE without a restart: `AfterFX.exe -r D:\_SCRIPTS_\_system\mcp_agent_start.jsx` (a path without spaces; `-r` with the Startup path, which has spaces, silently did nothing).
- Check: `node <fork>\dist\index.js instances` (or `agent-status`); `ae_version_info` returns `agent: {id…}` when the call went through the agent, `agent: null` on push.
- Falls back to push (AE pops up again) when the agent's heartbeat is older than 5 s: AE in a modal dialog, agent not loaded. Two AE 2027 instances with agents: calls fail until `instance` is named.
- Not tested on 12-19: an AE restart loading the stub, `render.start` through the agent.
- After an AE version change (27.x folder) or moving the fork: run `install-agent` again.
