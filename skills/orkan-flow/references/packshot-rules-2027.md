# Biedronka 2027 packshot rules (WIECEJ / MOJA MA)

Source: "Approach to packshots" (production assumptions, 2026-11-30) + notes from Artem, Artur and the team while doing WIECEJ DAIRY. Apply to every packshot prompt. Plan per film: `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\GEN_AI\LOKACJA_SKLEP\TESTY\ARTEM\PACKSHOTY_WIECEJ_plan.md`.

## Client assumptions
1. Everyday real-life situation, never a static ad arrangement; visible interaction with a person.
2. Must work as a beauty shot once price card and legal are removed.
3. Default: one hero product, wider lens; keep variety across a film.
4. In-store packshots on a store background.
5. Promo range: one or two hero products, no "wall of packs".
6. WIECEJ: background always from that spot's locations. MOJA MA may differ if it fits the edit.

## Composition — overlays (zones from ORKA Katalog config, % of frame)
- Price card ≈ 61–87% width × 9–73% height (right third must be calm background).
- Sticker top-right 86–100% × 0–22%. Date badge top-left 3–28% × 0–16%. Legal = bottom 22%.
- → The pack sits in the LEFT part, middle band (~8–38% width, ~20–76% height): label fully visible, nothing in front of it, never in the top-left corner or the bottom band. Dish + hands in the centre (~34–62%). Say these numbers in the prompt; models tend to push the product to the top-left — lower the camera/tilt down to bring the cap to ~25–30% from the top.

## Look and action (Artem's notes)
- The product is used in a life situation and must NOT look like a packshot: show the appetising food made from it, the hand works on the **food**, the pack just stands/lies there (e.g. kefir → pancakes, hand takes a pancake). In-store / POV shots may have the hand holding the pack (fingers at the edge, label free).
- Pack on one side, activity on the other: the hand enters from the RIGHT edge and never crosses over or in front of the pack.
- Flat packs (sliced cheese, ham, fish trays, meat trays) never stand upright — lay them flat and shoot a top shot / high angle on the table.
- Serve it the way people really eat it (serek wiejski → on bread with toppings, not a bowl of cheese). Don't repeat bowls.
- No pouring / flowing liquids (Artur — liquid physics breaks); liquids only already poured and still.
- No steam over food.
- More cinematic when asked: three-quarter angle along the table, ultra-wide close to the edge, depth layers, warm backlight; or very low angle at the counter like NA_CC `01_Kefir_10mm_od_blatu`.

## References
- Approved style set: `X:\BiedronkaAITest_231450\production\packshots\NA_CC\` (39 PNG: kefir, Gouda, pstrąg, łosoś, winogrona, awokado, grill, store exits) — warm low window light, wooden/stone counters, ultra-wide 10–12 mm near the counter, top shot or POV, shallow DOF. Use them for approach only; the location comes from the spot. Some put the pack top-left — don't copy that.
- Client packshots 25.11: `X:\BiedronkaMojaMaWiecej2027_233050\client\20261125_PACKSHOTY\` (kefir, krewetki, pstrąg, sery, parówki, winogrona, awokado, filet kurczak…) — good pack references.
- Shoot 2026-11-29 still catalog (real Biedronka store look, 995 sharp 1920x1080 stills): `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\STILL_SHOT_KAMEROWE\KATALOG_20261129\` — read `AGENTS.md` one level up; filter `_INDEX.csv` (`;`, file;source_frame;reviewed_frame;section;shot;people;product;tags;note). Folders: `01_DZIALY` (NABIAL, MROZONKI, WEDLINY_LODOWKA, OWOCE_WARZYWA, KASA…), `02_RAKURSY` (DLON_PRODUKT, LOW_PRODUKT_FG, POV_WOZEK, POLKA_PRODUKT, TOP…), `04_SWIATLO_LOOK`, `06_TOP_PICK`, `07_TLO_PUSTE_NA_PACKSHOTY`, `08_TORBA_WOZEK`. In-store packshot → `07_TLO_PUSTE_NA_PACKSHOTY` + the department; hand with product → `DLON_PRODUKT`; low product-in-foreground → `LOW_PRODUKT_FG`. Use for store look, composition, camera, light — not the faces (benchmark cast). Gaps: no meat/fish counters, no exterior. Read only; never add files into `KATALOG_20261129`.
- Wizki: `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\WIZKI_PNG_PSD` (Artur's `_wizki.csv` maps numbers → brand).
- January product list per category: `X:\BiedronkaMojaMaWiecej2027_233050\production\20261121_produkty_styczen\PRODUKTY NA STYCZEŃ (na bazie planu z 01.2026).xlsx`.
- Spot stillomatics (AITest): `X:\BiedronkaAITest_231450\vfx\shots\<Spot>\` and renders in `X:\BiedronkaAITest_231450\output\<YYYYMMDD>\` — find the price-card slots and locations there (contact sheet of the latest render, `ffmpeg -vf fps=2,scale=320:-1,tile=6x10`).

## Who does what
Artem: all 5 WIECEJ films (DAIRY, FISH, FRUITS_AND_VEGGIES, CHARCUTERIE, MEAT) × 5 packshots. Pavel: MOJA MA (works via Claude chat; instructions in `TESTY\ARTEM\CLAUDE_CHAT_FLOW_instructions_Pavel.md`). Post: camera LUT + Marcin Struniawski's plugin (not a prompt matter). Edit rule (Weronika): each packshot with a price card is 55 frames, card fades in over the first 5 frames.
