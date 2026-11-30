---
name: biedronka-spot-assembly-mistakes-2026-10-27
description: "Дві помилки в збірці спотів (W44B_1, W45A_1 FRESH і ін.): PREVIEW без 50% opacity; анімовані стікери обрізані inPoint замість зсуву старту на 10-й кадр"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8b735979-9994-46a1-a6e0-bebb634e71eb
  modified: 2026-11-02T10:06:38.481Z
---

Зауваження користувача 27.10.2026 по спотах, які я склала (FRESH W44B_1 Łosoś/Krewetki/Schab, W45A_1 Udo/Ser/Wedliny; ймовірно й раніші 20–27.10). Він сказав: нічого не міняти, лише занотувати, поправить сам.

1. **PREVIEW (комп цінівки першим шаром) має бути з Opacity 50% + guide.** Я ставила `layer.set_props props:{opacity:50}`: операція відповідає `updated:1`, але прозорість НЕ змінюється (перевірено `property.get`: 100). Правильно: `property.set property:["Transform","Opacity"] value:50` (+ `layer.set_guide guide:true`). Після виставлення перевіряти `property.get`, а не вірити `updated`.
2. **Анімовані стікери (`pakowany_anim`, `produkty_chlodzone.mov`, `sticker_LG` тощо) не обрізати через `inPoint 0,4`, а ПЕРЕНОСИТИ початком на 10-й кадр (0,4 с):** весь шар (разом з ключами) зсунути `layer.set_timing shift:0.4` / `startTime:0.4`, так, щоб анімація стартувала з 0,4 с; `inPoint` лишити початком шару (не підрізати старт), `outPoint` до 9,68 (або comp). У `pakowany_anim` я ставила `inPoint 0,4` при `startTime −2,68` — це обрізання; у `produkty_chlodzone` `startTime 0,4` + `inPoint 0,4` (ок за змістом, але перевіряти, що in = start).

3. **При підміні цінівки (replace) прев'ю теж обов'язкове (повторилось 02.11.2026, W45B_1 Żele):** перший шар = новий комп цінівки, **увімкнений**, guide, Opacity 50 (`property.set`), режим накладання **Normal** (`layer.set_blend_mode mode:"normal"`; у колег буває інший), outPoint до кінця оферти. Якщо шар у колег був вимкнений, увімкнути. Імпорт PSD може прийти з 24 fps і тривалістю 4 с, тоді `comp.set_props` комп цінівки duration як в оферті і 25 fps, інакше прев'ю зникає після 4 с.

**Why:** користувач бачить обрізаний замість зсунутого старт; прев'ю без 50% закриває цінівку під час звірки.

**How to apply:** у кожній новій збірці після `PREVIEW` перевіряти Opacity=50 через `property.get`; для анімованих стікерів дивитись `layer.info`: `inPoint == startTime`, перший ключ на 0,4 с. Пов'язане: [[biedronka-spot-assembly-skill]], [[biedronka-different-people-per-offer]].
