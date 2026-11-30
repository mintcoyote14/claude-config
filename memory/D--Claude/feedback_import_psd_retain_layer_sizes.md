---
name: feedback-import-psd-retain-layer-sizes
description: "PSD цінівок в AE імпортувати як Composition – Retain Layer Sizes (COMP_CROPPED_LAYERS), для ренджу і для всіх наступних, які Артем назве"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-11-23T16:10:41.565Z
---

Цінівки з PSD імпортувати в AE як **Composition – Retain Layer Sizes** (`ImportAsType.COMP_CROPPED_LAYERS`), а не як звичайний `COMP`. Це стосується range сирів (W45A) і всіх наступних PSD, які Артем назве. Не імпортувати наперед усі файли з папки.

**Why:** Артем 23.11.2026 (Więcej Dairy): я імпортував усі чотири PSD із 20261123_CENOWKI, він уточнив «не ці, а для ренджу і всі наступні, які я скажу». Звичайний `COMP` дає шари на весь документ, і довелося ставити маски «tag only».
**How to apply:** усі цінівки (комп'зи й їхні `... Layers`-папки) складати в папку проєкту `CENOWKI` (так Артем сказав 23.11.2026; у Dairy v10 це колишня `20261123_CENOWKI`), імпорт у неї, комп називати як файл; у комп'і вимкнути `plansza` (товар і фон), лишити дату, стікери й легал, якщо Артем так сказав. Зайві мої імпорти видаляти разом з їхніми footage. Копії PSD робити в папку `client\YYYYMMDD_CENOWKI` з перевіркою MD5.
