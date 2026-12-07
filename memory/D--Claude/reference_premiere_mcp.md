---
name: reference-premiere-mcp
description: "Premiere Pro MCP (premiere-pro-mcp 1.32.0, leancoderkavy) installed 07.12.2026: CEP bridge, server \"premiere-pro\" in ~/.claude.json"
metadata:
  node_type: memory
  type: reference
  originSessionId: 281e2937-24c9-4d95-b814-02ef663630db
  modified: 2026-12-07T10:14:31.002Z
---

Premiere Pro MCP installed on 07.12.2026 for Premiere Pro 2026 (26.3.2).
- npm global `premiere-pro-mcp@1.32.0` (repo github.com/leancoderkavy/premiere-pro-mcp, MIT). Telemetry only if POSTHOG_API_KEY set (not set). Transcription tool uploads to ElevenLabs only with confirm_upload; don't use it without asking.
- Bridge dir: **`D:\PremiereMCP\bridge`** (user env var PREMIERE_TEMP_DIR + `env` in ~/.claude.json). `D:\PremiereMCP` has inheritance off (user/SYSTEM/Admins only): the server refuses folders writable by Authenticated Users or with such a replaceable ancestor, so `D:\Temp` fails. If Premiere was started before the env var, paste the path into the panel's Bridge directory and Save.
- Bridge: CEP panel `%APPDATA%\Adobe\CEP\extensions\MCPBridgeCEP`; in Premiere open Window > Extensions > MCP for Adobe Premiere Pro. UXP (.ccx + PREMIERE_UXP_TOKEN) NOT installed.
- Claude Code: user-scope server `premiere-pro` = node + `%APPDATA%\npm\node_modules\premiere-pro-mcp\dist\index.js`. Tools appear only in a new session.
- First call: `verify_premiere_connection` (read-only). Pass `expected_project_path` on edits so a project switch in Premiere refuses the call.
- Update: `premiere-pro-mcp --update`; remove panel: `--uninstall-cep`.
Related: [[project-hr-camp-award-video]]
- If the `premiere-pro` tools are not loaded in a session, drive the server directly: `python -I D:\PremiereMCP\ppcall.py calls.json` (JSON list of {name, arguments}; `--list [filter] [x]` shows tools/schemas). Write calls.json with the Write tool: bash heredoc/echo mangle backslashes.
- A failed import (e.g. corrupt file) sets HOST_RECOVERY_REQUIRED: `inspect_operation_recovery {backend:"cep"}` → check state → `acknowledge_operation_recovery` with both revisions + reviewed:true.
- move_item_to_bin ≈ 1.4 s per item; use node IDs (montaz and CAMERA share file names). Sequence in/out can't go past the last clip.
- HR Camp project `E:\EVENT\proj\event_v001.prproj`: bins _MASTER (HRCamp_MAIN_120s, UHD 25p, scene markers, 2:00 HARD END marker), DRONE, CAMERA, MONTAZ, AUDIO. montaz C7375.MP4 is corrupt (no moov atom).
- Placing a shot: `set_item_in_out` on the project item, then `overwrite_clip` (V1 = track_index 0, camera sound to A2 = audio_track_index 1; VO on A1). Source marks floor to the media frame grid, so add ~0.08 s to Out or 1-frame gaps appear. Re-overwriting a clip already at that spot, or a same-name file from another bin (montaz vs CAMERA), gives a false "no verifiable new placement" error + HOST_RECOVERY_REQUIRED although the edit applied: check the timeline, then acknowledge.
