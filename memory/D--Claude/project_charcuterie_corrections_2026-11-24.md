---
name: project-charcuterie-corrections-2026-11-24
description: "WIECEJ_CHARCUTERIE: правки Weronika 24.11.2026, що вже згенеровано на борді a312b2c4 і що чекає вибору; AE v10 ще не чіпали"
metadata:
  node_type: memory
  type: project
  originSessionId: 3a4a1c69-2151-4102-bb00-52c902512ed7
  modified: 2026-11-24T10:22:56.586Z
---

Правки Weronika до Charcuterie (Teams, 23.11.2026), робота в `X:\BiedronkaAITest_231450\vfx\shots\Wiecej_Charcuterie\compo\wiecej_charcuterie_still_v010.aep` (комп `wiecej_charcuterie`, правимо v10 на місці, Save As не робимо). **Усе стілками, без руху, top shot-ів не робимо.**

Що просили: 01a/01b (0–5 с) були «порожній бутер із салатом», потрібен акцент на м'ясі, та сама кухня й чоловік, інші ракурси, реалістично, стіл не порожній, нова торба `X:\BiedronkaMojaMaWiecej2027_233050\client\29261123\torba\torba_A_logo_i_duzo_wiecej.png`. 02c (layer 8, 5,04–7,44 с) → prosciutto з пачки Gusto Bello (фото від Артема). 02_overhead_slice_v2 (layer 11, 9–10,16 с) → парувки. Родинний стіл зверху (layer 17, 15,4–17,76 с): той самий кадр, різноманітні готові страви з акцентом на м'ясо, не пачки. Lada (layer 21, 21,4–22,6 с) викинути. У всіх сценах стіл не порожній. 4 пакшоти: kiełbasa śląska, рендж, парувки, шинка.

Борд `a312b2c4-ebe5-4884-82e5-2547c04d56b9` (WIECEJ_CHARCUTERIE AP 01), блок внизу з x=0, y від 5800, крок 1000, ліста праворуч: 1a, 1b, 2c prosciutto, 2 overhead парувки, 4 родинний стіл, P1–P4 пакшоти; REF-ноди (поточні кадри, торба, пачка prosciutto, 4 альфа-пачки) у колонці x=-1000. Seedream 5 Pro 2K, 3 варіанти. Старі C1–C5 мої видалені (були вигадані).

Альфа-пакшоти (`X:\BiedronkaPricesOnGoing2026_231510\vfx\_out\Plansze_Do_Spotu\NISKIE_CENY`): ковбаса `W03\W03B_Kielbasa_v01_Alpha.png`, рендж `W28\W28A_Wedliny_v01_Alpha.png`, парувки `W28\W28B_Parowki_v01_Alpha.png` (ліва з двох), шинка `W38\W38B_Szynka_v01_Alpha.png` (ліва з двох). Пакшоти йдуть генерацією з цими рефами, не композитом. Слоти: P1 11,6–13,84 с (ценівка праворуч), P2 ренж 13,84–15,4 с (ліворуч), P3 парувки 7,44–9,0 с (праворуч), P4 шинка 21,4–22,6 с (ліворуч). Супер «WIĘCEJ JAKOŚCI» не лишати на кадрі з ценівкою.

**Каст (PDF `X:\BiedronkaMojaMaWiecej2027_233050\client\29261123\BIEDRONKA CAST...CAST.pdf`, ім'я файла з переносами рядків, читати через Adobe-тулзи):** WIĘCEJ CHARCUTERIE = ojciec + syn (nastolatek) і para w średnim wieku (для магазину, можна взяти з Fish). Dairy = rodzina 2+2 (діти 10–14). Тому в пакшоті P3 (парувки) лише батько й підліток-син, без доньки й інших дітей.
Правки Артема: крихт на столі нема (чисто), на місці ценівки низькі речі а не порожній стіл, 2 overhead = 3 парувки + різні м'яса (без пива), 2c = пачка збоку (не на дошці), прошутто на дошці, камера вище; P2 = top shot (виняток).

**Далі:** Артем виносить кадри, я підміняю шари в v10, прибираю Lada, ставлю ценівки/легал/дату (шаблон W45A_Wedliny_v01 у проєкті). Вибір ще не робився.

**Why:** контекст переривався на Dairy; тут зведено, що вже на борді.
**How to apply:** перед продовженням перевірити борд (`spaces_get_nodes`), не перегенеровувати наявне. Див. [[reference-piotr-packshot-categories]], [[feedback-correct-existing-not-invent]].
