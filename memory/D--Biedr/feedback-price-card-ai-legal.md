---
name: feedback-price-card-ai-legal
description: "One AI legal «W materiale wykorzystano animację AI.» for spot and cards; full stop in every new spot; check what the agency sends"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 40b6b5d4-31db-4663-99f1-adb64b6a7a39
  modified: 2026-12-20T16:58:11.597Z
---

Every price-card comp (AI-generated shot) gets the AI legal: `X:\BiedronkaPricesOnGoing2026_231510\vfx\assets\AI_LEGAL\AI_LEGAL.png` (1920x1080 RGBA, one line «Animacja stworzona przy pomocy AI.» at x 105-456, y 1005-1028). Artem 2026-12-20: «треба всюди додавати цей аі легал».

The PNG's own position overlaps the card legal (cards end around y 1016), so SUPERSEDED 12-20: the AI line never moves — layer at 960,540, scale 100 % (TV safe zone, see [[feedback-tv-safe-zones]]); the card legal moves UP above it. Check the legal band on a rendered frame (readable, under Artem's blurred shape if there is one).

**Only if missing** (Artem 2026-12-20: «якщо в легалі це є, то не додаємо»): many 2026 cards already end with «Animacja stworzona przy pomocy AI.» in their legal (e.g. W33A, W37A, W43B oil cards) — read the card legal first; add AI_LEGAL.png only when the line is not there.

**Gap (Artem 2026-12-20):** «між основним легалом і аі має бути 1 рядок відступу» — one empty line (one line pitch, ~25 px for FuturaPT 9 pt) between the last line of the card legal and the AI line: AI text top = legal bottom + ~27 px. AI_LEGAL stays at 960,540 (text top 1005); last legal line top = 955 → MAKA 2-line legal top 930.

**How to apply:** add layer `AI_LEGAL` (Sandstone, above the take, under or next to the card) to every price-card `_MASTER` comp before output; done 12-20 in MAKA and KAWA projects. Related: [[feedback-price-card-legal-readable]], [[feedback-price-card-fit-still-first]].

**Wording changed (Artem 2026-12-23, agreed with the agency in Teams, confirmed by lawyers):** for 2027 there is ONE AI legal, the same in the spot and on the cards: «W materiale wykorzystano animację AI». It replaces «Obraz stworzony przy pomocy AI.» / «Animacja stworzona przy pomocy AI.» on every card, so a card that carries an older wording gets that line swapped, not kept.

**In a spot edit (Artem 2026-12-23, «аі легал має бути спільний»):** ONE AI legal layer in the spot comp (`LEGAL_AI_COMMON`, on top of cards and plansze) serves the spot; the AI line inside the card comps is off. TIMING, 2026-12-31 15:34 (producer Weronika, Artem: «перероби своє правило про аі легал під це»): first 5 s of the spot + every plansza + 5 s at the end, not counting the part where the couple goes into blur; at the end it fades out on opacity before the end animation (flying title «i dużo więcej», then blur) starts, Artem: «щоб не зачепити анімації». Replaces both «no legal on the last shot» and «whole spot». Only F&V T1B and spots assembled from then on; the other spots are not changed. Old agency line stays masked out in the card.

**Artem 2026-12-30:** the common line is agreed, but the agency sometimes still sends the old one (normal for them): check the legal on what arrives and on the finals, do not trust the delivery. PNG with the new line: `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\Skrypty\LEGAL_AI.png` (1920x1080, 960,540); the 2026 `AI_LEGAL.png` has the old wording.

**Full stop (merged from feedback-ai-legal-full-stop):**
AI legal in every NEW spot ends with a full stop: «W materiale wykorzystano animację AI.» (Artem 12-30). Already assembled spots stay as they are. `vfx\assets\Skrypty\LEGAL_AI.png` (12-29 17:05) already has it; the text layer LEGAL_AI_COMMON copied from older spots does NOT: check and add it. A PNG without it = a corrected copy, never the original overwritten.

**Why:** Mateusz (producer) asked for it in MIX T1A; Artem made it the rule for the next spots.
**How to apply:** when assembling a spot, read the end of the AI line on a rendered frame. Related: [[feedback-price-card-ai-legal]].
