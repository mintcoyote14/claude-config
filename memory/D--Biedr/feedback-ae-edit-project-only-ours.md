---
name: feedback-ae-edit-project-only-ours
description: "AI edit AE project holds only our own tests, structured MASTER / FOOTAGE\\ORIGINAL / FOOTAGE\\AI, status by comp label colour"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-02T08:51:08.104Z
---

In `ai_video_edit_v001.aep` (and similar AI-edit test projects) import only tests made by Artem and me. Colleagues' tests in `output\...\zmiana_ujec_testy` (Jędrzej's CHLEBEK, OWOCE A001C030, POSTAC A005C019 / B001C011) stay out. Layout: `_MASTER\01_BAZOWE` (working comps `BAZA_<clip>_<change>`), `_MASTER\02_DEMO_MP4` (presentation comps `DEMO_<clip>_<change>`: original section then one segment per change), `FOOTAGE\ORIGINAL` (camera clips, transfers), `FOOTAGE\AI` (takes). Comp label Green + comment `DONE` = finished, Yellow + `IN PROGRESS` = in work.

**Why:** Artem, 2026-12-02: "все що робили не ми - не кидай мені в проект"; "мастер - там композиції під зміну, футейдж - там кліпи, оригінали і аі"; "відміть різними кольорами що зробили а що в процесі"; "базові компо склади в одну папку, презентаційні в іншу, зроби їм зрозуміліші назви".

**How to apply:** before adding "missing" shots, check they are ours (Flow jobs on this PC, our snippets, skill done log); when unsure, ask. Details in skill `ai-video-edit`. Related: [[ai-video-edit-pipeline]], [[feedback-ae-variants-one-comp]].
