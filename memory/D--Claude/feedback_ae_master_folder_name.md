---
name: feedback-ae-master-folder-name
description: "У проєктах AE папку з головними компами називати __MASTER (два підкреслення), щоб була вгорі списку"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-11-05T16:38:12.983Z
---

Папку з головними (зведеними) компами спотів у проєкті AE називати **`__MASTER`** (два підкреслення), не `_MASTER`. Так вона сортується першою й лишається вгорі стеку.

**Why:** Артем 5.11.2026 після того, як я створив `_MASTER` у Schabowy_v04 (розкладка папок); одне підкреслення сортується нижче інших службових папок.
**How to apply:** при наведенні порядку в проєкті створювати `__MASTER` (перейменування: `item.set_props` з `name`). Решта: `STILLS` (підпапки за джерелом/датою), `AUDIO`, `PRICETAGS`, `_IMPORT`. Див. [[feedback-ae-spot-folder-layout]].

**2026-12-22:** Артем підтвердив: два підкреслення (`__MASTER`), хоча в CLAUDE.md ще стоїть одне (текст для вставки дано йому). Скрипти пайплайна Biedronka (`new_shot_project.jsx`, `new_shot.py`) з цього дня створюють `__MASTER`; старі проєкти з `_MASTER` не перейменовувати, `import_take.jsx` / `take_in.py` / `shot_index.py` читають обидва варіанти.
