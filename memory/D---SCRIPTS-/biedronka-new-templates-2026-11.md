---
name: biedronka-new-templates-2026-11
description: "Нові шаблони від Maksym (05.11.2026): REG Template_SPOT_v11 - demo, FRESH Template_SPOT_Fresh_v13- beta; що змінилось і що ще не перевірено"
metadata:
  node_type: memory
  type: project
  originSessionId: 8b735979-9994-46a1-a6e0-bebb634e71eb
  modified: 2026-11-09T11:02:53.658Z
---

Maksym Kuznietsov (Teams, 03–05.11.2026) випустив нові шаблони: REG `NISKIE CENY\_TEMPLATE\Template_SPOT_v10` (03.11, перероблені комп-и цінівок і стікерів) і `Template_SPOT_v11 - demo` (05.11), FRESH `FRESH\_TEMPLATE\Template_SPOT_Fresh_v13- beta` (05.11). У v11 і v13 прибрано порожній кадр у бамперах (оферти в 6-с майстрі з 0,4 с у REG, з 0,36 с у FRESH), проєкт почищений (смітник, менше елементів).

**Головне нове:** комп-и `Cenowka Pierwsza/Druga/Trzecia/Czwarta` (1920×1500) в `compo_assets`/`cenowki`: уся анімація цінівки + власні стікери `_1…_4` на кожну оферту; в `Oferta N` вимкнені шаром. Як саме з ними збирати, ще не підтверджено.

**Why:** користувач просив оновити базу знань за новими шаблонами; чекліст і деталі в скілі.

**How to apply:** нові споти й бампери брати з v11 - demo / v13 - beta; на першій збірці перевірити роботу `Cenowka <N>`, записати результат у `references/reg.md`/`fresh.md`; при збоях повідомляти Maksym. Бампери T46A зроблено зі старого шаблону. Świeżaki: актуальний `Template_spot_7` (перевірено 09.11), `_6` не відкривала. Пов'язане: [[biedronka-pipeline-rules-summary]], [[biedronka-spot-assembly-skill]].

**Рішення користувача (09.11.2026):** як працювати з `Cenowka <N>` у новому шаблоні, перевіряю при наступній збірці (не зараз); результат записати в `references/reg.md`/`fresh.md`.

**Правило користувача (24.11.2026):** стікери й інші елементи цінівки беруться з комп-ів `Cenowka Pierwsza/Druga/Trzecia/Czwarta` (там зібрана «палітра»: стікери `_N`, MD, KA, pakowany, produkt polski тощо), вони мають бути **анімованими й стартувати з 10-го кадру (0,4 с)**; статичний стікер із PSD (`stiker-gramatura`) в Oferta не класти, а підміняти ним вміст стікера-асета (`sticker gramow` у `sticker_LG 5_1`). Записано в `references/reg.md`. У W49A_1 v02 зроблено для Oferta 1 («600 g» = `sticker_LG 5_1`).

**Ще правило (24.11.2026):** статичні елементи з PSD-цінівки (шар KA «Z KARTĄ LUB APKĄ» в `Mechanizm`, стікери) прибирати, коли в оферті стоїть їхня анімована версія (`Cenowka`, стікер-асет). Записано в `references/reg.md`.

**Правило (24.11.2026, повторне зауваження):** в `Oferta N` виносити з прекомпів PSD (`Mechanizm`, `data OK`, `plansza`) їхні **внутрішні шари**, а не копіювати прекомпи цілими; статичний KA не брати. Це було у кроці 4 скіла, я помилково копіювала прекомпи у W49A_1. Записано в `references/reg.md`.
