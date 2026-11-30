---
name: reference-end-animation-v015
description: "Кінцівка «i dużo więcej» v015 (Tiago, 3.11.2026): як вставляти в 15 і 30 с споти, таймінги, пастки імпорту"
metadata:
  node_type: memory
  type: reference
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-11-03T14:57:28.880Z
---

Нова кінцівка замінила v012: `X:\BiedronkaAITest_231450\client\20261102_animacja_wiecej\Biedronka_Glass_end_animation_2\Biedronka_Glass_v015_end_reduce.aep`. Після імпорту: комп `Biedronka_logo_glass_2027` (30 с, один шар `Biedronka_End_animation`, in 27,16 с, довжина 5,88 с). У споті видно лише 1,88 с (source 27,16 → 29,04), тож кінцівка вирівняна по кінцю спота.

**Таймінг шару нової кінцівки (layer.create_footage / layer.replace_source з `item`):**
- **15 с:** `startTime -14.04`, `inPoint 13.12`, `outPoint 15.96`. Старий лого-шар (`LOGO_INTRO_CORNER`, `Biedronka_logo_glass_15` тощо) `outPoint 13.12`. Так Артем виправив у STEAK, DRAGON і PET FOOD 15.
- **30 с:** `startTime 0.96`, `inPoint 28.12`, `outPoint 30`. Старий лого-шар (`Biedronka_logo_glass_30`) `outPoint 28.12`.
- `end-word.png` вимкнений (напис «i dużo więcej» уже в анімації). Старі шари `…_2026` (v012) замінюються/видаляються.

**Пастки:** `project.import_file` імпортує в той проєкт, що зараз відкритий в AE (раз потрапило в чужий Troche Sensu, довелось видалити папку `project.delete_item`); перед імпортом `ae_context`. Не відкривати інший проєкт, якщо відкритий має незбережені зміни. `layer.replace_source` перейменовує шар за новим джерелом (стане `Biedronka_logo_glass_2027`). Нова версія проєкту = Save As (STEAK/DRAGON v003, PIES_KOT v007).

**Хто що:** STEAK, DRAGON FRUIT, PET FOOD (DOG_30 іграшки, DOG_FRIDGE_30, CAT_15, DOG_15) робить Артем; WIĘCEJ CHARCUTERIE/DAIRY/MEAT бере Pavel; F&V, FISH, biedrop поза його списком. Назви рендерів: `NAJLEPSZA_CENA_STEAK`, `NAJLEPSZA_CENA_DRAGON_FRUIT`, `PETFOOD_CAT_15`, `PETFOOD_DOG_15`, `PETFOOD_DOG_30`, `PETFOOD_DOG_FRIDGE_30`. Див. [[feedback-project-version-matches-render]], [[feedback-ae-render-queue-keep-old]], [[feedback-check-open-project-before-ae-ops]].

**Блюр (Weronika, 3.11.2026, STEAK і DRAGON):** `BLUR_END` (Fast Box Blur 0→8) має завершитись до входу анімації, інакше жовтий напис «NAJLEPSZA CENA…» і анімація «більше» виглядають як балаган. У STEAK ключі зсунуті на 12,72→13,12 с, у DRAGON так само (проєкт v004). Для інших спотів ставити блюр так, щоб на вході кінцівки він уже був повним.

**Режими кінцівки v015 (Артем, 3.11.2026, після зауваги Marcin про SCREEN):** у STEAK і DRAGON правильно так: в `Biedronka_End_animation` (comp з 7 шарів) режим **Screen** на шарах 4, 6, 7 (`Biedronka_End_white.mov`, `Biedronka_End_color.mov`, `White_AOV_Beauty.mov`); решта (лого, `i duzo wiecej anim2.mov`, `Biedronka.ai`) Normal. На першому шарі кінцівки в головному компі (`END_ANIM_v015`) увімкнений **rasterize** (collapse transformations), щоб Screen працював проти кадру, а саме лого не було на Screen. Розкладка однакова для всіх спотів. Скрипт-API (`layer.set_props collapseTransformation`) цей прапорець не змінює, режими читати теж не вміє: Screen ставить `layer.set_blend_mode`, rasterize вмикає Артем руками. Не робити тестів з перемиканням режимів у відкритому проєкті Артема.

**Як переносити rasterize на інші споти (3.11.2026):** API rasterize не ставить, але `layer.copy_to_comp` копіює шар разом із цим прапорцем. Тож: взяти шар кінцівки з rasterize з готового спота (STEAK `END_ANIM_v015`), в проєкті-приймачі `project.import_file` цього .aep (потім видалити імпортовані копії спотових компів, лишити комп кінцівки з Screen на шарах 4/6/7), скопіювати шар в споти `layer.copy_to_comp`, виставити таймінг (15 с: -14.04/13.12; 30 с: startTime 0.96, in 28.12, out 30), видалити старий шар. Перевірка: рендер з rasterize відрізняється від без нього (diff ≈ 11). Зроблено: DRAGON (v004), PET FOOD (MOJA_MA_PIES_KOT_v008).
