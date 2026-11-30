---
name: project-lada-miesna-refs
description: "Таск Weronika/Artur: у WIECEJ_MEAT і WIECEJ_CHARCUTERIE замінити всі стілки з прилавком м'яса на лада з кампанії LADA + додати стілки з цінниками; де лежать рефи і що вже зроблено (2.11.2026)"
metadata:
  node_type: memory
  type: project
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-11-02T13:14:04.854Z
---

**Таск (Weronika Pawłowska, 2026-11-02, від Artur Świerczewski):** фільми WIĘCEJ_CHARCUTERIE і WIĘCEJ_MEAT: усі стілки, де є лада м'ясна, замінити на ладу з кампанії LADA; додатково додати більше стілок із цінниками продуктів. Порядок за Артемом: спершу МЕАТ, потім Charcuterie.

**Джерело рефів:** `X:\BiedronkaLadaMiesna2026`, шаблон `vfx\shots\2026\SPOTY\LADA_MIESNA\_TEMPLATE\Montaz_Spot_v05.aep`, споти в `_MASTER` (GULASZOWA, KANAPKI, KONESER, SNIADANIE, UCZTA, UCZTA_IMAGE, UNIWERSALNY). Шар `Logo_Outro_16_9` (лого в кутку) вимкнений для рендеру кадрів. OFERTA 1/2 це порожні прилавки під цінники, готових стілок з цінниками на продуктах у шаблоні нема.

**Зроблено:** 18 кадрів 1920×1080 у scratchpad `lada_refs`; 12 м'ясних (лада wide, лада з м'ясом, макро м'яса, порожній прилавок) завантажені на борд `WIECEJ_MEAT AP 01` (a3134d2d-e396-4972-a8f3-78390fbd60ba) нодами `LADA ref · …` у блоці x≈10132–13292, y≈120/500. Для Charcuterie лишились кадри з ковбасою/шинкою/видачею (kielbasa_gulasz, szynka_uczta, wedliny_lada_kanapki, wydaje_kanapki, pracuje_uczta, lada_uczta) і ще не на борді.

**2.11.2026 MEAT:** шоти M4a (`3e79b5a9`) і M4b (`6e7159ec`) на борді переписані під ладу з LADA (Seedream 5 Pro, 2k, 2 варіанти), рефи LADA підключені, старі 01123/shot_035 відключені; результати в списках M4a/M4b. Інші M-шоти ще на Nano Banana. Для M4b додатково завантажений `LADA ref · lada wydaje kanapki 13s` на борд MEAT.

**How to apply:** генерувати нові стілки на Seedream 5 Pro ([[feedback-default-stills-model-seedream]]), лада як референс персонажа/локації. Див. [[project-wiecej-meat]], [[biedronka-wiecej-charcuterie]].
