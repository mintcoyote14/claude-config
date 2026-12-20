---
name: feedback-price-card-ai-legal
description: "Every price-card shot gets the AI legal line «Animacja stworzona przy pomocy AI.» as the next line under the card's legal"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 40b6b5d4-31db-4663-99f1-adb64b6a7a39
  modified: 2026-12-20T16:58:11.597Z
---

Every price-card comp (AI-generated shot) gets the AI legal: `X:\BiedronkaPricesOnGoing2026_231510\vfx\assets\AI_LEGAL\AI_LEGAL.png` (1920x1080 RGBA, one line «Animacja stworzona przy pomocy AI.» at x 105-456, y 1005-1028). Artem 2026-12-20: «треба всюди додавати цей аі легал».

The PNG's own position overlaps the card legal (cards end around y 1016), so place it as the next line under the card's legal, left-aligned with it: in the 2026 SUPERCENA / NOWA CENA cards that is layer position (964, 553) (= +13 px down, +4 px right). Check the legal band on a rendered frame (readable, under Artem's blurred shape if there is one).

**Only if missing** (Artem 2026-12-20: «якщо в легалі це є, то не додаємо»): many 2026 cards already end with «Animacja stworzona przy pomocy AI.» in their legal (e.g. W33A, W37A, W43B oil cards) — read the card legal first; add AI_LEGAL.png only when the line is not there.

**How to apply:** add layer `AI_LEGAL` (Sandstone, above the take, under or next to the card) to every price-card `_MASTER` comp before output; done 12-20 in MAKA and KAWA projects. Related: [[feedback-price-card-legal-readable]], [[feedback-price-card-fit-still-first]].
