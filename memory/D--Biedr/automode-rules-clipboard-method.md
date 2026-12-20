---
name: automode-rules-clipboard-method
description: "How Artem adds projects/rules to autoMode.allow in ~/.claude/settings.json — I prepare the whole file, he pastes it (Ctrl+A, Ctrl+V)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 42b53de8-a2fd-4d28-aa9c-db27b55b0d6e
  modified: 2026-12-16T09:14:12.650Z
---

Method agreed 2026-12-16 for changing `autoMode.allow` in `C:\Users\a.popyk\.claude\settings.json` (e.g. adding another X: project to the delete/rename-own-files rule):
1. Read the live file (utf-8-sig), change only the needed text in Python, `json.loads` it to validate, write the full result to the scratchpad.
2. Put the WHOLE file on the clipboard: `Get-Content -Raw -Encoding UTF8 <scratch file> | Set-Clipboard`.
3. He opens `notepad "$env:USERPROFILE\.claude\settings.json"`, Ctrl+A, Ctrl+V, Ctrl+S. If he asks «ще раз в буфер», re-copy the same file.
4. After «є», check: file parses, same JSON content as prepared (Notepad changes line endings only), hooks/permissions still there.

**Why:** I must not edit my own permission settings, even on his request; 12-16 I gave a fragment with `...` and his paste broke the JSON (the file was ignored, renames stayed blocked).
**How to apply:** never give partial snippets or `...` for settings.json — always the full validated file via clipboard. Current rule (12-16): delete/rename only files Claude created itself, via Bash rm / mv -n, on X:\BiedronkaMojaMaWiecej2027_233050\, X:\BiedronkaPricesOnGoing2026_231510\, X:\BiedronkaAITest_231450\, X:\BiedronkaSwiezaki2026_231584\ and all of D:\. To add a project, insert it into that list. Related: [[feedback-drives-x-d]].

12-18: a 10th rule was added (Artem: «я хочу щоб гілки могли зберігати будь які проекти»). Agents may save any open AE project in place and then close it, including other jobs' projects (e.g. BiedronkaBiek cta_v001.aep), to free the AE slot. Save As over a different file is not allowed, and a project is closed without saving only on Artem's word. Pasted and checked: the file parses and its content matches what was prepared.

12-18 evening: added the 12th rule (Artem: «треба щоб він перезаписував автоматично, коли я попрошу»). Rendering and overwriting a shot's own `vfx\_out\SHOT_SPOT\<SPOT>\<shot>.mov` from OUT_<shot> is allowed whenever Artem asks for the _out, either in that session or relayed by 2027. Only that shot's file, with an ffprobe check afterwards. The 11th rule, the OneDrive pull via odp.ps1, was added by Synchro. Pasted and verified: 12 rules, file identical to the prepared one.
- 12-18 evening, rule 13: 2027 and the spot branches may start local shot branches and message linked sessions when Artem asks. Before that, the FISH branch was blocked as "Unsanctioned Communication". Pasted and verified: 13 rules.
- 12-19 evening: three rules were rewritten in one paste. Verified identical, 13 rules.
  1. Copy NEW files into shot folders, including clip-named ones: Flow picks straight from jobs into genai (take_in.py), Seedance sources, refs, and home files after a pull.
  2. The _out overwrite rule now names 2027 via `D:\Biedr\_tools\2027_id.txt`, not the old id.
  3. Session rule: 2027 starts, detaches and archives shot sessions; no spots any more.
