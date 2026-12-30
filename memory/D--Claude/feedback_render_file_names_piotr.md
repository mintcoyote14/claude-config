---
name: feedback-render-file-names-piotr
description: "Piotr: назви файлів-рендерів Biedronka; список 29.10.2026 (SUPPERS/ANIM) замінено новим від 24.11.2026 (_eng)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-11-24T09:03:40.314Z
---

Piotr Kłosowicz у Teams («Everyone», 24.11.2026 09:53, скрін від Артема): «trzymajmy się takiego nazewnictwa spotów». **Актуальний список** (замінює старий від 29.10 із суфіксами SUPPERS/ANIM):

- WIECEJ_FRUITS_AND_VEGGIES_eng
- WIECEJ_DAIRY_eng
- WIECEJ_FISH_eng
- WIĘCEJ CHARCUTERIE eng
- WIĘCEJ MEAT eng
- MOJA MA SNACKS BEVERAGES SWEETS
- MOJA MA SNACKS BEVERAGES SWEETS_checkout
- MOJA_MA_GROCERIES
- MOJA_MA_HOME_CARE
- MOJA_MA_PROMOTIONAL

Роздільники на скріні не однакові (де підкреслення, де пробіли), копіювати як у списку. Для файлів з пробілами й діакритикою в AE лишати саме так, у текстових нових (скрипти, папки) діакритику не вживати.

Старий список (29.10.2026, лише історія): MOJA_MA_DETERGENTS_PERSONAL_HIGIENE, MOJA_MA_GROCERIES_ANIM, MOJA_MA_PROMOTIONAL_MECHANISM, MOJA_MA_SNACKS_BEVERAGES_SWEETS, WIECEJ_*_SUPPERS, WIECEJ_FRUITS_VEGGIES_ANIM, NAJLEPSZA_CENA_DRAGON_FRUIT, NAJLEPSZA_CENA_STEAK_ANIM. Для спотів, яких нема в новому списку (DETERGENTS/HIGIENE, NAJLEPSZA_CENA, PET FOOD), спитати Артема.

**Why:** Piotr просить усіх тримати єдине найменування спотів; Артем раніше вимагав зважати на назви при рендері.
**Суфікс `_eng` Артем НЕ ставить** (24.11.2026): його рендери без субтитрів, субтитри додає потім DI, тому `_eng` це не його. Для Dairy назва `WIECEJ_DAIRY` (+ версія за потреби, наприклад `_v011`), аналогічно для інших спотів без `_eng`.

**How to apply:** перед кожним `render.set_output` брати назву з нового списку без `_eng` (для Dairy: `WIECEJ_DAIRY`, суфікс версії/дати за потреби `_v011`, уточнити в Артема). Уже зроблені рендери (наприклад `WIECEJ_DAIRY_SUPPERS_v010.mp4`) не чіпати. Див. [[feedback-no-render-offers]].

Biedronka 2027 (Piotr, Teams 2026-12-29; Artem 2026-12-30): final films, their frame sequences and emission files are named `BIEDR_<KAMPANIA>_<KATEGORIA>_T<n><A|B>_<PRODUKTY>_<seconds>`, e.g. `BIEDR_WIECEJ_MEAT_T1A_UDO_MIELONE_30`. The master comp in AE gets this name from the start. Existing comps and files are not renamed.
