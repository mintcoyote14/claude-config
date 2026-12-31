---
name: feedback-price-card-fit-still-first
description: Price-card shots - fit the still under the price card (AE mock + frame check) BEFORE making the video
metadata:
  node_type: memory
  type: feedback
  originSessionId: 40b6b5d4-31db-4663-99f1-adb64b6a7a39
  modified: 2026-12-20T16:49:02.006Z
---

Order for price-card shots: generate the still → put it under the price card in AE (or a frame mock) and check the layout → only then make the Seedance video. Artem 2026-12-20 (Mąka Tortowa): «спочатку приміряємо стілку під ценувку, потім вже робимо відео».

**Why:** the hand-held flour video was made from a still whose pack ran under the legal (bottom ~90 % of the height); the card position never changes and AE must not scale the shot, so a bad layout means a new still AND a new video.

**Scale headroom (Artem 2026-12-20):** «по суті можна робити меншу візку, ми його можемо збільшити по скейлу, бо випускаємо в 4к». The takes are 4K (still 5504 px, video finalize 3854x2152) in a 1920x1080 comp, so AE may scale the shot up to ~200 % without losing resolution. Prefer generating the pack a bit smaller with margin and framing it in AE (scale/position) over regenerating; this replaces the B-DAY «no scaling in AE» for 4K takes. The still and the video must then get the same scale/position.

**How to apply:** before any video snippet, read the card's PSD bounds (card, date, legal, stickers), place the still under the card in AE, render a frame, check: product not under card / date / legal, product ends ~2/3 of the height, label readable, legal readable. Report the frame to Artem; video only after his OK. Related: [[feedback-price-card-static-camera]], [[feedback-price-card-legal-readable]], [[feedback-psd-import-retain-layer-sizes]].

**Fingers (Artem 2026-12-20):** «пальці не повинні закривати фронт візки» — in hand-held pack stills the fingers hold the pack at its side / back edge only; no finger or thumb over the front label. Put it in every hand-held prompt.

**Artem 2026-12-22:** AE try-ons / fits of a plansza still are saved in the product's `<work>\dmp\`, not in `compo` (stage B project only). Pack size is checked against the card zones before the snippet runs (`card_zones.py zones`, `snippet_new.py --card`); a pack 7-91 % tall was missed on Cafe D'Or.

**Try-on card = red only (Artem 2026-12-22 «приміряємо лише червону ценувку»):** W01 MOJA MA = `X:\BiedronkaMojaMaWiecej2027_233050\client\PRZEDPRODUKCYJNE\20261201_CENOWKI_PACKSHOTY\MOJA_MA_GROCERIES\MAKA_TORTOWA_SUPERCENA_v01.psd`; other red ones `*_playbook_v01.psd` in `X:\BiedronkaMojaMaWiecej2027_233050\client\PRZEDPRODUKCYJNE\20261221\vincent-dudapolska_stilomatic_kawa_bez_apli_v01-jpg_2026-12-21_1617`; not WHITE, SEMI_TRANSPARENT, apla or bez_apli.

**Leave a reserve: the pack a bit SMALLER than the zone limits allow** (Artem 12-22: «всеодно треба робити запас і робити візки трохи меншими, щоб потім скейлити їх в афтері»): the zones are the maximum, not the target; the final size is set by scaling in AE (4K still in a 1920 comp). Keep free room around the pack too, so nothing gets cut when scaled.

**AE project names (Artem 2026-12-22):** week code + product name + number, no suffixes such as `_fit`: `W01_kielbasa_zywiecka_v001.aep`.

**Always, unasked (Artem 2026-12-31):** «коли кидаємо стілку в ае - приміряємо ценувку»: a still in AE = still + price card over it, never the bare still.
