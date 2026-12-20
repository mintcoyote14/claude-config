---
name: feedback-price-card-legal-readable
description: Price-card exports - check the white legal line is readable; on a light background put a blurred dark shape (50 %) under it
metadata:
  node_type: memory
  type: feedback
  originSessionId: 40b6b5d4-31db-4663-99f1-adb64b6a7a39
  modified: 2026-12-20T16:10:33.169Z
---

Before every price-card (cenówka / plansza) export, check that the legal line at the bottom is readable over the shot. The 2026 PSD legal is small white text; on light backgrounds (lace tablecloth, white counters, bright windows) it disappears.

Fix (Artem 2026-12-20, Cafe d'Or): a shape layer under the legal, darkened and blurred (Fast Box Blur), at 50 %, between the price-card layer and the video. Quote: «я додав шейп розблюрений на 50% під легалом, щоб він був читабельний, це треба перевіряти».

**Why:** the legal is mandatory text; the client must be able to read it.

**How to apply:** after building the AE comp, render a frame and crop the bottom ~200 px (legal band) to look at it; if the text is low-contrast, add the blurred shape (or tell Artem) before any output render. Also choose still compositions with a calmer, darker bottom band when possible. Related: [[packshot-rules-2027]], [[feedback-psd-import-retain-layer-sizes]].
