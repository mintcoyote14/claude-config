---
name: orkan-flow-0121
description: "Orkan-x Flow 0.1.21 (2026-12-15) — 4K Seedance jobs now queue at BytePlus with priority instead of timing out; 24 h download window; sticky notes, cut tool, autosave"
metadata:
  node_type: memory
  type: project
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-15T16:27:16.061Z
---

Flow 0.1.21 installed 2026-12-15 (installer X:\3d_storage\orkan-flow\releases). Found by diffing app.asar 0.1.20 vs 0.1.21 (no changelog shipped).

- 4K Seedance: jobs go into a BytePlus queue ("Queued at BytePlus", "Waiting for BytePlus capacity — retrying automatically") with priority 0–9 ("4K priority" in the inspector, "Priority" per job), submission window 72 h. Fixes the 12-15 "4K submission timed out".
- Results (drafts too) must be downloaded within 24 h: Flow must stay open; resumable download, Pause/Resume delivery, Extend local recovery; draft finalize refuses an old draft ("Create a fresh Draft").
- Lost submissions: link an operator-confirmed BytePlus task ID instead of resubmitting.
- Edit sources are probed: decoded frame count and true 24 fps cadence are verified; source + guide videos have a combined duration limit.
- New: sticky-note node (palettes, font size), cut-connections gesture, autosave + Save As + save-failure warnings, theme setting, .ofl versions up to 11, project parents _REKLAMA/_FABULA.

**How to apply:** for 4K on Orkan just set the 4K node and priority; keep Flow open until takes land. Related: [[orkan-mcp]], [[feedback-no-4k-generation]].

2026-12-15: Bartek promised an Orkan Flow MCP server for 2026-12-16. When it lands: check its tools (add nodes / run node / read jobs), replace the clipboard snippet step where it fits, update skill `orkan-flow` + flow_check; generation still only on Artem's command (as [[feedback-magnific-run-on-command]]).

Bartek's answers to our feedback (2026-12-15):
- Flow remembers pending generations after it is closed and resumes watching them on restart (so: reopen Flow within the 24 h window, it need not stay open). A Cloudflare gateway that watches all generations is planned (also would allow our own queue / queue position).
- Saved results are named shot + node name + version when the .ofl sits in a project structure with shots; otherwise from the node name.
- Output fps (24) comes straight from BytePlus; Flow never touches result files, only conforms inputs (input conforming can be switched off in Flow settings). No re-conform to source fps for now (stability first).
- X squeeze of takes comes from generation, not Flow; his suggested fix = Bartosz Dz.'s align script (Seedance_fix, `X:\3d_storage\AI_scripts\Seedance_fix`, «wyrównaj kadr») to be built into Flow later.
- Paste position fix is on his list. Changelog: not now (he prefers fixing).

**Flow update 2026-12-17 12:08 (Bartek):**
- Pitch projects are recognised (`X:\____PRZETARGI\AI_przetargi\<Name>`, any .ofl name; accounting tags them _PITCH). Recognised roots: `X:\<Name>_<id>`, `X:\_REKLAMA\…`, `X:\_FABULA\…`, `X:\____PRZETARGI\AI_przetargi\…`.
- More detailed app logging.
- New/Open now asks to save and opens the doc in the CURRENT editor. The arrow next to New/Open opens it in a new editor. Before this, New/Open always opened a new editor window and the old .ofl kept hanging in the background.
- That background window is the likely cause of the 12-17 AP_002.ofl "Save failed / EBUSY rename" lock; Artem moved to AP_003.ofl at 11:22.

**0.1.23 installed 12-18 ~15:20.** Bartek's changelog:
- Conforming fix: a Draft is no longer treated as the target resolution.
- New Settings switches for what gets auto-conformed:
  - Oversize: media over the model limits is scaled down.
  - Timing: frames are interpreted as 24 fps and held to a full second.
  - Aspect ratio: letterbox to the nearest full aspect ratio.
  - Reference conform: reference size only, not edit video.
- Fix for an unfinished Draft finalize crashing an old .ofl (Marcin K.).
- jobs folder on C: is growing; Bartek says not to delete it by hand yet.

preferences.json still had only `autoConformReferences:false` right after the install. The new keys appear once the Settings are opened.
- **12-18 Artem turned OFF every conform switch in 0.1.23 Settings:** Seedance 2.5 Edit «Conforming» (Oversize, Timing, Aspect ratio), «Automatically conform references», «Copy to TEMP on load».
  - With Conforming off, Flow keeps the original size, timing and framing, and only REPORTS when an input exceeds the limits.
  - Our sources must therefore be valid as delivered: 24 fps, N = s×24+1, 16:9.
  - If Flow reports "exceeds limits" on a ProRes 4K source, use the H.264 fallback (crf 14, under ~190 MB).
