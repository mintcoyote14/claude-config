---
name: role-cards-2027
description: Since 12-19 shot sessions start from D:\Biedr\_tools\cards\shot_brief.md and read shot_tech.md / shot_gen.md; Artem's 8 decisions in cards\_conflicts.md; notes in D:\Biedr\_tools\notes\
metadata:
  type: project
---

Fable's review produced role cards in `D:\Biedr\_tools\cards\`, about 13 KB in place of ~140 KB of rules per start:
- `shot_brief.md`: the template 2027 fills for every new shot session;
- `shot_tech.md`: AE, takes, `_out`, preview, DONE;
- `shot_gen.md`: source, snippets, prompt skeleton, what not to try.

Artem's decisions (12-19, the list is at the end of `_conflicts.md`):
- chained pass trimmed to the edit range + margin when that saves at least 1 s;
- finalize always in 4K, every spot;
- Nano Banana stills 2K + medium by default, finals 4K + high;
- previews resized to 1920x1080;
- another session's unsaved AE project: wait and ask;
- notes in `D:\Biedr\_tools\notes\<shot>_status.md`;
- keep the DONE line to 2027;
- the next pass uses only finalized takes, never a 480p draft.

The digest is frozen since 12-19 and sits in `D:\Biedr\_tools\_archive\` since 12-22 (with `ae_new_shot_project_rules.md`, `new_shot_folder.md`, `_migration.md`, `brief_conform_201226.md`). `branch_comm_rules.md` (trimmed 12-22) stays valid for 2027's own duties.

Date folders in `output\` (closed 12-20/12-22): sessions do not create them; one `x_block.py make outdirs_<date> --mkdir …` block that Artem runs (2027 gives it every morning). The X: write matrix is in `cards\shot_tech.md`, section X:.

Related: [[feedback-branch-hierarchy]], [[feedback-ae-slot-lock]].
- 12-19: Flow takes and stills go straight from the Flow jobs into the shot's `genai\` (take_in.py), only the ones Artem picks. Never via D: first (Artem: «файли з флоу не переганяються на Д, а потім в генаі»). Recorded in shot_tech.md.
