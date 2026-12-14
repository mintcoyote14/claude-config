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
- Shoot 2026-11-29 still catalog — `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\STILL_SHOT_KAMEROWE\KATALOG_20261129\` — since 2026-12-01 PNG 1620x1080, no black bars, true BT.709 colour (the old JPG version with side bars is gone; a temporary `_v2` folder name was renamed back — never use `_v2` paths). Older description: — read `AGENTS.md` one level up; filter `_INDEX.csv` (`;`, file;source_frame;reviewed_frame;section;shot;people;product;tags;note). Folders: `01_DZIALY` (NABIAL, MROZONKI, WEDLINY_LODOWKA, OWOCE_WARZYWA, KASA…), `02_RAKURSY` (DLON_PRODUKT, LOW_PRODUKT_FG, POV_WOZEK, POLKA_PRODUKT, TOP…), `04_SWIATLO_LOOK`, `06_TOP_PICK`, `07_TLO_PUSTE_NA_PACKSHOTY`, `08_TORBA_WOZEK`. In-store packshot → `07_TLO_PUSTE_NA_PACKSHOTY` + the department; hand with product → `DLON_PRODUKT`; low product-in-foreground → `LOW_PRODUKT_FG`. Use for store look, composition, camera, light — not the faces (benchmark cast). Gaps: no meat/fish counters, no exterior. Read only; never add files into `KATALOG_20261129`.
- **Labels come out mangled unless the pack ref is a real pack image (wizka)**: never use generated frames as the pack ref; list every label text in the prompt. Where real packs were found (2026-12-01): pstrąg `WIZKI_PNG_PSD\Packshoty\11653504942300.jpg`; dorsz `X:\BiedronkaPricesOnGoing2026_231510\vfx\_out\Plansze_Do_Spotu\FRESH\W48\W48B_Dorsz_v01_Alpha.png` (the prices project's price-board PNGs `Plansze_Do_Spotu\<SECTION>\Wnn\*_Alpha.png` hold real packs for many products) → cropped `GRUDZIEN\ARTEM\_refs\FISH\WIZKA_dorsz_Marinero_filet.png`; Fruvita Skyr from biedronka.pl (blocked in the Claude browser — Artem saves the image) → `_refs\DAIRY\WIZKA_fruvita_skyr_malina_granat.png`.
- **Price cards (cenówki, layered PSD 1920x1080: groups `plansza` (bg + product, switch off), mechanism card, `data`, legal text):** client `X:\BiedronkaMojaMaWiecej2027_233050\client\29261123\CENOWKI\<SECTION>\` (pstrąg `RYBY\CNC_w45_B_PSTRĄG.psd`, krewetki, łosoś, kefir, sery, filet kurczak, pomidor gałązka…) and the prices project `X:\BiedronkaPricesOnGoing2026_231510\client\<FRESH|NISKIE CENY|…>\<date>_CENOWKI\` (dorsz `FRESH\20261120_CENOWKI\1733\CNC_w48B_DORSZ.psd`, skyr 2+2 `NISKIE CENY\20261113_CENOWKI\1043\W47B_SKYRY.psd`); its `<date>_WIZKI\` folders hold real pack photos/PSDs. In AE import as composition (ImportAsType.COMP) and disable `plansza`. **Never link AE to the original PSDs** (Artem, 2026-12-01): copy the cards we use (MD5) into our project's `X:\BiedronkaMojaMaWiecej2027_233050\client\20261201_CENOWKI_PACKSHOTY\<FILM>\` and import those copies; only cards actually used by Artem / Pavel go there.
- Wizki: `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\WIZKI_PNG_PSD` (Artur's `_wizki.csv` maps numbers → brand).
- January product list per category: `X:\BiedronkaMojaMaWiecej2027_233050\production\20261121_produkty_styczen\PRODUKTY NA STYCZEŃ (na bazie planu z 01.2026).xlsx`.
- Spot stillomatics (AITest): `X:\BiedronkaAITest_231450\vfx\shots\<Spot>\` and renders in `X:\BiedronkaAITest_231450\output\<YYYYMMDD>\` — find the price-card slots and locations there (contact sheet of the latest render, `ffmpeg -vf fps=2,scale=320:-1,tile=6x10`).

## Who does what
Artem: all 5 WIECEJ films (DAIRY, FISH, FRUITS_AND_VEGGIES, CHARCUTERIE, MEAT) × 5 packshots. Pavel: MOJA MA (works via Claude chat; instructions in `TESTY\ARTEM\CLAUDE_CHAT_FLOW_instructions_Pavel.md`). Post: camera LUT + Marcin Struniawski's plugin (not a prompt matter). Edit rule (Weronika, updated 2026-12-01): each packshot is **62 frames** (2.48 s at 25 fps); in the first 5 frames the price card and other graphics animate in — that is done in After Effects only and **never goes into prompts or generations** (was 55 frames until 2026-12-01; DAIRY v14 was cut at 55).

## Stage: benchmark quality (Piotr Kłosowicz, 2026-12-01)
Not mass production: a few excellent packshots to present to the client as a benchmark. No shortcuts until the team has practice. Quality first — best real refs, iterate on details, final takes at GPT Image 2.5 Sunburst 4K, quality high (since 2026-12-14; Nano Banana 2.1 only on request).

## Colour grade (Artem, 2026-12-01)
From 2026-12-01 every still and video is made **on the basis of the graded shots**. The final colour is done in post with **Marcin Struniawski's plugin**, but the generation itself must come out **as close to the correct colour as possible**: use the colour-grading reference stills of the campaign shots (`X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\STILL_SHOT_KAMEROWE\CC_PRZYKLADY_20261130\` (read `CC_OPIS.md`; local copy `D:\Biedr\GRADE_20261130`) — the graded film split into shots S01–S16 with STILLS, GRADE_SHEETS, SCOPES, `_grade_stats.csv`, `_shots.csv`. LIVE stills have 150 px side bars: use cropped copies in `X:\...\PROJEKT_ORKAN\GRUDZIEN\ARTEM\_refs\GRADE\*_CC.png`. In-store hand-held packshot look = S16_PACK, dairy = S03/S04, fish/freezer = S07, home packshots = S12–S15) as a look reference in every snippet, and describe the grade in the prompt (match colour, contrast, black level, skin tones and highlights of the graded reference; no own stylised look).

## Animated packshots (video)
- Weronika 2026-12-01: animated packshots for the presentation; still first (pick on the board), then Seedance 2.5 `-image` with the still on `first-frame`.
- Generate 4 s (Seedance minimum); the edit uses 62 frames of it, so the gesture must read within ~2.5 s. Nothing about the price card in the video prompt.
- Artem: **static camera** (locked-off, no push-in, no drift) and **maximum naturalness**: one small, real gesture (a hand squeezes a lemon, sets down a plate), subtle secondary life (sunlight shimmer, a tiny shift of a fingertip), everything else still. The pack never moves or changes; its label stays sharp. A few drops only — no streams, splashes or steam.
- Benchmark home top shot (Artem): Marcin's NA_CC `01_Pstrag_topshot_talerz` — quality + human interaction.
