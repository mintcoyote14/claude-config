---
name: feedback-deletes-via-terminal
description: "When a delete/overwrite is blocked by permissions, give Artem a ready PowerShell command; he runs manual steps in his terminal himself"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 42b53de8-a2fd-4d28-aa9c-db27b55b0d6e
  modified: 2026-12-16T09:10:43.640Z
---

Artem 2026-12-14 (after rm on X: and D:\Biedr\_tmp was blocked by the auto-mode classifier): «ок, як треба щось вручну, то зроблю через термінал». He stays in Auto mode.

**Why:** the classifier blocks bulk/remote deletes even after his chat OK; he does not want to switch permission modes for that.
**How to apply:** when a delete or overwrite is denied, don't retry or work around it; give one ready `powershell` block per action with literal full paths (Remove-Item -LiteralPath …, Rename-Item …), then verify the result read-only after he runs it. Related: [[feedback-temp-files-on-d]], [[feedback-keep-render-queue]].
- 2026-12-16: Artem added an autoMode.allow rule in ~/.claude/settings.json: deleting and renaming files I created myself (renders, .tmp leftovers, my copies) on X:\BiedronkaMojaMaWiecej2027_233050\ and D:\Biedr\ via Bash (rm, mv -n), one file per full path. Works (renamed today's previews). Do these myself, don't send him commands for them; others' files still go to his terminal. He is annoyed by doing my steps by hand.
- 2026-12-14: the cause is the organization's managed policy (remote-settings.json: deny Edit(//x/**), hard_deny overwrite/delete on X: and nautilus), not a classifier whim; user allow rules don't count. See [[flow-tools-on-d]].
