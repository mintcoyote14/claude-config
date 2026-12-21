---
name: feedback-tv-safe-zones
description: "TV safe zones are sacred - nothing (legal, AI line, card, date, product text) may cross the inner safe frame; the AI legal stays at its own PNG position"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 40b6b5d4-31db-4663-99f1-adb64b6a7a39
  modified: 2026-12-20T17:42:47.797Z
---

TV safe zones are sacred and never violated (Artem 2026-12-20: «сейф зони - святе, пишеш в правило не порушувати їх»). The inner edge of the safety frame (`Ramka_Bezpieczenstwa` in the card PSDs, ~x 94-1826, y 54-1030 at 1920x1080; title safe = inner frame) bounds every graphic: legal, AI line, price card, date sticker, stickers.

- **AI legal never moves:** `AI_LEGAL.png` layer at position 960,540, scale 100 % (its own placement, text y 1005-1028 inside the safe frame) — «аі легал не рухаєш, він має бути на 100% по 960, 540».
- **The card legal moves UP from the AI line**, with one empty line between them (line pitch ~25 px for FuturaPT 9 pt): last legal line top = 955 → 1-line legal top 955, 2-line legal top 930. Never push the AI line down to make room.
- Check on a rendered frame with the safety frame turned on (or its bounds) before every output.

**Why:** the spots air on TV; anything outside the safe frame can be cut by the broadcaster.

**How to apply:** every price-card / packshot comp: read the card PSD safety frame, keep all graphics inside, legal stacked above the fixed AI line. Related: [[feedback-price-card-ai-legal]], [[feedback-price-card-legal-readable]], [[price-card-base-kawa]].
