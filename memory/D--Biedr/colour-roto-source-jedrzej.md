---
name: colour-roto-source-jedrzej
description: "Jędrzej's tip (Teams 12-11, shared by Artem «на майбутнє»): several people + product in ONE Seedance pass via colour-filled roto mattes in the source + prompt colour -> what"
metadata:
  node_type: memory
  type: reference
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-11T11:13:38.122Z
---

Jędrzej Sosnowik (Teams, 2026-12-11 11:56) wrote how he swapped several people and a product in one pass, MOJA MA MEAT `meat0140` (`meat0140_5.mp4`, `meat0140_v001.mp4`). Artem forwarded it as a note «на майбутнє».

**How it works:**
- Roto every person and the product in the shot.
- Fill each one with its own flat colour in the source video, for example woman = magenta, man = blue, product = green.
- The prompt says which colour becomes what.
- Give all assets (actor photos, product).
- Add one still from the middle of the shot where all elements are visible.
- Result: one generation, no extra passes.

**His observation:** the more a person is covered by the shape, the better the character transfers, but the fewer of the plate actor's emotions survive.

**How to apply:** allowed since Artem's 12-11 rule ([[feedback-no-masks-tracking-seedance]]): masks and marked sources are fine when the roto is clean. It is an option for multi-person swaps besides the mannequin route ([[mannequin-route-faces]]). A rough roto won't do; fine roto of people is Artem's work in AE unless I can make it precise.

**2026-12-18, used on char0150 (WIECEJ CHARCUTERIE). Worked: 4 people + fridge wall in one 4K pass.**
- Colours: PURPLE father, GREEN mother, RED son, BLUE daughter, YELLOW fridge wall.
- Rules that held: the colours are labels only, never clothes colours (said in the prompt and repeated in AVOID); fill each person fully; anything unfilled stays as the plate; refs image 1..N in ref order, roto = Video 1.
- Caveats:
  - «NO bag» still produced a bag on the mother; phrase it positively or run an edit pass.
  - For small coloured things (glasses) say «exactly as in image N».
  - The AI fills the pillarbox bars, so an X-scale is needed.
  - The take came out 4–6 levels brighter.
- An option for selected multi-person shots, not the default.
- Skill ai-video-edit section 4F; full prompt and template in `references/colour-roto-multi-person.md`.
