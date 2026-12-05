---
name: biedronka-lab-stillomatic
description: "Biedronka LAB / Vitanella granola stillomatic (Nov 2026) — where files live, Magnific board, structure"
metadata:
  node_type: memory
  type: project
  originSessionId: cc65da71-9aa1-4806-a72c-144c2f3fa098
  modified: 2026-12-04T17:01:02.164Z
---

Stillomatic for two Biedronka spots (Route 1 = LAB mockumentary, Route 2 = couple "granola na lunch"), brief PDF from agency :D with client notes in red.

- Working folder (user moved everything there on 2026-11-27): `X:\BiedronkaAITest_231450\vfx\shots\Biedronka_Lab\source` — video, brief PDF, `ref_lab\` (16 frames from the real SGGW lab video), `ref_stb\` (old stillomatic frames stb1_*/stb2_* + 3 Vitanella packshots). D:\Biedr is no longer used. X: is the company server — maximum caution.
- Magnific Space "Biedronka Lab": https://www.magnific.com/app/spaces/a353516b-ecdb-4d45-ab81-2cfbc3a78c8e, folder "Artem" (48fb43fd-adb0-44b1-a06e-dcd0adcb3be2). One panel per storyboard shot: S1·01–S1·11, S2·01–S2·07, Packs, Spare lab refs. Node names = file names.
- Host is the same in both spots.

**Why:** the project spans sessions; paths and the board id are not derivable elsewhere.
**How to apply:** read/write project files on X: only, with the X: safety rules; see [[stillomatic-creation]] workflow.

**Client feedback round 2 (received 2026-11-30, from the agency deck, Polish):**
- S1·02 workshop: no product, show brainstorming (sticky notes, mind maps). S1·03: very varied generic ingredients (yoghurt, gummies, fruit, cheese, bread) because the take is reused for later products. S1·08/09 (and any product-in-use): no faces. S1·10 dropped; host in store (old S1·11) says "Nowość z BiedronkaLAB…", plus a new close-up store shot with price (S1·12), endboard is now S1·13.
- Spot 2: host gets a handheld mic with a cube flag carrying the Biedronka LAB logo (S2·03, S2·06 and background of S2·04); S2·04 becomes a hero close-up of the three packs (bubbles must not cover them); VO rewritten so S2·06 doesn't repeat the home scene.
- Logo ref on board: logo_lab_only (cropped from the NOWOŚĆ Z badge). Board nodes were re-prompted in place; new takes are 3 per generator.

**New agency storyboard deck (received 2026-12-03):** `X:\BiedronkaAITest_231450\client\20261203_lab\BiedronkaLAB_8323.pdf` (20 pages, 1920x1080). Route 1 became the "This is" format (host says "A to jest..." on every beat; reference = "This is The Opera" video): customers outside the store (campaign footage) -> optional woman at fridge -> host with TV in LAB -> interview room (host cups ear) -> testing room -> 3 packs + badges -> yoghurt/salad/soup close-ups -> thumbs-up wide -> store host with pack -> price close-up -> endframe. Door opening and kitchen-prep variety shot (old S1·03) are gone. Route 2 is back to breakfast with "A co gdyby granola nie byla na slodko?"; host jumps out of the kitchen cabinet with pack + LAB mic, then stands by the table with 3 packs; fridge and trolley-room-service are gone; LAB host with mic, store couple, price, endframe stay. Deck contains our stills (labels S1-05 etc.) mixed with other frames.

**AE stillomatic project (2026-12-04):** `X:\BiedronkaAITest_231450\vfx\shots\Biedronka_Lab\dmp\BiedronkaLAB_stillomatic_v001.aep` (renamed from _20261204; AE 2027, 25 fps; price tag in S1_12 = untouched client PSD base W49A_Queen_v02 in folder CENOWKA, the user edits its text himself; S1_01/S1_02 = `*_VAR` comps with bright-daylight generations, match the LAB look, not the dark teal client grade). Brief `client\20261204_lab\BiedronkaLab TVC 03122026 (1).pdf` = 3 spots, audio in `audio\20261204\` (OPROWADZANIE = "This is" 30 s, A_KTO_TO_WYMYSLIL 30 s, DO_POCZATKU 35 s). User chose to start with "This is" only; comp `OPROWADZANIE_THIS_IS` is built (13 beats, VO markers, S1_03/05/06 = `*_VAR` comps with 3 variants, v1 on). Frames/logos copied to `source\stillomatic_0412\` (new\, old\, logos\). Beat times were snapped from VO energy dips (no speech recognition), so the user fine-tunes by voice. S1·11 thumbs-up is crossed out in the deck, unused. `eval.run` is enabled in the AE MCP now (return a string; `$.evalFile` a BOM jsx).
