---
name: magnific-board-layout-preference
description: "How Artem wants Magnific stillomatic boards laid out and run (columns per spot, List per generator, 3 gens, no cost talk)"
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

**Refs + result on the board (Artem 2026-12-21, froz0090):** «складай борд так щоб я бачив рефки і результат». Every Magnific run (video modify included) sits on the shot's AP board: source + ref nodes wired into the generator, result visible on it. A run started via MCP outside the board goes onto the board after completion (`spaces_add_creations` asGenerator), loose duplicates removed, nodes named, arranged. Also in skill `D:\Claude\skills\magnific-spaces\SKILL.md` (House rules). Related: [[magnific-boards-ap-numbering]].
