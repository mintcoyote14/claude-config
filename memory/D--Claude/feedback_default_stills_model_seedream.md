---
name: feedback-default-stills-model-seedream
description: "Основна модель для стілок Biedronka з 29.10.2026 — Seedream 5 Pro (не Nano Banana): нові генератори ставити на неї"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-12-22T01:03:26.216Z
---

**Superseded for Biedronka 2027 stills in Orkan Flow (noted 2026-12-22):** there the default is Nano Banana (Artem 2026-12-14 evening, confirmed 12-19; D--Biedr memory `feedback-stills-model-nano-banana`, card `D:\Biedr\_tools\cards\shot_gen.md`). The text below is the Magnific rule of 2026-10-29.

Стілки (перші/останні кадри, KV-кадри, лімбо, стенди) генерувати на **Seedream 5 Pro**: `mode: seedream-5-pro`, `resolution: 2k`, `aspectRatio: 16:9`, `numberOfGenerations: 2`. Вихід 2560×1440, в AE масштаб 75 %. Nano Banana Pro/2 не брати за замовчуванням. Старі записи в пам'яті, де модель проєкту Nano Banana (Charcuterie та ін.), застарілі для нових генерацій.

**Why:** 29.10.2026 Nano Banana Pro стабільно тягнув у пурпур/мадженту, Seedream дав стабільний кіно-колір. Артем: «перемкнемо в пам'яті сідрім на основний генератор стілок».

**How to apply:** у промпті референс кольору — затверджена стілка в потрібному лукові (для PET FOOD це s03 / нові Seedream-кадри). Блок «Look: real 35 mm film… no magenta cast» лишати. Якщо Seedream не вийде, пробувати Seedream 4.5, а не Nano Banana. Відео як і раніше Kling 3.0 / Seedance 2.5. Див. [[project-pet-food-pupile]], [[feedback-rewrite-base-prompt-not-regen]].
