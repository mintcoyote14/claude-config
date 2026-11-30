# WIECEJ CHARCUTERIE: пайплайн (стан на 3.11.2026)

Власник: Артем (a.popyk). Інші: Pavel = DAIRY, Marcin = MEAT + FISH, Darya = KV/текстові кадри + F&V, Leszek = NAJLEPSZA, Weronika = клієнтський контакт (кінцівка, лада, аудіо). Бриф від 26.10: 13 фільмів (10 стілкоматиків + 3 аніматики), якість як MOJA MA + NAJLEPSZA.

## 1. Шляхи
- **AE-проєкт:** `X:\BiedronkaAITest_231450\vfx\shots\Wiecej_Charcuterie\compo\wiecej_charcuterie_still_v001…v009.aep`. Поточний: **v009** (збережений 2.11 20:18). Резерви: `compo\_ai_progress\_backup\` (є `…_v005_20261027_pre_swap.aep` та ін.).
- **Версії по днях:** v001–v004 26.10, v005 27.10, v006 28.10, v007 29.10, v008 2.11 14:28, v009 2.11 20:18. Старі версії не чіпати.
- **Комп:** `_MASTER` → `WIECEJ_CHARCUTERIE` (малими літерами назва компу за проханням 26.10), 1920×1080, 25 fps, 30 с. Папки в проєкті: `STILLS` (усі стілки), `VIDEO` (відрендерений референс `WIECEJ_CHARCUTERIE_SUPPERS.mp4`).
- **Стілки на диску:** `…\Wiecej_Charcuterie\genai\20261026` (5504×3072: 01a_MASTER, 01b…, 02…, 03…, 04…, 05_teen_bite, 06a–06e, 07_leaving_store), `genai\20261027` (раунд 4–5: 02_ham_macro_v3, 03_kielbasa_pov_cut_v3_loft, 03c_…_v3_kielba, 04_family_table_terrace_v2, 06b_man_pack_v8_actor7, 06b_pack_left_v9_actor7, 06d_counter_handover_v2, `WIĘCEJ JAKOSCI.png`), `genai\20261102` (кадри з LADA: `6d_lada_real_footage_v2`, `6d_lada_template_SNIADANIE_v3`, `6d_lada_pakunek_klientka_v1`).
- **Аудіо:** `X:\BiedronkaAITest_231450\audio\20261029\1630\BIEDR_WIECEJ_CHARCUTERIE_30_PILOT+MX_20261030.wav` (рівно 30 с; обрано 2.11 за вказівкою Weronika; папка `1949` має новіші, якщо «i dużo więcej» не чути).
- **Рендери:** `output\20261026\wiecej_charcuterie\v001–v005`, `output\20261027\wiecej_charcuterie\v006–v007`, `output\20261028\wiecej_charcuterie\v008`, `output\20261029\wiecej_charcuterie_v07.mp4`, `output\20261102\wiecej_charcuterie_v009.mp4` (оновлювався 4 рази 2.11, останній із новою кінцівкою). У `output\20261103` лежить `WIĘCEJ CHARCUTERIE.mp4` (21:46 2.11, випуск) і `eng_sub\WIĘCEJ CHARCUTERIE eng.mp4`, `eng_2.mp4` (англійські субтитри, робить DI/окремо).
- **Офіційна назва за списком Піотра:** `WIECEJ_CHARCUTERIE_SUPPERS` (HIGIENE/SUPPERS з двома P). У проєкті рендери звались `wiecej_charcuterie_vNNN`; на випуск у `output` пішло `WIĘCEJ CHARCUTERIE.mp4`.
- **Допоміжне:** `D:\_AI_\wiecej_refs\` (WIECEJ_FRUITS_VEGGIES, WIECEJ_IMAGE, BAKERY_30), `D:\_AI_\lada_refs\`, `D:\_AI_\REFERENCJE\`, `D:\_AI_\video\60_DoMojejIde_Clean.mov` (look-референс), скрипт `X:\_users\ArtemP\temp\Biedronka 2027-WIP_LR.pdf`, `D:\Claude\Orka\biedronka-reference-library.md`.

## 2. Борд Magnific
- Робочий: **`a312b2c4-ebe5-4884-82e5-2547c04d56b9`** (`WIECEJ_CHARCUTERIE AP 01`, у проєкті Biedronka (1) / папка Artem). Попередній: `a312997e-3db1-477c-9f73-7fd4a9852453`.
- **Структура (26.10):** панель SHARED REFS (21 реф: пачки, магазин 015/01074/01123, TLO_Wedliny, кадри лади, front 04, торба, лого, grade) + панель CHARCUTERIE 30'' з під-панелями по сценах (CHARACTERS man/teen, SCENE 1–7), кожен генератор → List «<шот> — stills». Сцени: 1a, 1b, 2, 3, 4, 5, 6a–6d, 7 (+ 2c, 3c, 4c, 6b2, 6b ae 01/02, 6e).
- **Герої:** `man — GPT Flare` і `teen — GPT Flare` обрані референсами для всіх сцен. `1a MASTER` (друга генерація 1a, creation `LwMlifEswO`) = затверджена база кімнати для сцен 1–3.
- **Позначки:** винесені кадри Артем переносить сам (`Creation #N`), перейменовувати в `<шот> · опис · Seedream`; стару винесену ноду з того ж списку видаляти.

## 3. Як генерували стілки
- **Модель:** спершу Nano Banana 2/Pro (`imagen-nano-banana-2` = «Google Nano Banana Pro», 75 кредитів за 2K) і GPT 2.5 Flare (`gpt-2-mini`); раунд 1 відхилено (пласко, «ШІ-шно», руки крізь скло). З 26.10 вечора лишився **Nano Banana Pro, по 3 генерації на ноду** (запускати `spaces_run` тричі паралельно, списки накопичуються). З 29.10 загальне правило для стілок: **Seedream 5 Pro** (2K, 16:9); Nano Banana тягне в маджент.
- **Раунди:** R2 (26.10 день): сцени 1–3 як зв'язаний набір, бутерброд у центрі, шинка збоку, фронтальна камера з порожнім місцем зліва/справа під супери «WIĘCEJ ___»; 2 = верхній вид (інший кут для читабельності монтажу); ковбаса wiejska = підкова, груба. R3 (26.10 вечір): прибрано GPT-сцени, пачки Kraina Wędlin прибрано зі сцен 1–3 («no packaging in frame»). R4 (27.10, поправки клієнта): сцени 2, 2c, 3, 3c — інші люди/кухня/бутерброд/шинка; 6d = закрита пачка, яку передають в руки. R5 (27.10): 02 і 2c як на `szynka 01`, 3c як `kielba 01` (інша ковбаса), 04 нова обстановка/страви/люди (літня тераса), 06b = пачка в лівій половині кадру з розфокусом фону; чоловік у 06b замінений на актора з `7 STILL` (henley), без годинника.
- **Реф-підходи:** look-кадри з `60_DoMojejIde_Clean.mov` за номером кадру AE (00308, 00399, 00359, 01152); реф лади з `X:\BiedronkaLadaMiesna2026` (шаблон `Montaz_Spot_v05.aep`, рендер кадрів з вимкненим `Logo_Outro_16_9`); `pack szynka` реф у 6d (але високі референси дають чорні бічні смуги).
- **Промпти:** прозою; без `NEGATIVE:` рядків (стиль Darya лише приклад); Nano Banana = проза, GPT = сегментований бриф. Праве: правка = переписати промпт у тому ж генераторі й перезапустити (не gen-from-gen), без зайвих нод.
- **LADA:** 2.11 Weronika: стілки з ладою мають бути **лише зі справжніх зйомок**. 6d замінено на кадр SNIADANIE (12,6 с), `genai\20261102\6d_lada_template_SNIADANIE_v3.png`, scale 100 (1920×1080).

## 4. Відео
- Спот 30 с = **стілкоматик** (кадри з масштабом/переходами в AE, без Kling). Відео-генерацій для Charcuterie не було. Референсний `WIECEJ_CHARCUTERIE_SUPPERS.mp4` лежить у папці `VIDEO` проєкту.
- **Таймінг v003 (під VO, 26.10):** 1a 0–2,56; 1b –4,96; 2 –7,16; 3 –10,28; 4 –13,52; 5 –15,4; 6a –18,6; 6b –21,12 (з розбиттям на два шари 06b, шар 16 = нова версія з пакетом зліва, scale 35,16 %); 6c –23,68; 6d –26,88 (потім 21,4–22,6 після правок); 7 –30. Розкладено за паузами VO + бітова сітка ~0,64 с, не транскрибовано. Тайминг під голос ставить Артем.

## 5. Цінувки
- Правило: цінувки робить Артем сам; промпти не згадують цінник, лишають місце; тип за брендом: власна марка Biedronka = ціновий цінник, чужа = механіка; шукати схожий шаблон у `X:\BiedronkaPricesOnGoing2026_231510\client\NISKIE CENY`, давати текст.
- **Шинка Gusto Bello Prosciutto Crudo, 100 g** (кадр 6b): на кадрі шаблон з «Z KARTĄ LUB APKĄ / 2+1 GRATIS / WSZYSTKIE WĘDLINY W PLASTRACH GUSTO BELLO». Тексти 2.11 за шаблонами: варіант 1 «DRUGI 50% TANIEJ*», варіант 2 «DRUGI ZA 3 zł*», варіант 3 з ціною: `PRZY ZAKUPIE 2 / SUPERCENA / KAŻDA Z 2 SZTUK / 6,99 / Szynka Prosciutto Crudo Gusto Bello, 100 g: dojrzewająca, w plasterkach / Cena za 1 szt. 9,49 bez karty MB`. Для шаблону «зі свининою» (30% TANIEJ): `30% TANIEJ / 6,99 /szt. / Szynka Prosciutto Crudo Gusto Bello w plasterkach dojrzewająca, 100 g / 6,99 zł/100 g / Cena przed obniżką 9,99 / Cena poza promocją 9,99 9,99 zł/100 g`. Ціни демонстраційні, реальні дає Biedronka; «/kg» замінив на «/szt.», якщо лишати «/kg», велика ціна `69,90`.
- Артем сам додав цінники в проєкт 2.11 вдень (після цього робили кінцівку).

## 6. Кінцівка (лого «i dużo więcej»)
- **Принцип (2.11):** імпортувати `X:\BiedronkaAITest_231450\client\20261102_animacja_wiecej\Biedronka_Glass_end_animation\Biedronka_Glass_end_animation\Biedronka_Glass_v012_end_reduce.aep` (комп `Biedronka_logo_glass_2026`); шар нової анімації поверх старого логотипа `Biedronka_logo_glass_2027` на 28,72–30 с (startTime 0), старий обрізати до 28,72, маркер 28,72 на обох. Є й новіша `…_end_animation_2\Biedronka_Glass_v015_end_reduce.aep` (19:31).
- У Charcuterie `end-word.png` не було; кутові логотипи (`biedronka_rog_45s.mov`, `Biedronka_logo_glass_2027`) вимкнено 27.10 («без логотипа в кутку»). Англійські субтитри й «i dużo more» tagline у відправленому файлі робилися окремо (в проєкті їх нема).

## 7. Правила роботи з файлами
- Номер проєкту = номер рендеру: правка в цій версії → надписати файл; нова → Save As + рендер з тим самим номером.
- Перед масовою заміною: резерв у `compo\_ai_progress\_backup\` (MD5 після копії), потім правки. Файли на X:: нічого не видаляти/перезаписувати без згоди, лише своє свіже.
- Чергу рендеру AE не чистити (`render.duplicate_item` + `render.set_output`); `render.start` лише за прямою командою.
- Перед AE-операцією звіряти відкритий проєкт (`ae_context`): Артем перемикає проєкти.
- Назви папок/файлів, що створює Claude: латиниця без діакритики.

## 8. Стан
- **Завершено:** монтаж 30 с з LADA-кадром у 6d, нове аудіо 30 с, нова кінцівка, цінники від Артема, рендер v009 (19:17) і випуск `WIĘCEJ CHARCUTERIE.mp4` (21:46).
- **Відкрито:** 3с (ковбаса kielba) у старій кухні проти нової 3 (loft, жіночі руки); 4с лишається на старій 04; вмальована скляна божа корівка в 6b2 (Артем прибирає в PS); англійські субтитри робляться окремо.

## 9. Пастки й баги
- Чорні бічні смуги/панелі з'являються, коли підключені високі референси пачок/торби.
- Торба в кадрі: напис і лого коверкаються без чистого рефу `torba_v005` (Magnific `iGCnoLG3uK`).
- Скляна божа корівка в кутку потрапляє в генерації, якщо реф знято з рендеру AE з логотипом; референси знімати без нього.
- GPT 6c двічі падав на safety (вхідний реф); `imagen-nano-banana-2` = Nano Banana Pro (не 2).
- v008 перезаписувався 2.11 двічі (14:06, 14:28): старого стану 28.10 нема; відправлений 29.10 `eng.mp4` зібрано з іншої копії.
- Лада в промпті описується словами (руде кучеряве волосся, чорний козирок з сонечком, окуляри, біла куртка з червоним коміром, чорний фартух, прозорі рукавички); на фартуху з'являється спотворений напис.
- AE після `render.start` може «зависнути» (NO_INSTANCE); перевіряти файл, а не відповідь MCP.
