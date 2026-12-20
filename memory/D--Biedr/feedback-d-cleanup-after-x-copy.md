---
name: feedback-d-cleanup-after-x-copy
description: "Branches delete their own D: working copies once the file is on X: with matching MD5; backups, snippets and referenced files stay"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8e250284-7a88-451c-a9e0-5835e2447bc6
  modified: 2026-12-20T09:28:48.710Z
---

Artem 2026-12-20: «видаляти з диску Д непотрібні файли, якщо їх було скопійовано на Х», and «щоб нові гілки теж чистили за собою Д».

**Why:** X: writes go through Artem's terminal (org policy), so branches build renders/conforms/cuts on D: first; those copies pile up (e.g. `D:\Biedr\_tmp\fix25\` ~1.5 GB).

**How to apply:** rule lives in `D:\Biedr\_tools\cards\shot_tech.md` (X: section + DONE step 2) and `cards\shot_brief.md` ON DONE. Delete one file by full path after MD5 on X: matches; never recursive. Keep `D:\Biedr\_backup*`, notes, records, snippets, anything a snippet or `.aep` still references, other sessions' files; unsure = keep and list in notes. 2027 cleans after files it handed to Artem (e.g. conform fix25) once he has copied them. Related: [[feedback-drives-x-d]].
