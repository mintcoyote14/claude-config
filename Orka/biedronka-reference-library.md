# Biedronka — reference library (all boards)

Registry of every reference Artem has put on a Magnific board for Biedronka work: node name, what it shows, where the file came from, which board/project used it. Purpose: each new project starts on an empty board — when a scene needs a reference that isn't on the new board yet, look here first and tell Artem which node from which past board to bring over (by board name).

**Master folder: `D:\_AI_` on Artem's computer** — always contains the current store look (store photos 01–022, 014_01) and the bag (`torba_v001`–`v005`); Artem adds further references used on boards there. When the folder is connected, list it at the start of a project and log any file not yet in this library. Node names on a board = filenames unless Artem says otherwise. **Before picking a store photo, check this table (verified by viewing the photos), not older notes.**

**Board naming:** `<project> AP <number>` — project name, Artem's initials, running number (e.g. `Torba AP 01`). Ask for the name when a new board starts.

**Updating from any session:** every session working on a Biedronka board reads this file first, then adds its own board's nodes (name, what it shows, source, scenes) and moves "Boards" status. Read → merge → write the full file back; never drop rows other sessions added.

Last updated: 2026-12-09 (REFS\KATALOG_ON_SET_20261209: categorised on-set photos)

## MASTER reference board — `BIEDRONKA REFERENCES AP`
Space `a3131796-7033-425b-8caf-351af6f6281e` (https://www.magnific.com/app/spaces/a3131796-7033-425b-8caf-351af6f6281e). **First place to take references from through MCP**: 288 downsized JPGs (long side ~1600 px, enough as refs), one creation node per file, node name = file name without extension. 14 group panels in a 4-column block (gaps 500 px between panels, 700 px between columns): col 1 SKLEP WEWN, SKLEP ZEWN, ELEWACJA I LOGO, GRADE, TORBY, ZAKUPY TORBA; col 2 LADA WEDLINY, MIESO, WARZYWA; col 3 KUCHNIA DOMOJEJIDE, RYBY, OWOCE; col 4 WIECEJ KADRY, OPAKOWANIA WEDLINY. Move a panel with `patch x/y` — its nodes move with it.
- Index `D:\Claude\Orka\biedronka-master-board-index.tsv` (creation_id, group, name) — grep it, then add the creation to a working board with `spaces_add_creations` (identifier) and immediately patch its `layout` (relativeToNodeId + groupId) because new nodes land far away.
- Originals: `D:\_AI_\REFERENCJE` (Artem's own, keeps growing; new files → upload downsized to the master board on request and append to the index), `D:\OTHER` (my sorted copies), `D:\_AI_` (older sources). Full-resolution is taken from disk when a project needs it.
- Not uploaded: the two big `.mov` in `D:\_AI_\video`. `Papryka`/`papryka` are the same picture (case-insensitive name clash).
- Adding to the board: `spaces_create_node` with `nodeType: creation`, `data.creationIdentifier`, `layout.groupId` = panel id (the panel auto-grids members; refit may shift neighbours, so add panels one after another with `relativeToNodeId` + `direction: below`).

## Boards
| Board | Project | Date | Project doc |
|---|---|---|---|
| **Cafedor AP 01** | Cafe d'Or / Biedronka TVC 30" | Sept 2026 | `stills-pipeline-magnific-nano-banana.md` |
| **MojaMa AP 01** | "Do mojej idę" Stilomatic 3 — "Moja ma" song | 2026-09-22 → 23 | `biedronka-do-mojej-ide-style-guide.md` — 14 scenes prompted, nodes logged below |
| **Torba AP 01** | Stillomatic "Ma / torba z Biedronki" | 2026-09-23 | `biedronka-stillomatic-ma-torba-shotlist.md` |
| **Kurs Grill AP 01** | "Więcej, taniej" 2027 — stillomatics KURS 30" + GRILL 30" | 2026-10-13 | `biedronka-stillomatic-kurs-grill-shotlist.md` — 12 scenes, v1 generated |
| **WIECEJ_MEAT AP 01** | "Więcej" MEAT stillomatic, only the V.O. part: sirloin steak, tatar, store (meat cooler + counter), final close-up of Kraina Mięs Nature chicken breast | 2026-10-26 | space a3134d2d-e396-4972-a8f3-78390fbd60ba; refs from the master board (MIESO, lada, 01123 Kraina Mięs, kitchen frames); Nature packshot to come from Weronika |

Below: Cafedor = Cafedor AP 01, MojaMa = MojaMa AP 01, Torba = Torba AP 01, KursGrill = Kurs Grill AP 01.

## Brand assets
| Node | What it is | Source | Boards |
|---|---|---|---|
| `biedr logo` | Official logo: ladybug mascot (white face, big open smile, red nose, antennae, red body black spots) + yellow badge, red "Biedronka", black "Codziennie niskie ceny" | D:\_AI_ | Torba, KursGrill (K6, G6) |

Checkbox ✔ animations (Pavel, from another stillo) and the end logo are added by ORKAFILM in the edit — not generated in frames.

## Facades / exterior
| Node | What it is | Source | Boards |
|---|---|---|---|
| `biedronka front 01`–`04` | Four Biedronka storefronts. Cafedor: 04 city dusk (sc.5), 01 small town evening (sc.6), 03 parking golden hour (sc.7). Torba: 02 → scene 3. KursGrill: 03 → K6 (customer walks in), 01 → G6 (customer walks out) | Artem | Cafedor, Torba, KursGrill |
| `00034` | Film frame: housing-estate path, autumn trees, warm low sun, girl with red "Do mojej idę" bag, ping-pong | campaign film | Torba; KursGrill grade-only (K1, K6, G4) |
| `00163` | Film frame: low angle up at blue/white blocks with flower balconies, golden sun | campaign film | Torba |
| `01415` | Film frame: couple + dog outside a Biedronka entrance, low angle, yellow "Biedronka / Codziennie niskie ceny" sign over glass facade, red "Do mojej idę" bag full of groceries, daylight | campaign film | MojaMa sc.14 (base plate — people swapped, dog removed; then a wider re-angle) |
| `Creation #9` | Generated frame (Torba sc.3): man in beige jacket + woman in denim jacket meeting in front of a Biedronka in a housing estate, warm low sun | Magnific generation | Torba (3, 3b) |

## Bags
| Node | What it is | Source | Boards |
|---|---|---|---|
| `torba_v001`–`v005` | Red "Do mojej idę" bag, 5 views | D:\_AI_ (always) | Cafedor, Torba |
| `green bag ref` | Green "Mój ReCykloBag" (recyklomat) | film frame | Torba |
| `torba 01` | Small white canvas tote, yellow handles, ladybug outline print | sent in chat | Torba |
| `torba 02` | Old red plastic bag, big black dots, classic logo | sent in chat | Torba |
| `torba 03` | Kraft paper bag "30 lat Niskich cen" | sent in chat | Torba |
| `torba 04` | Cream canvas tote, navy handles, red mini logo, tag | sent in chat | Torba (2f, customised by kids) |

## Store interior — current store photos, D:\_AI_ (verified by viewing, 2026-09-23)
Store layout rule (Artem): the Kraina Mięs meat counter always stands in a corner of the store against the solid load-bearing wall — never in the middle of the floor or under windows. Produce stands use green plastic crates, not wooden ones.

| Node | What it shows | Boards / use |
|---|---|---|
| `01` | Long glass-fridge aisle, couple with cart walking away, deep perspective | MojaMa: early sc.1 base plate (walking-toward-camera version, discarded) |
| `02` | Close macro of a full basket: Kraina Wędlin, Delikate twaróg, Vitanella, tomatoes | MojaMa: shelf-assortment ref in an early sc.1 variant (discarded) |
| `03` | Bakery section, bread shelves, woman with loaded cart, man behind | |
| `04` | Dairy fridge (Delikate, milk, yogurts), man opening door | Torba sc.7 (skyr); MojaMa sc.2 (store around the couple), sc.13 (products in the case the camera sits inside) |
| `05` | Milk aisle, young man with cart taking milk, other shoppers | Torba sc.5; MojaMa: proposed for sc.2 then replaced by `04` (Artem: 05 is packaged dairy, not a fridge) |
| `06` | Queen paper-goods aisle, woman with cart, GIGA PACK packs | |
| `07` | Ultra / Eden cleaning aisle, woman holding pink Eden bottle | |
| `08` | Donatello frozen pizza freezer, hand on lid | |
| `09` | Marletto ice-cream freezer, hand reaching | MojaMa sc.10 (freezer + assortment, young man opening the lid, camera slightly above) |
| `010` | Dada diapers end, woman reaching | |
| `011` | Linda cosmetics / hygiene aisle, woman in red dress | Torba sc.8 (cosmetics) |
| `012` | Kitty pet-food aisle, man in red shirt reaching | |
| `013` | Coffee/tea aisle (Remsey, Cafe d'Or), woman with cart | MojaMa sc.8 (assortment kept, camera angle changed), sc.1 + sc.9 (shelving build); KursGrill K5 (wide interior re-angle) |
| `014`, `014_01` | Top snacks aisle, blonde woman in denim with basket | Torba sc.6; MojaMa sc.3 (snack shelves around the man from `00612`) |
| `015` | Ready-meal/deli glass fridge, young man opening door | Torba 2g v1–v2 (wrong pick); MojaMa sc.1 + sc.9 (cited for shelving build — note: in session it was mistakenly called the fruit/veg section) |
| `016` | Meat fridge (poultry), man in navy polo reaching | KursGrill G1b (base plate, woman holds sealed tray), G5 (meat-department wide) |
| `017` | Fruit section: angled green stands, bananas, oranges, apples, SUPER CENA signs, several shoppers | Torba sc.4; MojaMa sc.4 (fruit shelves behind the apple-in-hand frame); KursGrill K3 (full shelf re-angle) |
| `018` | Veg section under "OWOCE" sign, man with cart, several shoppers | Torba 2g; MojaMa sc.1 + sc.9 (shelving build); KursGrill K5 (wide store, produce department as hero); K2 v1 base plate dropped — Artem moved the handover to the storeroom |
| `019` | Canned/preserves aisle, man in denim shirt holding a jar | MojaMa sc.6 (shelf the camera shoots out from — in session mistakenly described as sweets); KursGrill G5 (wide interior re-angle) |
| `020` | Flour/grains aisle (Plony Natury), woman with basket incl. bananas | |
| `021` | Meltié chocolate aisle, woman in mint top holding a bar | Torba sc.9 (suggested); MojaMa sc.5 (sweets shelves both sides), sc.7 (cereals/sweets around the boy), sc.1 (shelving build) |
| `022` | Meat counter close-up, bearded man leaning over | MojaMa sc.13 (camera position from inside the case + background shelving); KursGrill G1c (setting only) |
| `00689` | Film frame: pink Eden bottle close-up in hand | MojaMa sc.4 (composition + hand; bottle swapped for a ripe apple) |
| `00817` | Film frame: couple with cart at apple crates | MojaMa: early sc.4 attempt with `018` (discarded, didn't sit together); KursGrill K4 (base plate, woman picks an apple) |
| `01040` | Film frame: low angle from inside a meat display, bearded man in blue sweater leaning over and pointing at loose meat, cool blue store light, shoppers behind | KursGrill G1 (base plate, customers choosing marinated grill meat) |
| `01074` | Film frame: "Kraina Mięs / Zawsze świeże" serve-over counter, black tiled wall, smiling butcher in black cap with red visor, white shirt, black apron; man in blue sweater from behind, woman blurred in foreground | KursGrill G2 (counter + sign + grade, man reads "Produkt z Polski" label), K2 (staff uniform only) |
| `01123` | Film frame: same Kraina Mięs counter, closer: butcher with wrapped packs, glass display with pork, chicken, steaks; man in blue sweater from behind | KursGrill G3 (full counter re-angle, no people) |
| `00626` | Film frame: low cart-mounted POV, blonde woman pushing a cart toward camera, laughing, cart full of real packs (Fruvita skyr, Mleczna Dolina, Światowid, Ultra, BakaD'Or, Vital), hygiene/cleaning aisle | MojaMa sc.11 (base plate: person swapped, cart later removed, shelves swapped to a food aisle per `02`) |
| `00612` | Film frame: high shelf-level angle down at a young man in teal/orange jacket reaching past juice bottles, Riviva bottle in hand, carts with groceries behind | MojaMa sc.3 (person + energy), sc.12 (inspiration for the top-down overhead aisle frame) |
| `00910` | Film frame: low cart-level angle, woman pushing a cart with a small girl sitting in it, both laughing, canned-goods aisle | MojaMa sc.5 (base: people pulled further back, child claps, woman restyled) |
| `00987` | Film frame: camera almost on the checkout belt, shooting through groceries at a smiling man and woman behind | MojaMa sc.6 (camera idea transposed to shooting out from between products on a shelf) |
| `00557` | Film frame: boy in a car back seat hugging a Hopki pack, eyes closed, blissful smile, red "Do mojej idę" bag beside him | MojaMa sc.7 (expression + hug kept, moved into the store, glasses removed, restyled) |
| `00501` | Film frame: young man in a flowery-wallpaper flat showing a red "Do mojej idę" bag full of groceries to a woman seen from behind (over-the-shoulder) | MojaMa sc.2 (people + "look what I found for you" expression, moved into the store, mirrored) |
| `01223` | Film frame: girl in denim jacket outdoors in the city, coffee cup in hand, loose kinetic handheld, motion blur | MojaMa sc.9 (person + handheld character, moved into the store with a cart) |
| — | **No checkout / receipt photo yet** | needed for Torba sc.10 |

## Products / packs
| Node | What it is | Boards |
|---|---|---|
| `cafedor 01`–`05` | Cafe d'Or: 01 Oro ground, 02 Premium, 03 Crema beans, 04 Classic instant, 05 Gold instant | Cafedor |
| `go active 01` | Photo of three GO ACTIVE protein drinking yogurts in hand (strawberry, mango, banana) — black label, green GO ACTIVE logo; the **middle, mango** bottle is the one used | MojaMa sc.2 |
| `espreso 01` | Cafe d'Or Ice Coffee Milk Espresso — black cup, gold logo, coffee bean | MojaMa sc.9 |

## Home / grade / look
| Node | What it is | Boards |
|---|---|---|
| `grade` | Colour grade frame from campaign: man outside a Biedronka hugging a red "Do mojej idę" bag | Cafedor; KursGrill G6 (bag + grade only) |
| `flat` | Apartment frame from previous campaign (woman + text overlay — exclude) | Cafedor |
| `00037` | Modern living room, daylight through sheer curtains, pink curtains | Torba |
| `00305` | Kitchen table breakfast, warm morning sun, low camera (has packs) | Torba |
| `1250555` | Evening living room, warm lamp light, family at low table | Torba |

## Staff
| Node | What it is | Boards |
|---|---|---|
| `biedronka pracownik` | Biedronka employee (red-haired woman, glasses) in the staff uniform: black shirt, red inner collar, small red embroidered ladybug; holds avocado box in fruit section. Use for the uniform only, never the person | KursGrill K2 (sent by Artem on the board) |

## Characters
| Node | What it is | Boards |
|---|---|---|
| `stb grandpa` | Older man, grey hair, white beard, grey knitted sweater (storyboard) | Cafedor |

## 2027 campaign (MOJA MA / WIECEJ) — reference sources on X:
Project `X:\BiedronkaMojaMaWiecej2027_233050`, stillomatics/edits in `X:\BiedronkaAITest_231450`. Files on X: are read-only for us: copy/downscale what a board needs, never write into these folders. Generation mostly runs in Orkan-x Flow (skill `orkan-flow`); same sources work for Magnific boards.

| Source | What it is | Use for |
|---|---|---|
| `vfx\assets\PRODUKTY\STILL_SHOT_KAMEROWE\KATALOG_20261129\` | 995 sharp PNG 1620×1080 stills (black side bars cropped, true BT.709 colour) from the 2026-11-29 shoot (real store). `_INDEX.csv` (`;` file;source_frame;reviewed_frame;section;shot;people;product;tags;note), `_PRZEGLAD\` contact sheets; folders `01_DZIALY` (NABIAL, SPOZYWCZE_SUCHE, KAWA_HERBATA, OWOCE_WARZYWA, KASA, MROZONKI, WEDLINY_LODOWKA, CHEMIA_PAPIER, PIECZYWO, KOSMETYKI, ZWIERZETA), `02_RAKURSY` (WIDE_ALEJKA, MEDIUM_POSTAC, POV_WOZEK, TOP, POLKA_PRODUKT, DLON_PRODUKT, LOW_PRODUKT_FG, TASMA_KASA, CLOSEUP_TWARZ), `03_AKTORZY`, `04_SWIATLO_LOOK`, `05_PRODUKTY`, `06_TOP_PICK`, `07_TLO_PUSTE_NA_PACKSHOTY` (100 empty store backgrounds), `08_TORBA_WOZEK`. Agent notes `AGENTS.md`, Polish guide `INSTRUKCJA_PL.md` one level up | **First choice for any store interior / in-store packshot** (2027 store look, shelves, freezers, checkout, light). Cast = benchmark talent → composition/camera/light only, never faces. Gaps: meat/fish counters, exterior → master board `BIEDRONKA REFERENCES AP` / `D:\_AI_\REFERENCJE` |
| `vfx\assets\PRODUKTY\STILL_SHOT_KAMEROWE\CC_PRZYKLADY_20261130\` | Colour-grading (CC) reference: grading reel `output\20261130\1000_MojaMaWiecej2027_grading-v01.mov` split into 16 shots (11 live/store, 5 packshots): ProRes clips, pixel-exact PNG stills, RGB parade/waveform/vectorscope sheets, `_grade_stats.csv`, `_shots.csv`; read `CC_OPIS.md` | **Target look for grading and for matching generated stills/packshots to the edit** (contrast, black level, highlights, warm bias, saturation) | 2026-12-01 |
| `X:\BiedronkaAITest_231450\production\packshots\NA_CC\` (from `NA_CC.zip`) | 39 approved-direction packshots: kefir + pancakes, Gouda sandwiches/toast, pstrąg, łosoś, winogrona, awokado, grill, store exits; warm low window light, wood/stone counters, ultra-wide 10–12 mm at the counter, top shot / POV | **Packshot approach** (product in a life situation, hand on the food). Don't copy their kitchens (WIECEJ uses the spot's locations) or packs placed top-left |
| `client\20261125_PACKSHOTY\` | Client-facing packshots 25.11: KEFIR (+hero), BONITKI, KREWETKI, PSTRĄG, SERY, PARÓWKI, WINOGRONA JASNE, AWOKADO, FILET KURCZAK, QUEEN, EDEN; `DO_PREZENTACJI\HOME|STORE` | Exact pack look for those products, price-card layout |
| `vfx\assets\PRODUKTY\WIZKI_PNG_PSD\` | Product pack photos (wizki) by brand folder + `Packshoty\` (numbered jpg, Marinero shrimps/trout PSD…); numbers → brand in `vfx\assets\PRODUKTY\PROGRAM\KATALOG\_wizki.csv` | Pack references (copy text exactly) |
| ↳ **since 2026-12-19 (Artur): the new wizki base** | `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\WIZKI_PNG_PSD\`, sorted by company (~100 brand folders: ABRAMCZYK … CAFE_D_OR … REMSEY …) | First place to look for any pack: if the product is here, use this file (Artur: «Jeżeli coś tu jest, wykorzystaj z tej lokalizacji») |
| `production\20261121_produkty_styczen\PRODUKTY NA STYCZEŃ (na bazie planu z 01.2026).xlsx` | Product list per category (RYBY, DAIRY, MIĘSO, CHARCUTERIE, OWOCE/WARZYWA… + "sposób przedstawienia") | Which products a packshot round covers |
| `vfx\assets\_on_set\DAY_1_LOKACJA_SKLEP\` (676), `DAY_2_MEAT_HOME_DAIRY\` (201), `DAY_3_SNACK_HOME\` (267); `DAY_4…7` empty so far | **Set stills from the 2027 shoot, camera photos 4032×6048 JPG (~23 MB), allowed for refs and building generation spaces (Artem, 2026-12-07).** DAY_1 = the real store: every section (F&V crates, bakery, freezers, dry goods, oils, pet, checkout + self-checkout, carts, bags «Do Biedronki IDĘ!»), **dairy aisle fridge doors shot straight on, person-free, SKLEP_395–427** (412/413 yogurts/Fruvita/Skyr, 417 Delikate serek + Delikate cups, Mleczna Dolina, milk), hands holding products, cast portraits by the fridges (SKLEP_428–470). DAY_2 = home kitchen (mint retro fridge, white tiles, window), fridge interior with Fruvita, steak/meat prep, family dinner table. DAY_3 = loft / attic flat: party table with snacks (TOP, Meltie, Bakador), salads, Kraina Wędlin parówki, sofa/living room. Contact sheets: `D:\Biedr\_tmp\on_set\` | **Environment / space refs for live-shot edits and generations** (same store and homes as the footage), product-on-shelf context. People = benchmark cast → never faces |
| `vfx\assets\REFS\KATALOG_ON_SET_20261209\` | **Categorised catalog of the on-set photos (DAY_1–5)**: 1464 JPG 3000 px (sRGB, ungraded; originals stay in `_on_set`), 14.3 GB, MD5-verified 2026-12-09. `_INDEX.csv` (`;` file;orig;day;section;shot;people;product;tags;orient;orig_px;sharp;seria;seria_best;note), `_PRZEGLAD\` (66 contact sheets), folders `01_DZIALY_I_MIEJSCA` (store departments + DOM_KUCHNIA/DOM_STOL/DOM_SALON/DANIE/MIESO_PREP/PRODUKT_PLAN/PORTRET/RODZINA_SCENA), `02_RAKURSY`, `03_LUDZIE`, `04_SWIATLO_LOOK`, `05_PRODUKT_CZYTELNY`, `06_TOP_PICK`, `07_TLO_PUSTE_NA_PACKSHOTY\SKLEP\|DOM_PLAN`, `08_SPECJALNE`, `09_SERIA_NAJOSTRZEJSZE`. Agent notes `REFS\AGENTS.md`/`CLAUDE.md`, Polish guide `REFS\INSTRUKCJA_PL.md` | **First choice for home/loft sets, dishes and table styling, produce crates, carts and high-res store detail** (complements `KATALOG_20261129`, which has the camera frames). Pack faces from Darya's BENCHMARK packshots, not these photos; people = stand-ins, never faces | 2026-12-09 |
| `X:\BiedronkaPricesOnGoing2026_231510\vfx\assets\BEAUTYSHOT_PRODUKT\_OUT\` (other project, read only) | Graded ProRes beauty shots 2224×1548 25 fps of real store shelves with products, e.g. `34_B102C007_251026_RO00_Olej_Range.mov` = full oil bay (olive oils Gallo / GustoBello on top, Wyborny, Polski oils below, SUPER CENA tags), `11_B102C014_251026_RO00_Olej.mov`, `42_B004C023_251130_RNWH_Maka_Range.mov` = Plony Natury flour bay (MĄKA ŻYTNIA / BABUNI / TORTOWA, kasze, ryż; frame 0 left part person-free); frame 25 = woman with red cart right next to the flour rows (scale ref for pack size; copy `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\2027\MOJA_MA\GROCERIES\01_STYCZEN\source\A006C010_AP\ref\maka_range_B004C023_f025_osoba.jpg`) | **Real shelf refs for shelf swaps** (Artem 12-09: GROCERIES 14 oil shelf; crop a person-free frame) |
| `X:\BiedronkaPricesOnGoing2026_231510\vfx\assets\BEAUTYSHOT_PRODUKT\MP4_KREACJA\29_B002C028_251123_RNWH_Chipsy_Range.mp4` (other project, read only; 2224×1548, 131 fr) | **TOP crisps / snack aisle**: blue TOP shelf-ready trays with the white Top logo on the lip, Tortilla, Crackers, Paprika (red), Spicy, Paluszki; Bakalland nuts in cardboard trays on top; orange SUPER CENA rail tags. People: man at left (fr 0), women passing, blonde in denim takes Paprika (fr 100-125). Person-free crops: fr 0 x 424-2224, fr 100 x 0-1450 (copies `D:\Biedr\_tmp\snac0050\ref\MS50_chipsy_range_*.jpg`) | **Chips shelf swaps** (Artem 12-21, snac0050 coffee aisle -> TOP crisps); loose guide for trays/fill, labels only from TOP wizki | 2026-12-21 |
| `X:\BiedronkaPricesOnGoing2026_231510\vfx\assets\BEAUTYSHOT_PRODUKT\MP4_KREACJA\` (whole folder, 2026 project, read only) | 46 beauty-shot MP4s of store shelves by product, `_Range` = whole shelf: Ser, Olej, Mleko, Eden, Cosmetic, Kawa, Chipsy, Pierogi/Salatki, Miesa_VAC, Owoce, Warzywa, Majonez, Maka, Czekolady… | **Store shelves for plansza backgrounds** (Artem 12-22), together with the on-set catalog above | 2026-12-22 |
| `X:\BiedronkaMojaMaWiecej2027_233050\vfx\assets\PRODUKTY\CENOWKI\cenowka_od_zawsze_na_zawsze_v001.png` (+ `.webp` original, 1292×626) | **Generic shelf price tag** (Artem 2026-12-10): electronic shelf label, dark grey frame, red field with the yellow/orange round logo «OD ZAWSZE NA ZAWSZE · CODZIENNIE NISKIE CENY» with the ladybird, barcode on the right, no price | **Replacing visible prices** in live shots after the client's OK (Piotr's rule 12-09: closeups → generic tags, wide aisle shots stay) | 2026-12-10 |
| `vfx\assets\_on_set\AKTORZY\<Name Surname>\` | Rights-purchased actors' photos (Artur copies them, 2026-12-07; folder names with spaces, e.g. `Grzegorz Kasprzyk`) | **Faces for actor swaps** — names as in the breakdown AKTORZY column |
| `vfx\shots\2027\<KAMPANIA>\<KATEGORIA>\<MM_MIESIAC>\genai\` | Picked generations named by ORKA Katalog (`WIECEJ_DAIRY_STYCZEN_MLEKO_V01.png`); Artur's program `X:\BiedronkaMojaMaWiecej2027_233050\ORKA_Katalog.lnk` | Approved/picked stills of the campaign; Artur's SER_V01–V23 in DAIRY are his |
| AITest spot folders, e.g. `X:\BiedronkaAITest_231450\vfx\shots\RYBY\source\WIECEJ_FISH_v007_reduce\(Footage)\IMAGES…`, `…\Wiecej Dairy\genai\20261123\`; renders `X:\BiedronkaAITest_231450\output\<YYYYMMDD>\` | Stillomatic frames of each 30" spot (locations, cast, current packshots and price-card slots) | WIECEJ location consistency: packshot backgrounds come from these |
| `X:\BiedronkaPricesOnGoing2026_231510\client\` and `X:\BiedronkaPricesOnGoing2026_231510\vfx\shots\2026\NISKIE CENY\` (other project, read only) | 2026 agency wizki and cenówki (`client\<SECTION>\<date>_WIZKI\`, `_CENOWKI\`); NISKIE CENY offer shots of 2026 searchable by product name | **Wizki / pack refs for 2027 weekly offers** (Artem 12-20) |
| `X:\BiedronkaPricesOnGoing2026_231510\vfx\_out\Plansze_Do_Spotu\<NISKIE_CENY\|FRESH\|XMAS\|...>\W<NN>\` (other project, read only) | 2026 boards by week, `W<NN><A/B>_<Produkt>_vNN_Alpha.png`, 2500×1500 RGBA, product with shadow, no price card | **Wizki for the 2027 offers named by week** (Artem 12-22): column N «UWAGI» of the offers tabs in the production table, e.g. «wizka T41A» = `NISKIE_CENY\W41\W41A_Ser_v01_Alpha.png`. Grocery, dairy, charcuterie, home = NISKIE_CENY; fruit, veg, meat, fish = FRESH |
| `X:\BiedronkaPricesOnGoing2026_231510\vfx\shots\2026\<NISKIE CENY\|FRESH>\W<NN>\dmp\W<NN><A/B>_<Produkt>_vNN.aep` (other project, read only; main campaigns are NISKIE CENY and FRESH) | AE project of a 2026 board: `PLANSZA_EXPORT` > week comp > `place_pack_lazienka 11`, the comp where the packs are put together; each pack points to agency files in `client\<KAMPANIA>\<YYYYMMDD>_WIZKI\` | **Separate wizki of a 2026 week when there is no separate link** (Artem 12-22). Do not open in AE: `py -I D:\Biedr\_tools\aep_files.py <project.aep>` lists the packs and their files on X: |

## Still missing (asked, not yet supplied)
- Torba AP 01: skyr pack (scene 7), checkout/receipt (10).
- 2027 WIECEJ FISH: pack photos for ŁOSOŚ ŚWIEŻY PORCJA, PSTRĄG ŁOSOSIOWY, MINTAJ FILET (January list) — only DORSZ / PSTRĄG patroszony / KREWETKI gotowane / ŁOSOŚ porcja rodzinna exist.
- MojaMa AP 01: nothing outstanding — all nodes used on that board are logged above.

- **SUPER CENA price tag** (Piotr, 2026-12-10): `X:\BiedronkaMojaMaWiecej2027_233050\client\MOJA_MA\20261210\SUPER_CENA.jpg` — generic tag that replaces readable shelf price tags in close-ups (MOJA MA and WIECEJ).
  - **The real orange shelf tag to use for every price-tag swap** (Artem, 2026-12-16): `X:\BiedronkaMojaMaWiecej2027_233050\client\PRZEDPRODUKCYJNE\20261214_SUPERCENA\` — `Tag_100x39_loja_SUPER_cena_cut_back.png` (orange card) + `Tag_100x39_loja_SUPER_cena_cut_supercena.png` (text, frame, barcode; 1182x461 each, compose them), preview `..._cutP_podglad.jpg`, sources `.ai`; `Tag_A5_...` is a poster, not a shelf tag. Composed + padded to 2.2:1 for Flow (refs over 2.5:1 are refused): `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\MOJA_MA_HOME_CARE\home0210\source\ref\supercena_tag_100x39_pad.png`.
  - **Size and look on the rail:** minimal cards in thin dark holders, ~3x smaller than ordinary price tags (Seedance makes them too big unless told). Example clip: `X:\BiedronkaPricesOnGoing2026_231510\vfx\assets\BEAUTYSHOT_PRODUKT\MP4_KREACJA\4_B001C040_251019_ROKM_Fussini.mp4` (frame 40 saved as `...\home0210\source\ref\supercena_rail_example_Fussini_f040.jpg`). How it looks there: the grey metal price rail along the shelf edge; at intervals (roughly one tag per two or three packs) a slim dark-grey electronic-label-style holder with a thin bezel, clipped flush into the rail, its height about the height of the rail; inside it the orange card, 'SUPER CENA!' in black bold capitals in two lines inside the red open rounded frame, a thin barcode strip at the right edge. The card is matte, lit softly like the rail, no glare, slightly soft with the shelf's depth of field; between the tags the rail is plain and empty. Close-up crop: `...\home0210\source\ref\supercena_rail_example_Fussini_f040_crop.jpg`.
  - **Blurred tags (Artem, 2026-12-16):** a tag that is soft/blurred in the shot gets no text: just paint its face over in compo in the SUPER CENA card colour (flat fill, the shot's light and blur on top). Text only where it could actually be read.
  - **Scope update (Weronika + Artem, 2026-12-16, overrides 'ALL'):** swap only the MOST readable tags, i.e. close-ups where prices read clearly (Weronika's example: hand with a pickle jar, tags behind it). Wide shots: tags may be blurred in compo instead. Varied tags that are not readable may stay as shot (Weronika: «takie mogą zostać», at most a blur in compo). Workflow: put what we have through Seedance; what it swaps is OK; what it does not swap is not chased with more passes but listed and handed to the producers to decide.
  - **Replace ALL visible price tags that can be read** (Artem, 2026-12-16): white paper tags, orange/yellow tags, white electronic (e-ink) labels, every kind. Say it in the prompt by kind (Seedance 12-16 swapped the yellow ones and left the white electronic label with readable prices) and check every rail in the edit range afterwards.
  - **Marked guide frame (Marcin's method, shared by Artem 2026-12-16):** take a frame of the source, outline every tag to replace (boxes for plaques/large tags, arrows for small shelf labels), group them with lettered captions ("A HANGING PLAQUES", "B SMALL SHELF-LABELS"), and give it to the video model as a reference: "Image N = a frame of Video 1 with the labels to replace marked; replace exactly the marked ones in every frame; the marks and captions are only guides and never appear". It worked for the F&V shot where plain prompts missed tags. Example: `D:\Biedr\refs\supercena_marked_guide_example_Marcin_20261216.webp`. With a moving camera, mark 2-3 frames (start / middle / end) so tags that enter later are covered.
  - Tags are fitted in compo to the frame light; a Seedance pass may first try to replace all visible tags.
- **Client FISH wizki** (Artem, 2026-12-10: shrimps from here): `X:\BiedronkaMojaMaWiecej2027_233050\client\WIECEJ\WIZKI_FISH` — Marinero jpgs (18348872448747 = KREWETKI BIAŁE GOTOWANE, upright copy from Weronika 12-10), CEN_LOSOS_PORCJA.psd (salmon promo board, too mixed for a ref per Artem 12-10; use MARINERO 65109905438963.jpg for the salmon pack), CEN_PSTRAG.psd.

## 2026 planszas: Artur's copy KOPIA_PLANSZ (2026-12-30)

- `X:\BiedronkaMojaMaWiecej2027_233050\production\BiedronkaPricesOnGoing2026_231510\KOPIA_PLANSZ\`: `AEP\2026\<CAMPAIGN>\W<NN>\` (1322 plansza projects, 12 campaigns), `WIZKI\` (263 product folders), `TLA\` (backgrounds), `WIDEO\`, `_indeks.csv`. Read only.
- `_indeks.csv` (`;`, UTF-8 BOM, 45.5k rows): `aep_nowy; aep_oryginal; stara_sciezka; zrodlo; nowa_sciezka; hash; status` = which files each 2026 project uses and where they sit in the copy. Status `ok`, or not copied: `TYLKO NAZWA` (160 files), `BRAK` (32), `FOLDER` (15).
- Lookup: `py -I D:\Biedr\_tools\kopia_plansz.py T41A [word]` (wizki of that week half; `--kind all`, `--projects`). «wizka T41A» in the table = this.
- Checked 12-31: every project and file of the index exists on disk; 52 files on disk are not in the index. WIZKI folder names are not reliable (a file sits in the folder of the first project that used it: `Mleko.png` in `Arbuz`), so go by the index, not by the folder name.
