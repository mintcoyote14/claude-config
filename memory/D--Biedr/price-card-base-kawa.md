---
name: price-card-base-kawa
description: "KAWA Cafe d'Or AE project = base for price-card shots; since 12-20 evening agency card PSD only, own card versions were pre-production only"
metadata:
  node_type: memory
  type: project
  originSessionId: 40b6b5d4-31db-4663-99f1-adb64b6a7a39
  modified: 2026-12-20T17:31:17.179Z
---

**Update 2026-12-20 evening (Artem via Fable, `D:\Biedr\_tools\cards\price_card_shot.md`): cards come from the agency as PSD — no card versions of our own, no scripted changes. ACTUAL / SEMI_TRANSPARENT / WHITE below were pre-production only. Text changes only when the agency asks for exact digits/letters (legal in Photoshop, text in Illustrator, at air prep). Legals differ per card: read each time. Tools: `card_zones.py zones|overlay|check`, `still_crop.py`, `offer_check.py`, `x_block.py make/verify` for every X: block.** Shelf shot with a person holding the pack: Piotr wanted the card in the centre over the blurred aisle (MAKA _POLKA, 12-20).

Artem 2026-12-20: «бери це як основу для наступних ценувок». Base project: `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\2027\MOJA_MA\GROCERIES\01_STYCZEN\compo\MOJA_MA_GROCERIES_STYCZEN_KAWA_CAFE_DOR_GOLD_AP_v001.aep`, renders `output\WIECEJ\20261220\kawa\MOJA_MA_GROCERIES_STYCZEN_KAWA_CAFE_DOR_GOLD_{ACTUAL,SEMI_TRANSPARENT,WHITE}.mp4`.

What a price-card shot gets (pre-production test pipeline):
- `_MASTER\<KAMP>_<KAT>_<MIES>_<PRODUKT>` = **ACTUAL**: our card PSD (Retain Layer Sizes), plansza bg/product/corner logo off, AI_LEGAL line if the legal lacks it, legal readable (Artem's blurred shape if needed), 4 s, take conformed 25 fps.
- `…_SEMI_TRANSPARENT`: OUR card restyled as frosted glass, same text and position: card smart object exported → Illustrator split into white text `.ai` + plate rects `.ai` → adjustment Gaussian Blur 40 matted by the plate, white header 30 % / body 18 %, 2 px white outline (85 %, roundness 6), all parented to a null that maps the AI artboard onto the card box (KAWA: scale 142.8 %, card box 1195-1649 × 156-742).
- `…_WHITE`: the same white text in the same column layout, no glass (NOT Pavel's horizontal white layout; Artem picked ours).
- In both new versions the **date sticker is white** (copy of the card's `data` precomp: Fill white on the plate, Fill #898989 on the text); ACTUAL keeps the original date.
- Do NOT edit the agency PSD text by script (smart-object text overflows / breaks layout; Artem sets text himself); restyle in AE instead.
- Output: product subfolder in the date folder, full names = comp names (see [[file-names-t1a-output-per-category]]).

Related: [[feedback-price-card-fit-still-first]], [[feedback-price-card-ai-legal]], [[feedback-price-card-legal-readable]], [[feedback-price-card-static-camera]], [[feedback-psd-import-retain-layer-sizes]].
