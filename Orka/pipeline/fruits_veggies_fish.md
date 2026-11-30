# Пайплайн: WIECEJ FRUITS & VEGGIES і WIECEJ FISH

Складено 3.11.2026 лише з читання (пам'ять, транскрипт сесії `3a4a1c69…jsonl`, папки на X:). AE/Magnific/X: не чіпались. Загальні правила генерацій, файлів і цінувок дивись окремо в `00_general_rules.md`.

Хто за що (бриф 26.10, Teams): FRUITS_VEGGIES = анімаtik, стілки першою робила **Darya**, правки й відео веде **Artem**; FISH = **Marcin** (Artem Fish не робив, власного борду/проєкту AE по Fish в Artem немає).

---

## 1. WIECEJ_FRUITS_VEGGIES (animatik, 30 с)

### Шляхи
- Проєкт AE: `X:\BiedronkaAITest_231450\vfx\shots\Wiecej_Fruits_Veggies\compo\`
  - `WIECEJ_FRUITS_VEGGIES_v002.aep` (27–28.10), `WIECEJ_FRUITS_VEGGIES_v003.aep` (збережено 2.11 20:23; містить `Biedronka_Glass_end_animation_2`, `Biedronka_logo_glass_2027`, `W05A_Jablka`, `W44B_Cytryny_v01`, `mechanizm`, `XX procent taniej`). Звіт collect: `WIECEJ_FRUITS_VEGGIES_v002Report.txt` (збирав Mac).
  - Головний комп: `wiecej_fruits_veggies` (id 185, 30 с, 25 fps; 27.10 перейменовано на малі літери, файл не переймен.). Допоміжні: `Biedronka_logo_glass_2027`, `Biedronka start animation`, `Biedronka_End_animation`, `Biedronka_Start_animation_glass`.
  - Бекапи: `compo\_ai_progress\_backup\WIECEJ_FRUITS_VEGGIES_v003_20261027_pre_swap.aep`, `…_v002_20261027_pre_startend.aep` (MD5 звірено).
  - Збірки Mac: `…\shots\WIECEJ_FRUITS_VEGGIES_v002\` (collect з `(Footage)\IMAGES WIECEJ_FRUITS_VEGGIES`, AUDIO).
- genai: `…\Wiecej_Fruits_Veggies\genai\20261027\` (нові стілки `_v2`/`_v3`), `genai\video\` (`wide_family_fix_v001.mp4` 5,04 с 1928×1072 24 fps, папка `v001`). Старі версії `_A`/`_B` лишились в AE-папці `IMAGES WIECEJ_FRUITS_VEGGIES`.
  - Стілки 27.10: `02_03_jablko_w_domu_v2`, `02_02b_stol_owoce_v1`, `03_01_wsypywanie_borowek_v2`, `04_03_patelnia_z_gory_v2`, `04_05_zupa_mama_blender_v2`, `04_06_zupa_dzieci_v2`, `05_03_dziecko_rzodkiewka_v2`, `06_02_wybor_jablek_v2`, `06_02_jablko_START_topshot_v2`, `06_02_jablko_cenowka_END_v3`, `06_04_wybor_marchwi_v2`, `06_04_marchew_START_topshot_v1`.
  - Відео: `06_02_jablko_VIDEO_v1/v2.mp4`, `06_02_jablko_HOLD_kling_v1.mp4`, `06_04_marchew_VIDEO_v1/v2.mp4`, `06_04_marchew_HOLD_kling_v1.mp4`.
- Audio: `X:\…\audio\20261029\BIEDR_WIECEJ_FRUITS_AND_VEGGIES_30_PILOT+MX_20261029.wav` (30 с, пілот з музикою), `BIEDR_WIECEJ_FRUITS_AND_VEGGIES_NEW_MX_PRREV_20261029.wav`; раніше `BIEDR_WIECEJ_FRUITS_VEGGIES_PREV_0DB_20261026.wav`, `…FURTIS_AND_VEGGIES_PREV…`.
- Рендери (`X:\…\output\<дата>\`): `20261016\WIECEJ_FRUITS_VEGGIES.mp4` (перша версія Darya), `20261026\2300\…`, `20261027\wiecej_fruits_veggies\wiecej_fruits_veggies_002/003/004.mp4`, `20261028\wiecej_fruits_veggies_v001/v002/_m.mp4`, `…\WYSYLKAAA\WIECEJ_FRUITS_VEGGIES_ANIM.mp4` (ім'я за списком Піотра), `20261029\WIECEJ_FRUITS_VEGGIES_ANIM[_NEW_MUSIC].mp4`, `WIECEJ_Z_NOWYM_AUDIO\BIEDR_WIECEJ_FRUITS_AND_VEGGIES.mp4`, eng-версії (`… eng.mp4`, 29–30.10), **останні:** `20261102\WYSYLKA\WIĘCEJ F&V.mp4`, `20261103\WIĘCEJ F&V.mp4`, `20261103\eng_sub\WIĘCEJ F&V eng(.mp4/_2.mp4)`. Хто рендерив останні, у транскрипті немає.
- Клієнтські матеріали: `client\20261027_feedback\FeedbackF&V.mov` (голосові правки; Артем розшифровує сам), скрін правок Weronika (02 03 … 06 04), `client\20260923\NOWY_SKRYPT_STILO_OWOCE.jpeg`, `client\20261013_klatki_image\…`.

### Борд Magnific
- Борд Дар'ї (оригінал, не чіпати): `a312a988-85ea-4823-8c20-d4256f7f41ee`. Копіювати не можна (вже одного разу залило м'ясо; копію в корзину).
- Робочий борд Artem: **FRUITS_VEGGIES AP 01** `a315251c-8fc5-445e-8584-0fa7121fe64c` (у проєкті Biedronka (1) → папка Artem). Модель Nano Banana 2, 16:9, 3 генерації на ноду, кожна в список (`… — stills`).
- Структура: на кожен шот: ref (оригінал зі стілки з AE) + generator + list: 02 03, 03 01, 04 03, 05 03, 06 02, 06 04, 04 05b (мама з блендером), 04 06 (діти їдять, інша камера), 06 02c (рука бере яблуко з полиці), 06 04c (рука бере моркву), 06 02 END (око-рівень, рука як у Creation #2), 06 04 START (вид згори, рука як на цінівці).
- Окрема секція `FIX` (x≈6500–10000, y≈1000): `FIX · SRC wide family (to fix)`, `FIX · REF apple shot`, `FIX · PICK wide family still`, `FIX · PICK first frame (closer)`, `FIX · VIDEO Kling 3.0 — zoom out closer to wide` (5 с).
- Піки: `Creation #2` a609dc3b (яблуко згори), `#6` 00f3c0db (морква ціна), `#7` d5af2d0a (яблуко END), `#8` 68613231 (морква START).

### Стілки (як генерували)
- Nano Banana 2 (на 27.10), пізніше правило проекту: Seedream 5 Pro за замовчуванням (Nano Banana тягне в маджент).
- Референс = чистий оригінал стілки з AE (не скрін із куточком лого). Прикладу кольору й грейду додавали фінальний кадр яблука (темно-бірюзовий грейд за зауваженням Піотра).
- **Правка = переписати базовий промпт і запустити заново**, не генерувати з генерації. Помилково перевписаний яблучний промпт повернули до оригіналу.
- Правки Weronika: 02 03 яблуко без листя; 03 01 дві дівчини на фоні, більше блюру, без жовтої коробки; 05 03 лише редиска без зелені; 06 04 морква відділена від фону, ящик у правій частині; 04 03 сковорідка зверху; 06 02 яблуко зліва + місце під цінівку.
- Для відео: пара START/END (яблуко: старт згори, ліва рука в кремовому рукаві; фініш на рівні очей з вільним місцем під цінник; морква: старт нова згори, фініш наявний `06_04_wybor_marchwi_v2`).

### Відео
- Seedance 2.5 (`bytedance-seedance-pro-2.5`, 5 с, 1080p, noMusic, без SFX): перший/останній кадр, промпт-блоки `[STYLE]/[DURATION]/[FRAMES]/[CAMERA]`; одна камера: повільний crane-down від зеніту до рівня очей з нахилом вгору, рука з яблуком рухається разом із камерою.
- Kling 3.0 для HOLD і zoom-out (широкий кадр «сім'я в магазині»): камера їде **назад**, фільмове зерно, природні рухи людей, ніяких нових цінників, стіл не «їздить»; перший кадр ближчий, останній широкий (вибраний). Перша генерація збережена як `genai\video\wide_family_fix_v001.mp4`.
- Після імпорту Kling-кліпів: `footage.interpret conformFrameRate 25`.

### Цінувки
- Яблуко: PSD `W05A_Jablka` (comp `mechanizm`, 23–25 с на 27.10, потім 22–24 с з START/END); морква: `XX procent taniej` (25–27 с). Також у проєкті `W44B_Cytryny_v01` (+Alpha).
- Тип: власні марки/ціна: графіка поверх END-кадру (простір під цінник у кадрі). Тексти цінівок Артем міняє сам, Claude дає текст. Деталі й шаблони: `X:\BiedronkaPricesOnGoing2026_231510\client\NISKIE CENY`.

### Кінцівка
- Стара: `Biedronka_logo_glass_2027` (шар 2 на 27.10). Нова: `Biedronka_Glass_end_animation_2` у v003 (імпорт зроблений Артемом/пізніше). Угловий лого-шар у F&V не чіпали (правило: лишити як є).
- Бегова структура AE: аудіо; лого; Adjustment Layer 3 (27–57); `magnific fix-logos bag packshot` (27–30 с, пакшот з торбою); цінівка морква 25–27; морква END 25–27; цінівка яблуко 22–24; START морква 24–25; яблуко START 21–22; `06_01_sklep_plan_ogolny` 21,12–23,04; далі 05 03 … 01 01. Тайминг: старт 1 с, цінівка 2 с на кожен продукт.

### Завершено / відкрито
- Завершено: заміни 02 03, 03 01, 04 03, 05 03, 06 02, 06 04 в AE (шари перемасштабовано на 35,16 %, поз. 960/540); START/END яблука й моркви вставлені; рендери 02–04 від 27.10; wide-family zoom-out відео v001; рендери `WIĘCEJ F&V.mp4` 2–3.11.
- Відкрито (на 27–28.10): супи 04 05b/04 06 і «рука бере яблуко/моркву» 06 02c/06 04c чекали піку Артема; рішення Weronika прибрати кадр «глечик-блендер» і зробити по 2 стілки на пакшот (тайминг веде Артем); FIX wide-family (колір стін = яблучному шоту).

### Пастки й баги
- AE ID зсуваються, бо Артем редагує проєкт вживу: щоразу `ae_comp_info`, перевіряти відкритий файл (`ae_context`).
- Копія чужого борду Magnific захарастила борд м'ясом: брати окремі ноди через `spaces_add_creations`.
- Завантаження 06 04 (401) через друкарську помилку в URL: просити свіжий `creations_request_upload`.
- Знімок із сонечком у куті як ref давав лого в кадрі: брати чистий оригінал.
- Шар «mechanizm» і чернетка черги рендеру з шаблону вказували на `wiecej_fruits_veggies` (була успадкована черга): шлях перебито, Fruits не зачепило.
- Старі `_A/_B` ресурси не видаляти без прохання.
- Імена фінальних файлів: за списком Піотра `WIECEJ_FRUITS_VEGGIES_ANIM`; робочі: `wiecej_fruits_veggies_vNNN`.

---

## 2. WIECEJ_FISH (stillomatic, 30 с, виконавець Marcin)

### Що відомо (власних сесій Artem по Fish немає; все з файлової системи)
- Проєкт AE (збірка/reduce): `X:\BiedronkaAITest_231450\vfx\shots\WIECEJ_FISH_v003_reduce\WIECEJ_FISH_v003_reduce\WIECEJ_FISH_v003_reduce.aep` (collect 29.10 16:16 з Mac Marcin: `/Volumes/WORK/__POSTPRO_WORK/2026-10-26 - Biedronka B-DAY_FILMS/…`). Є `Adobe After Effects Auto-Save`, `(Footage)\AUDIO`, `(Footage)\IMAGES WIECEJ_FISH`, звіт `…Report.txt`.
- Компи: `WIECEJ_FISH` (головний), супери `sh_WIECEJ SMAKU`, `sh_WIECEJ DELIKATNOSCI`, `sh_WIECEJ KRUCHOSCI`, `sh_WIECEJ PYSZNOSCI`, `sh_WIECEJ PYSZNOSCI_2`; ефект Camera Lens Blur; `Overlord\Vector Smart Object_60-273.png` (графіка).
- Стілки (16 шт., структура сцен): `01_PSTRAGI` p01A, p02B, p03B, p05A, p07A; `02_LOSOS` p08B, p10B, p11A; `03_DORADA` p13B, p14B; `04_KREWETKI` p15A, p17C; `05_SKLEP` p19A, p19B, p20C_02; `06_PRZED_SKLEPEM` p25B. Джерело на Mac: `…/AI/WIECEJ_FISH/page2/images/…`.
- Audio: `BIEDR_WIECEJ_FISH_PREV_0DB_20261026.wav` (прев'ю), `X:\…\audio\20261029\BIEDR_WIECEJ_FISH_30_PILOT+MX_20261029.wav` (30 с, пілот з музикою; 16:12 29.10 також у `1630\`).
- Рендери (`X:\…\output\`): `20261026\2300\WIECEJ_FISH.mp4`, `20261027\WYSYLKA_KONIEC_DNIA\WIECEJ_FISH.mp4`, `20261028\WYSYLKAAA\WIECEJ_FISH_SUPPERS.mp4` (ім'я за списком Піотра), `20261029\WIECEJ_Z_NOWYM_AUDIO\BIEDR_WIECEJ_FISH.mp4`, `20261029\WYSYLKAAA\BIEDR_WIECEJ_FISH eng.mp4`, `20261030\WYSYLKA_1200\…eng.mp4`, **останні:** `20261102\WYSYLKA\WIĘCEJ FISH.mp4`, `20261103\WIĘCEJ FISH.mp4`, `20261103\eng_sub\WIĘCEJ FISH eng.mp4` / `eng_2.mp4`.
- Раніші матеріали: `client\20261026_archiw\Prices_Image_RYBY_CLEAN_mute.mp4`, `client\20260410_produkty_do_karuzeli_nowy_montaz_image\FISH_SPOT_1cutshort.mp4`.

### Борд / генерації / цінівки / кінцівка
- Борд Magnific по Fish у Artem **немає**; робота була в спільному просторі Marcin/Darya (за брифом «працюємо на одному space'і»). Піків Artem нема.
- Моделі, промпти й відео по Fish у цих транскриптах не зафіксовані. Для пайплайну брати той самий, що в F&V/MEAT/Charcuterie (Seedream 5 Pro, ref + generator + list, правка = перепис промпту, PICK-перейменування, Kling conform 25 fps).
- Цінівки/кінцівка Fish: у `aep` не зчитати (збірка reduce); Артем у цій сесії їх не змінював. Нову кінцівку (v012 `Biedronka_logo_glass_2026`, маркер 28,72) у цій сесії вставляли лише в MEAT, Charcuterie, Dairy.

### Відкрито / пастки
- Невідомо, чи вставлялась нова кінцівка і чи оновлені цінівки в Fish (останній рендер 2–3.11 після цього; уточнити в Marcin).
- Потрібна назва файлу за списком Піотра: `WIECEJ_FISH_SUPPERS`; наразі в `output\20261102–03` лежить `WIĘCEJ FISH.mp4` (з діакритикою, як усі WIĘCEJ-споти).
- Папка `WIECEJ_FISH_v003_reduce` це лише Mac-collect: не `compo`; для змін створювати робочу копію (правило: не перезаписувати чужі проєкти).
