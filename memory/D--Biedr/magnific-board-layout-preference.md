---
name: magnific-board-layout-preference
description: "Magnific boards (Biedronka generation is on Flow now; applies when a shot goes to Magnific): layout, AP NN names, spaces_run only on his command"
metadata:
  node_type: memory
  type: feedback
  originSessionId: cc65da71-9aa1-4806-a72c-144c2f3fa098
  modified: 2026-11-27T14:45:03.591Z
---

Layout of a stillomatic board in Magnific Spaces:
- Reference nodes grouped in panels per scene (plus Characters / Packs / Store refs panels), placed together at the top.
- Shot generators one under another in a column, in spot order; one column per spot (spot 2 column to the right of spot 1).
- To the right of each generator a List node (accumulate) collecting its takes, then free space where he drags the good frames (PICK nodes).
- Compact: small gaps, no huge spacing. Model board: "WIECEJ_JAKOSCI STEAK + SMOCZY AP 01".
- Every generator runs with numberOfGenerations = 3.
- Do not simulate or report credit costs.

**Why:** he reviews takes per shot and pulls picks next to the list; wide/scattered layouts were "inconvenient to look at".
**How to apply:** set this up before the first run on any new board; when fixing a shot, edit its prompt and rerun only that generator. See [[biedronka-lab-stillomatic]].

**Refs + result on the board (Artem 2026-12-21, froz0090):** «складай борд так щоб я бачив рефки і результат». Every Magnific run (video modify included) sits on the shot's AP board: source + ref nodes wired into the generator, result visible on it. A run started via MCP outside the board goes onto the board after completion (`spaces_add_creations` asGenerator), loose duplicates removed, nodes named, arranged. Also in skill `D:\Claude\skills\magnific-spaces\SKILL.md` (House rules). Related:.

**Board names AP NN (merged from magnific-boards-ap-numbering):**
New Magnific Spaces boards get the name `AP NN` (AP 01, AP 02, …), not a descriptive name. AP 01 = created 2026-12-15 on the orkafilm.pl account (AP, Business, shared credit pool), project BiedronkaMojaMaWiecej2027_233050, for WIECEJ FISH (fish_piekarnik side vid v17 4K).

**Why:** Artem said «борд позначай АР 01» right after I named it "WIECEJ FISH AP".

**How to apply:** when asked for a new Magnific board, check `spaces_list` for the highest `AP NN` and take the next number; put it in the project of the job. Related: [[magnific-board-layout-preference]].

AP 02 = created 2026-12-17 in the same project for MOJA MA GROCERIES groc0140 (Artem moved groc0140 from Flow to Magnific MCP; pass 2 Bernard's head on the mannequin take). Older boards named AP 02 in other projects are not ours to count.

Artem 2026-12-21: «до назв спейсів АР додай назви шотів що там опрацьовувалися» -> name = `AP NN` + the shot codes worked on it, space-separated; add a code when a new shot gets nodes there. Renamed: AP 01 fish_piekarnik fish0080 dair0060 dair0080 dair0090, AP 02 groc0140, AP 03 froz0090 (created 12-21 for the froz0090 cart-bag fix, Seedance 2.6 video modify).

**Run only on command (merged from feedback-magnific-run-on-command):**
Build Magnific nodes freely, but `spaces_run` only when Artem says to run that specific node (e.g. «запускай 0080»). A general plan («робимо дейрі в 4к, почнемо з 60, по черзі») is not a command for each following pass.

**Why:** 2026-12-15 I started WD60_pawel_4k_v1 right after the Anna 4K take landed, on my own; Artem: «генерацію на магніфіку починай за командою». 4K on Magnific costs a lot (Piotr/Weronika decide; Orkan preferred, Magnific only when Orkan fails).

**How to apply:** after a take lands: download, put into AE if asked, report, then ask before the next run. Related:, [[feedback-seedance-gen-route]].
