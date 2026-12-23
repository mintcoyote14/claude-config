---
name: feedback-colour-in-ae-artem
description: "Watch every Nano Banana generation for magenta and measure it before showing; no colour effects in Artem's AE comps (he grades himself)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-22T15:21:31.614Z
---

Nano Banana 2.1 regularly drifts to a magenta cast (measured 2026-12-01: neutrals ~+2 magenta vs the real store's ~−4 green under fluorescent light). Artem corrects colour in After Effects himself (Levels, Selective Color, Add Grain, later Marcin Struniawski's plugin). Do NOT add colour-correction effects to his AE comps; when asked about colour, measure and report, and fix it upstream in the prompt.

**Why:** Artem (2026-12-01) after I added a green photo filter on the tomato still: "не треба, я сам поправлю в афтері".

**How to apply:** in Nano Banana prompts for store shots add a line that neutrals (ceiling, white lights, floor tiles) are neutral to very slightly green like a real fluorescent-lit store, never pink or magenta; skin natural, not pink. Leave AE grading to Artem. Related: [[packshot-rules-2027]], [[feedback-seedance-gen-route]].

**Chained edits stack the cast (fish_piekarnik 2026-12-11):** each Nano Banana edit made from the previous take adds magenta: mean (R+B)/2−G went +0.025 (v1) → +0.040 (v2) → +0.050…0.057 (v3), against +0.018 in the real previous shot; Artem: «нано банана пішов в мадженту сильно». In every edit-from-a-take prompt add a COLOUR block (match the target shot's balance, warm = yellow-orange not pink, whites/greys/shadows neutral) and measure the result against the target before chaining further.

**Rule (Artem 2026-12-22: «слідкуй за маджентою в генераціях з генерацій в нано банана - в правило»):** every Nano Banana take is measured for magenta against the grade source before it is shown as good or released ((R+B)/2−G in shadows and neutral mids, plus a look); say the numbers when it drifted. Also written in `D:\Biedr\_tools\cards\price_card_shot.md`, Hard rules. It was missed on the pomidor still 12-22: V02 sat +3..+4 more magenta than the store frame and went to output without a word.

**Generation from a generation (Artem 2026-12-22):** «нано банана йде дуже в мадженту, коли йде генерація з генерації - треба контролювати колір». No chains of edits: start from the earliest clean version with all fixes in one prompt; measure every result against its input and the grade source before showing it. First choice for any change (Artem, same evening): «краще поправити базовий промпт» = correct the base prompt and generate again from the original refs, not an edit of a take.
