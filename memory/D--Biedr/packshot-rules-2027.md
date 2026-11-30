---
name: packshot-rules-2027
description: Client-approved approach to packshots for Biedronka 2027 MOJA MA / WIECEJ campaign (Nov 2026) — apply to every packshot prompt
metadata:
  node_type: memory
  type: project
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-11-30T13:43:35.567Z
---

"Approach to packshots" sent to the team on 2026-11-30 (current production assumptions). Apply to every packshot generation:

1. **Everyday, real-life situation**, never a static ad arrangement. Even a designed composition must show **visible interaction with a person**: sprinkling herbs over meat, putting a plate with a ready dish on the table, a hand picking the product up out of frame near the end of the shot.
2. Every packshot must work **as a beauty shot once price tag and legal text are removed**.
3. Default: single product shown as a **hero with a wider-angle lens**. Not the only option: keep variety in how products are presented and pick what suits each case.
4. Packshots (with price tags) for the **in-store section** are shot against a **store background**.
5. **Promotional range** packshots: **one or two hero products**, natural everyday feel; avoid many products in a classic packshot arrangement.
6. Environment: **WIECEJ** spots — packshot background always consistent with the locations of that spot. **MOJA MA** — may differ from the footage locations if it fits the edit and visual continuity (to be verified).

7. **(Artem, 2026-11-30) The product is used in a life situation and must NOT look like a packshot.** Build the appetising food made from it and a hand taking/using the food — e.g. kefir → pancakes made with it and a hand taking a pancake; the hand acts on the dish, the pack just stands there (or is held in POV).
8. **The pack (wizka) stands to the side, fully readable, never under the overlays**: price card ≈ 61–87% width × 9–73% height, sticker top-right (86–100% × 0–22%), date badge top-left (3–28% × 0–16%), legal = bottom 22% (zones from ORKA Katalog config). So the pack goes in the left part of frame, vertically in the middle band (~5–45% width, ~18–75% height); the dish + hand action in the centre; right third = calm background for the card.

9. **No pouring / flowing liquids** (Artur, 2026-11-30, 👍 from team): a hand pouring milk from the bottle into a glass was rejected — liquid density/stream physics looks wrong in AI and gets stuck in fixes. Liquids only as already-poured, still (full glass next to the bottle, kefir in a bowl with fruit), the action goes to solid food (pancake, sandwich, spoon of cereal).

10. **Artem's notes on DAIRY v2 (2026-11-30):** no steam over food; the pack on one side of the frame and the activity on the other — the hand/arm must never cross over or in front of the pack (hand enters from the right edge); flat packs (sliced cheese, ham) never stand upright — lay them flat and shoot a top shot on the table; serve the product the way people really eat it (serek wiejski goes on bread with extra toppings, not a bowl of cheese); skip bowls when they repeat.

Reference set approved style: `X:\BiedronkaAITest_231450\production\packshots\NA_CC\` (39 PNG, unpacked from NA_CC.zip): kefir/pancakes, Gouda sandwiches/toast, pstrąg, łosoś, winogrona, awokado, grill, store exits. Look: warm low sun from a window, wooden/stone counters, ultra-wide 10–12 mm close to the counter, topshot or POV, shallow DOF, pack upright and sharp facing camera. Caution: some refs put the pack top-left (01_Kefir) — that would collide with the date badge; follow rule 8, not the ref.

Split (2026-11-30): **Artem does all 5 WIĘCEJ films** (DAIRY, FISH, FRUITS_AND_VEGGIES, CHARCUTERIE, MEAT) × 5 packshots; **Pavel does MOJA MA**. Plan per film: `...\TESTY\ARTEM\PACKSHOTY_WIECEJ_plan.md`. Artur's catalog of January topics: `vfx\assets\PRODUKTY\PROGRAM\KATALOG\_katalog.csv` (WIECEJ_DAIRY_STYCZEN_SER / _PIZZA, CHARCUTERIE_PAROWKI, FRUITS_WINOGRONA_JASNE…), shot structure `vfx\shots\2027\WIECEJ\<FILM>\01_STYCZEN\genai`. Piotr also requires the camera LUT and Marcin Struniawski's plugin when producing packshots (post step, not prompt).
Also from Piotr's brief (2026-11-30): each of Artem/Pavel prepares 5 packshots per film, full current offer with correct descriptions; packshots go to the edit; one shared colour system; avoid the "AI look". Client hero packshots: `X:\BiedronkaMojaMaWiecej2027_233050\client\20261125_PACKSHOTY\`.

**Why:** these are the agreed production assumptions for the campaign; client approval depends on them.
**How to apply:** build every packshot prompt around a person's action in an everyday scene, hero product, wide lens, spot-consistent location; in-store ones on a store background. Generation runs in Orkan-x Flow, see [[orkan-mcp]]; general shot rules in [[biedronka-lab-stillomatic]].
