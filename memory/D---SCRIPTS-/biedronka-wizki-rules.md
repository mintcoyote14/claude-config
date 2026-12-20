---
name: biedronka-wizki-rules
description: "Board (dmp, «wizka») carry-over into a new week: only on command, list first; A/B from the target block, C (Weekend) always ask; search Plansze_Do_Spotu first; check old boards' table height"
metadata:
  type: feedback
---

Перенос бордів (dmp-проєкти, у таблиці й старих записах «wizki»; терміни: `D:\Claude\Orka\biedronka-glossary.md`) з тижня в тиждень. Процедура: `D:\_SCRIPTS_\.claude\skills\biedronka-spot-assembly\references\carry-over.md`.

Правила користувача (2026-09-15 … 10-19):
- **Лише за командою**; спершу список «борд → база → нове ім'я», чекати підтвердження. Уже перенесене (є в `W<NN>\dmp` чи `Plansze_Do_Spotu`) вдруге не переносити.
- Колонка N `UWAGI` вкладки `CNC T<NN> oferty` каже тиждень бази (`wizka: T38A`). **Частина A/B — з блоку таблиці цільового тижня**, а не з імені базового файлу; оферти нема в таблиці → питати (Domestos W34→W41: я помилково лишив A зі джерела).
- Літера **A/B** = CNC (NISKIE CENY / FRESH), переношу сам. **C** = Weekend (іде на тиждень менше) → **завжди питати**. Уваги на інші проєкти (`football`, `Grill`, `ostatni DM`) і лінки transfernow — руками.
- Коли просять борд з іншого шоу (вікенд тощо), **спершу шукати в `X:\BiedronkaPricesOnGoing2026_231510\vfx\_out\Plansze_Do_Spotu\<ШОУ>\W<NN>\`** (`*_Alpha.png`): зазвичай він уже був. Показати знахідки (тиждень, версія), рішення за користувачем (Mleko T42B → `W32B_Mleko_v07`: разове рішення, не правило).
- **Старі борди (до ~W40) складені на нижчих столах** (06.10.2026): кожен перенесений дивитись рендером `_Full` (пачки на стільниці, нічого не звисає за передній край); підняття `Null 12` на −20 px лише після виміру і згоди. Колега Łukasz Romanow: такі борди вкладати в поточний шаблон бордів або хоча б на нові тла KREACJA.
- Після рендеру перевіряти файли на диску (3 PNG в `output`, `_Alpha` у `Plansze_Do_Spotu`), не довіряти `rendered: N`.

**Why:** C не завжди справжній Weekend; повтор чи старий стіл дають зайву роботу й помилки в спотах; рішення по джерелу за користувачем.
**How to apply:** кожен перенос; 2027-офери (`D:\Biedr\_tools\offers_2027.md`) читають «wizka T50A» як «борд тижня T50A». Пов'язане: [[biedronka-crossed-out-offer-ignore-old-files]], [[biedronka-render-rules]], [[biedronka-spot-assembly-skill]].
