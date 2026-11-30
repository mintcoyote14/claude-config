# NAJLEPSZA CENA (STEAK + SMOCZY/DRAGON FRUIT) і «інші» споти

Стан на 3.11.2026. Джерела: пам'ять Claude, головний транскрипт сесії (28–30.10), читання `X:\BiedronkaAITest_231450`. Інші споти (PET FOOD, DAIRY, MEAT, CHARCUTERIE, F&V, FISH, MOJA MA) описані в сусідніх файлах цієї папки.

## 1. NAJLEPSZA CENA — два споти в одному проєкті

**Що це.** Лінія NAJLEPSZA, автор оригіналу Leszek (відео в `client\20261027\OD_LESZKA`). Роботу на правках Kreacja/Piotr веде Artem. Два 15-секундні споти: **STEAK** (`WIECEJ_JAKOSCI_STEAK`) і **SMOCZY** / DRAGON FRUIT (`WIECEJ_JAKOSCI_SMOCZY`). Piotr підтвердив порядок: спершу стилломатік з правками, потім анімована версія STEAK.

**Файли**
- AE: `X:\BiedronkaAITest_231450\vfx\shots\wiecej_steak_smoczy\compo\wiecej_steak_smoczy_v001.aep` (останнє збереження 29.10 20:09). Комп-и 15 с, 1920×1080, 25 fps, у папці `_MASTER`: `WIECEJ_JAKOSCI_STEAK`, `WIECEJ_JAKOSCI_SMOCZY`. Шаблон взято з проєкту детергентів: `Biedronka_logo_glass_2027`, блюр.
- Шари зверху вниз: `BLUR_END` (з 12.24 с), `LOGO_OUTRO` (12.8–15 с), `LOGO_INTRO_CORNER` (інтро й лого в кутку до 12.96 с), далі 11 шотів, нарізаних детекцією склеєнь. Фасад з людьми (11-й шот) прибрано.
- Папки в AE: `GENAI_20261028` (стілки), `ANIM_20261028` (Kling, мітка 11 помаранчева), `audio`, `VIDEO` (відео Лешека, мітка 3), `cenowki`. Стілки мітка 5.
- Диск: стілки `genai\20261028\` (`STEAK_s09_…`, `SMOCZY_s01/s08/s09_v2/s10_v1–v3_…`), Kling `genai\20261028\anim\` (`STEAK_s01…s10_anim_v1`, `s02_v2`, `s05_talk_v2`, `s06/s07_talk_v1`), скріншоти кадрів `source\screens_20261028\STEAK_s01…s11.png`, `SMOCZY_s01…s11.png`. Аудіо `audio\20261028\split_steak\` (`woman_1_o`, `woman_2_dzisiaj_na_bogato`, `man_nie_z_biedronki`, `pad3s_*`), оригінал `BIEDR_BOGACI.wav` не чіпали.
- Аудіо піз­ніші: `audio\20261029\1630\BIEDR_NAJLEPSZA_CENA_STEAK_15_PILOT_+MX_20261029.wav`, `output\20261030\SMOCZY_OWOC\BIEDR_SMOCZY_OWOC_15_PREV_20261030.wav`.

**Борди Magnific** (проєкт `48fb43fd-adb0-44b1-a06e-dcd0adcb3be2`)
- Робочий: **WIECEJ_JAKOSCI STEAK + SMOCZY AP 01** `a316b0a9-11c9-4e1b-9a92-245c9a1952ba`. Ноди: `STEAK 1/2`, `DRAGON 1–4` (генератор + список `… — stills`), винесені `… PICK` (`DRAGON 4 PICK v3` тощо), секція Kling `STEAK s01…s10 / ANIM sNN / SPEAK s05–s07` (x=240, y=5500).
- Старий борд Дар'ї зі сторінкою STEAK (`LINIA "MOJA MA"`), лише читали.
- Референси: 7 кадрів зі скрінів, `REF Lavazza 02 (3D pack)` (клієнт кинув у `source\`), торба `torba_v001/v005`, світло/грейд `06 02 END PICK` з борду фруктів (`REF light + grade`).

**Пайплайн, як було**
1. Відео Лешека → AE (інтро/блюр/аутро з шаблону) → нарізка на шоти → скріни кадрів → референси на борд.
2. Правки Kreacja → 6 нових стілок, по 2 генерації: STEAK 1 (пачка Angus, місце під цінівку; потім не потрібен, шот 9 лишився), STEAK 2 (вихід чоловіка з торбою: стейк, багет, фрукти, без кави), DRAGON 1 (цілий і розрізаний, мармурова дошка, без груші), DRAGON 2 (жінка тримає фрукт, охайний преміальний F&V), DRAGON 3 (зум на руку справа, місце під ціну, v2), DRAGON 4 (мама з сином, торба, v3). Моделі: Seedream 5 Pro 2K і Nano Banana 2 (4K) на сусідніх бордах.
3. Артем виносить → перейменування в `… PICK` → завантаження в `genai` → шари `GEN_…` над відео-шотами (масштаб 35,16 %, той самий in/out), відео під ними вимкнено лише по відео, звук лишається.
4. Анімація STEAK: Kling 3.0, 1080p, 16:9, без звуку Kling, 3 с на шот (9–10 по 4 с); розмовні шоти 5–7 через `speak` (lipsync) з аудіо `pad3s_*` (3 с з тишею, «o!» з 0,9 с, інші з 0,7 с). Диктор на шотах 9–10 без lipsync. В AE шари `ANIM_STEAK_*`, `TALK_STEAK_s05/06/07`, звук на `TALK_*` −192 дБ, щоб не дублювати `BIEDR_BOGACI`.
5. Рендер H.264 15 Mbps в `output\20261028\wiecej_steak_smoczy\` (`wiecej_steak_v001`, `wiecej_smoczy_v001/v002`, `wiecej_steak_anim_v001`), далі версії в `output\20261029` і папках `WYSYLKA*`.

**Цінівки**
- Шаблон «50% TANIEJ» для DRAGON: `50% TANIEJ` / `9 99 /kg` / `Smoczy owoc na wagę` / `1,00 zł/100 g` / `Cena przed obniżką: 19,99` / `Cena poza promocją: 19,99 · 2,00 zł/100 g`. Для «поштучно»: `/szt.`, `Smoczy owoc czerwony, 1 szt.`, `ok. 350 g`. Цифри демо; реальні від Лешека.
- Ціновик у STEAK стоїть у шоті 9 (пачка Angus у руці, місце під цінівку справа/зліва). Цінівки робить Артем (див. загальні правила).

**Завершено**
- Стілки STEAK 2, DRAGON 1–4 підставлені, фасад прибраний, нове аудіо PILOT 29.10, анімований STEAK (Kling + lipsync) зібраний, вихідні файли `NAJLEPSZA_CENA_STEAK_ANIM.mp4`, `NAJLEPSZA_CENA_DRAGON_FRUIT.mp4` (28.10 `WYSYLKAAA`), `NAJLEPSZA_CENA_STEAK.mp4/_eng`, `…DRAGON_FRUIT.mp4` (29.10), `…eng` у `output\20261030\WYSYLKA_1200`.

**Відкрито / невідомо (звірити)**
- Напис «NAJLEPSZA CENA DLA JAKOŚCI» на фінальному кадрі: потрібен файл від Piotr (вирізати з нього); голос лектора лишити лише «Najlepsza cena dla jakości. Biedronka.», потрібні окремі стеми від Marcin.
- Чіткість напису на торбі SMOCZY шот 10 (при 100 %): запропоновано накласти чистий напис у AE.
- Файли `SMOCZY_s10_…v3` комп і папка Layers лежать у `assets`, не в `GENAI_20261028` (створив Артем, не чіпали).
- Що вийшло після 30.10 (нові правки клієнта) в цьому проєкті в транскрипті не видно.

**Пастки**
- Артем перемикає AE між проєктами, ID айтемів збігаються (STEAK і PIES): 29.10 аудіо підмінилось не в тому проєкті. Завжди `ae_context` перед змінами; `project.undo` не відкочує підміну джерела.
- Відео SMOCZY 960×540, масштабували ×2 (м'якше за STEAK).
- `speak` видає клип завдовжки з аудіо, тому розмовні шоти давати з аудіо із запасом тиші (pad 3 с).
- Time Remap для заморозки кадру Артем не просив; я вмикав і відкотив, фріз робить сам.
- Kling шоти по 3 с мінімум; у AE розтягувати/вирівнювати на таймлайні.

## 2. Інше (коротко)

**JTI03** (окремий клієнт, диск E:/G:)
- Проєкт `E:\JTI_03\proj\jti_03_v18.aep`, тексти з `jti03_structure.json` через вирази. Рендер лише через render queue AE, `aerender` губить тексти.
- Музика: шар MUSIC лишається, для рендера вимикати звук, потім вмикати. Чиста музика `music\crop\JTI03_LAUNCH_006_Music_only.wav`.
- Голос: «варіант №3» = VO3 (All-Rounder, id 13, `E:\JTI_03\vo\_v3_artlist`), Explore (id 23) у PV; заміна голосу потребує зсуву cues у JSON і бульбашок, слова через faster-whisper.
- JTI02: `G:\PROJECTS\JTI_02\proj\jti_02_v01..v08.aep` падає в AE 26.3 при відкритті; джанкшини `E:\JTI_02`, `E:\JTI` на G:.

**WARSAW CHEER**: пропущено (не стосується).

**Старі споти в `X:\…\vfx\shots`** (не вивчали): `KursGrill`, `B-DAY_*`, `BIEDRONOMIA`, `Freshness`, `MARKI_WLASNE`, `MOJA_LADA`, `Meltie`, `Torby`, `XMAS` тощо. Пайплайн для них у цьому файлі не описаний.

## 3. Загальні правила, що діють і тут
- Назви рендерів за списком Piotr: `NAJLEPSZA_CENA_DRAGON_FRUIT`, `NAJLEPSZA_CENA_STEAK_ANIM`; версія проєкту = версія рендера.
- Рендер лише за прямою командою; чергу не чистити.
- Перед змінами в AE перевіряти відкритий проєкт.
- Анімація вище своєї стілки, стілку вимикати; нові генерації в AE лише після «виніс».
- Kling → AE: conform 25 fps; для запасу +1 с.
- Магазин у стілках лише з реф-інтер'єрів (SKLEP WEWN), торба з `torba_v005`; цінівки робить Артем (модель дає текст).
- Борди Magnific у папці Artem, правка = переписати промпт у тому ж генераторі, без нових нод.
