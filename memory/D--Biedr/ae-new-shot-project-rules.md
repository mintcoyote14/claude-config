---
name: ae-new-shot-project-rules
description: The general branch instruction for new per-shot AE projects lives in D:\Biedr\_tools\ae_new_shot_project_rules.md (12-18); keep it current
metadata:
  type: project
---

On 2026-12-18 Artem asked for one general instruction for branches that create new AE projects: how they look, their structure, and the latest edit. The file is `D:\Biedr\_tools\ae_new_shot_project_rules.md`. The reference project is home0200_AP_v001.aep.

It covers: the AE slot, `<shot>_AP_v001` in the shot's compo, the folders _MASTER/OUT/FOOTAGE\ORIGINAL|AI/REFS/TECH, comp start TC = plate TC, EDIT IN/OUT from the newest offline XML with ±5 fr clean range, OUT_<shot> → _out, take checklist + labels, TECH renders. It was sent to GROCERIES, CHARCUTERIE, 3_A016C019 and HOME CARE.

**Why:** each branch was rebuilding the structure from memory.
**How to apply:** when a rule changes (labels, edit, delivery), update this file too and point branches at it. Related: [[feedback-edit-timecodes]], [[feedback-out-timecodes]], [[dairy-per-shot-projects]], [[feedback-ae-take-import-checklist]].
