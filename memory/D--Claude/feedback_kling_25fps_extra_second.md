---
name: feedback-kling-25fps-extra-second
description: Kling-клипи (24 fps) після імпорту в AE інтерпретувати на 25 fps; при генерації закладати це й зайву секунду на монтаж
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-10-29T09:52:07.239Z
---

Після імпорту кожного Kling-клипа в AE одразу `footage.interpret` з `conformFrameRate: 25` (comp 25 fps, Kling віддає 24 fps). Клип після цього коротшає на ~4% (3,04 с → 2,92 с).

**Why:** користувач прямо сказав 2026-10-29 для всіх майбутніх генерацій; без conform рух не збігається з 25-fps монтажем, а conform вкорочує шар, і кінці in/out в шарах підрізаються.

**How to apply:** при виборі duration генерації рахувати довжину шоту в 25-fps компі + ~1 с запасу для монтажу, з поправкою на 4% (duration × 0,96), округлити вгору до цілої секунди (мінімум 3). Після імпорту: conform 25 перед створенням шару, потім перевірити, чи in/out не підрізались. Див. [[feedback-render-no-offers]] для інших правил роботи з AE.
