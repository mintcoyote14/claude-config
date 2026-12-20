# Biedronka glossary (price spots 2026, weekly offers 2027)

Shared by all Biedronka sessions. Definitions and locations only; the method lives in the file named under «Method». Polish terms are kept as the team uses them. Ukrainian forms seen in older files are given in brackets, so a search finds them.
Roots used below: `PRICES` = `X:\BiedronkaPricesOnGoing2026_231510`, `SWIEZ` = `X:\BiedronkaSwiezaki2026_231584`, `ZNC` = `X:\BiedronkaZawszeNiskieCeny2026_232084`, `WEEKEND` = `X:\BiedronkaWeekend2026_231673`, `C27` = `X:\BiedronkaMojaMaWiecej2027_233050`, `SKILL` = `D:\_SCRIPTS_\.claude\skills\biedronka-spot-assembly`.
Written 2026-12-20 from the skill, the memory `D:\Claude\memory\D---SCRIPTS-\` and `D:\Biedr\_tools\offers_2027.md`.

## Words with two meanings: which one we use

| Word | Meaning A | Meaning B | Rule |
|---|---|---|---|
| **wizka** (візка) | **pack image**: the agency or Katalog photo / visualization of one product, by product index (2027 `WIZKI_PNG_PSD`, 2026 `client\…\YYYYMMDD_WIZKI\`, sheet column M «WIZKI / NR INDEKSÓW») | **board**: our 2026 dmp project `W<NN><A|B>_<Offer>_vNN.aep` and its PNGs `_Alpha` / `_Blat_Tlo` / `_Full` | Write **«pack image»** for A and **«board»** for B. Bare «wizka» only inside quotes. «wizka T50A» (UWAGI, Artur's plan) = **the board of source week 50A**. |
| **plansza** (планша) | = **board** (meaning B above), also `PLANSZA_EXPORT` comp inside a board project | the comp `plansza` **inside an agency price-card PSD** (holds `…_Alpha` + `…_Blat_Tlo`) | Say «board» for A, «`plansza` comp» for B. An info card offer (`niedziela handlowa`, `wydłużone godziny`) is an **info card**, not a plansza. |
| **cenówka** (цінівка, ценувка) | **price card**: the agency PSD per offer, the reference an Oferta must match | the AE comp / layer `Cenowka` (card-or-app animation, see KA) and the comps `Cenowka Pierwsza/Druga/Trzecia/Czwarta` | «price card» for A; layer and comp names stay in backticks. |
| **price tag** | a **shelf tag** in a shot (paper, e-ink); in 2027 close-ups replaced by **SUPER CENA** | used loosely for «price card» in older notes (`feedback_pricetags_user_makes`) | Keep «price tag» for shelf tags only. |
| **dmp** | 2026: week subfolder with **board projects** (`…\W<NN>\dmp\`) | 2027 Katalog / AE projects: digital matte painting folder (`vfx\shots\2027\…\dmp\`, `Biedronka_Lab\dmp\`) | Name the campaign year when it matters. |
| **DMP** | the AE button `D:\_SCRIPTS_\save_to_new_week.jsx` = carry-over | – | – |
| **_shotcode** | 2026: empty **week template folder** in a show root (`…\NISKIE CENY\_shotcode`), copied to make `W<NN>` | 2027 rule (CLAUDE.md): a **folder named by a shot code** (`dair0080`) | Context decides; 2027 meaning wins in new work. |

## Campaign calendar and naming

- **W vs T**: the same week number. We write **W** (folders, files, boards: `W41A_…`), the agency and the CNC sheet write **T** (tydzień: `T41`, `UWAGI: T38A`, spot master comp `…_T41A_…`). `T38A` in a note = `W38A` on disk. Weekly offers 2027 use W for the campaign week (`W01A`) and T for the 2026 source week (`T50A`). Method: `SKILL\references\carry-over.md`.
- **A / B**: halves of a campaign week. A = first half, material due first; B = end of the week, due later. In the CNC sheet the week tab is split into **blocks** (`T42A REG`, `T42A FRESH`, `T42B REG`, `T42B FRESH`); the block, not the base file name, gives A/B of a carried-over board.
- **C** = **Weekend** (also «tani weekend», file prefix `TW`, e.g. `W07_TW_Truskawka_v01_Blat.png`). Weekend runs **one week behind** (rest of the shows on W39 → Weekend W38, tab `WEEKEND T38C`). A C letter in UWAGI always goes to Artem. Root `WEEKEND`: boards `WEEKEND\vfx\shots\W<NN>\dmp\`, outputs `WEEKEND\vfx\_out\W<NN>\`.
- **Source week** (2027 offers): the 2026 week whose board a 2027 offer reuses (`T50A`, `T7C`). Plan: `D:\Biedr\_tools\offers\plan_2027.json`; Artur's tags `2026_T50A` in the Katalog.
- **EMIS / -23LUFS / 0DB / DIGITAL**: audio name parts. `EMIS_TV_-23LUFS` = 30 s TV mix; `EMIS_DIGITAL_0DB` or `6S` = bumper (digital) mix. Audio in `PRICES\audio\YYYYMMDD\` (Świeżaki: in the producer's `finals` folder).

## Shows (2026) and campaigns (2027)

- **CNC**: the weekly price-offer production (sheet «CNC 2026», shows REG / FRESH / GANG).
- **REG** = **NISKIE CENY** (regular, light shelf offers; «regularne»). Spots `PRICES\vfx\shots\2026\NISKIE CENY\W<NN>\compo\`, boards `…\W<NN>\dmp\`, price cards `PRICES\client\NISKIE CENY\YYYYMMDD_CENOWKI\HHMM\`. Spot name `REG_T41A_1`, master `BIEDR_REG_T41A_1_<P1>_<P2>_<P3>_30`. Method: `SKILL\references\reg.md`.
- **FRESH** = meat, fish, counter (lada); sometimes one REG offer inside. Same root, folder `FRESH` (`PRICES\vfx\shots\2026\FRESH\W<NN>\`), price cards `PRICES\client\FRESH\`. Master `BIEDR_FRESH_T…_30`. Method: `SKILL\references\fresh.md`.
- **GANG** = **Świeżaki** (fruit & veg spots with animated figures; «F&V», «OW» = owoce-warzywa in Teams). Root `SWIEZ`, spots `SWIEZ\vfx\shots\W<NN>\compo\`, price cards `SWIEZ\client\YYYYMMDD_CENOWKI\`; their boards are made in PricesOnGoing (`Plansze_Do_Spotu\FRESH`, template `FRESH\_TEMPLATE\GANG_Template_PRODUCTS_v02.aep`). Method: `SKILL\references\swiezaki.md`.
- **FN / FW** = Festiwal Nabiału / Festiwal Wędlin, root `ZNC` (`vfx\shots\FESTIWAL_NABIALU|FESTIWAL_WEDLIN`), no A/B. Method: `SKILL\references\festiwale.md`.
- **ZNC** = Zawsze Niskie Ceny, the festivals' parent project (some old boards carry `ZNC_Export` queue items: not ours to duplicate).
- **Weekend**: see C above.
- **Seasonal templates**: XMAS, SYLWESTER, PIWO variants of the spot and board templates in `…\NISKIE CENY\_TEMPLATE\` and `…\FRESH\_TEMPLATE\`.
- **WIĘCEJ / MOJA MA** (2027): the two 2027 campaigns (categories `WIECEJ`: CHARCUTERIE, DAIRY, FISH, FRUITS_AND_VEGGIES, MEAT; `MOJA_MA`: FROZEN, GROCERIES, HOME_CARE, PROMOTIONAL_MECHANISM, SNACKS_BEVERAGES_SWEETS). Root `C27`, shots tree `C27\vfx\shots\2027\<CAMPAIGN>\<CATEGORY>\<NN_MONTH>\`. **WIĘCEJ NIŻ F&V** = the January 2027 weekly-offer run. Method: `D:\Biedr\_tools\offers_2027.md`.

## Sheet and sources

- **CNC sheet**: Google Sheet «CNC 2026», id `14sx3NGmiSQVzUtOWI2aBmjG_xbHPhfWlQWPSDVFwvw4`, read-only for us. Per week two tabs: **`CNC T<NN> oferty`** (one row per offer: product, price-card texts, legal, mechanism, column M **WIZKI / NR INDEKSÓW**, column N **UWAGI**) → boards; **`CNC T<NN> TVC`** (one row per spot: `nazwa spotu`, `produkt 1/2/3(/4)`, due date, notes such as «(DN)») → spots. Festival and Weekend tabs follow the same pattern. Method: `SKILL\references\sheet.md`.
- **UWAGI**: the notes column; for boards it names the source week («wizka: T38A», «T38B fresh»). Links to transfernow or to the agency server (`download.agencjadart.com`) = new material, done by hand.
- **Index** (nr indeksu): Biedronka product number (`125569`), the key of pack images in the Katalog and in column M. Some files carry an EAN instead.
- **ORKA Katalog** (codename **KROPKA**): Artur's 2027 file browser and tag database, read-only for us. Data `C27\vfx\assets\PRODUKTY\PROGRAM\KATALOG\` (`_katalog.csv`, `_wizki.csv`), reader `D:\Biedr\_tools\katalog_read.py`. Tags: campaign week (`W01A`), offer name, source week (`2026_T50A`). Reference: memory `D:\Claude\memory\D--Biedr\orka-katalog-naming.md`.
- **Pack-image base 2027**: `C27\vfx\assets\PRODUKTY\WIZKI_PNG_PSD\` (folders by company; produce in `OWOCE_WARZYWA\<Produkt>\`). 2026 agency pack images: `PRICES\client\<NISKIE CENY|FRESH>\YYYYMMDD_WIZKI\<Name>\`, festivals `ZNC\client\YYYYMMDD_WIZKI\`. Turning a pack image into a masked PSD: `SKILL\references\wizki-photoshop.md`.

## Board (2026 «wizka» / plansza)

- **Board** = one product arrangement on a table, built in a dmp project (`W<NN><A|B>_<Offer>_vNN.aep`, master comp named by the week `W<NN>`, packs placed in comp `place_pack_lazienka NN`), rendered as three PNGs: **`_Alpha`** (packs only, alpha), **`_Blat_Tlo`** (table + background), **`_Full`** (as seen). Templates: `…\NISKIE CENY\_TEMPLATE\REG_Template_PRODUCTS_v01.aep`, `…\FRESH\_TEMPLATE\FRESH_Template_PRODUCTS_v02.aep`, `GANG_Template_PRODUCTS_v02.aep`, seasonal XMAS / SYLWESTER versions.
- **output** (board renders): `PRICES\output\<NISKIE_CENY|FRESH>\YYYYMMDD\<project>\…_Full|_Blat_Tlo|_Alpha.png`.
- **Plansze_Do_Spotu**: `PRICES\vfx\_out\Plansze_Do_Spotu\<SHOW>\W<NN>\<project>_Alpha.png`, the copy of `_Alpha` the spot IMPORT script picks up; also the archive to search before carrying over (folders also for FOOTBALL, FESTIWAL_NABIALU, TLUSTY_CZWARTEK, holidays).
- **Carry-over** (DMP, «перенос візок»): copy the source-week board project into the new week as `v01` (rename week comps and folders, clean and duplicate the render queue, render the PNGs). Only on Artem's command; C letters always asked. Method: `SKILL\references\carry-over.md`; rules memory `D:\Claude\memory\D---SCRIPTS-\biedronka-wizki-rules.md`.
- **Blat**: the table top. Spot layers `Blat_Niskie_Ceny.png` (light, REG), `Blat_Meat.png` (dark, FRESH meat), `Blat_Ryby.png`, `Blat_Swieze.png` (GANG), library `PRICES\vfx\assets\BEAUTYSHOT_TLA\2026\_BLATY\`. **Table height** = the back / front edge of the table in px (e.g. 597/845); the agency changes it between weeks, so it is measured per week. Method: `SKILL\references\pipeline-rules.md` §4, `reg.md`, `fresh.md`.
- **TLA / tła** = backgrounds. Spot background comps (`EDEN`, `SLODYCZE`, `KAWA_HERBATA_Precomp`, `WEDLINY_SER_Precomp`, `Mieso_VAC`, `Ryby`, `Owoce`, `Warzywa`…) under the locked layer `TLA Warstwy ukryte`; board backgrounds **KREACJA** `PRICES\vfx\assets\BEAUTYSHOT_TLA\KREACJA\*_Kreacja.png`. Product → background table: `SKILL\references\reg.md`.

## Spot (2026 price spot)

- **Spot** (TVC): 30 s, 3 offers (REG/FRESH; sometimes a 4th info card), 2 offers in GANG and festivals. Project `W<NN><A|B>_<N>_<P1>_<P2>_<P3>_vNN.aep` (file with W, master comp with T). Product order in the name = Oferta order.
- **Bumper**: a 6 s digital spot = intro + one offer + outro, separate project `…_Bumper_<Offer>_v01.aep`, master `…_6`, rendered **144 frames** (0–5.76 s). Method: `SKILL\references\bumper.md`.
- **Master comp**: the spot's final comp (`BIEDR_REG_T…_30`, `BIEDR_FRESH_T…_30`, `BIEDR_GANG_T…_30`, `BIEDR_FESTIWAL_WEDLIN_T…_30`). Contains `Oferta N`, `*_Beautyshot`, `Transition_LOGO_NN`, `Logo_ROG`, `Opening`, `OUTRO_SUPER_SHORT`, audio.
- **Oferta** (оферта): one product segment of a spot; in AE the comp `Oferta N` built **1:1 after its price card** (separate layers: preview, data, legal, Cenowka, MD, sticker, mechanism, `…_Alpha`, blat, background, person). Method: `SKILL\SKILL.md` + `references\pipeline-rules.md` (checklist).
- **Preview** (прев'ю, PREVIEW): the untouched price-card comp as the first layer of `Oferta N`: enabled, guide, opacity 50 %, Normal.
- **Price card comp**: the comp AE makes when importing the agency PSD (`compRetainLayerSizes`) + its folder `… Layers`; never edited, kept in project folder **`_CENOWKI`** (replaced versions in `_CENOWKI\_OLD`, colleagues' in `_CENOWKI\_`).
- **data** (`data`, `data OK`): the date badge (offer dates) in the price card.
- **legal**: the small print line (`Limit dzienny…`, `*Przy zakupie…`, `Oferta obowiązuje…`); checked for typos and dates every time.
- **mechanizm / mechanism**: the promo mechanic graphic (`2+2 GRATIS`, `DRUGI 60% TANIEJ`, `XX procent taniej`, `SUPERCENA` mechanic) in comp `mechanizm` / `Mechanizm`. For a non-Biedronka brand the offer is shown by its mechanism; Biedronka own brands get a price card.
- **KA** (karta / aplikacja, «z kartą lub aplikacją», `z KiA kopia 2`): the «with card or app» badge in the PSD. In the Oferta it is replaced by the animated layer **`Cenowka`** at the KA position; the static KA is not copied.
- **MD** = **mieszaj dowolnie** («mix freely»): PSD layer `nowy mieszaj`, replaced by the animated comp `MD` (starts at 0.4 s).
- **Sticker** (stikery, STICKERY): small badges on the price card. Animated versions: `sticker_LD/LG/PD/PG` (weight / volume, chosen by the tail corner), `sticker gramow`, `pakowany prozniowo` (`pakowany 2`), `produkty_chlodzone` / `produkt_mrozony` (`PRICES\vfx\assets\STICKERY\produkt_mrozony\`), `produktpolski`, `RECYKLOMAT_*`, **MEGA PAKA**, `TYLKO Z APLIKACJA`. Rule: animated replaces static, starts at frame 10 (shifted, not trimmed). Method: `SKILL\references\stickers.md`.
- **`Cenowka Pierwsza / Druga / Trzecia / Czwarta`**: comps in spot templates v10+ holding the whole price-card «palette» (Cenowka, MD, stickers `_N`) for offer 1–4. Method: `SKILL\references\reg.md`.
- **Lada / Lada Tradycyjna**: the serviced meat counter; FRESH lada offer (last offer), badge `Lada_Tradycyjna_*.png`, beautyshot `LADA_Miesna`. **VAC**: vacuum-packed meat (`Mieso_VAC`).
- **Beautyshot**: product beauty clips in `Pierwszy/Drugi/Trzeci/Czwarty_Beautyshot` comps (one clip soloed per offer, 200 frames). Before Oferta 1 always a beautyshot; before later offers either a beautyshot or a short transition, never both.
- **Transition_LOGO_NN**: short logo transition (expression-driven blur), marker = offer start; unused ones disabled at frame 0. **Logo_ROG**: corner logo animation. **Opening / OUTRO_SUPER_SHORT**: intro and outro.
- **People** (ludzie, ROTO): rotoscoped shoppers in background comps; clips `man_01–04`, `woman_01–04` in `PRICES\vfx\assets\LUDZIE\` and `PRICES\vfx\assets\BEAUTYSHOT_TLA\2026\NOWE_ROTO\`; no short sleeves or shorts; different person per offer.
- **DN** = Dzień Nauczyciela; generally a **holiday offer** option: holiday badge in `Logo_ROG` + special transition. Method: `SKILL\references\stickers.md`.
- **Info card** («niedziela handlowa», «wydłużone godziny handlu», `CC_…handlowa_wydluz_godz`): last offer without its own background; reuses the previous offer's background shifted in time. Method: `SKILL\references\reg.md`.
- **KONTROLA CENOWEK**: locked check layer in the master; not touched.

## Folders and states

- **compo**: week folder with **approved** spot projects only. **`compo\_ai_progress\`**: where Claude works; backups in `_ai_progress\_backup\<name>_YYYYMMDD_HHMM.aep`. **`vfx\temp\AI_TEST\`**: sandbox for reading colleagues' projects.
- **finals**: spot frame renders, `PRICES\finals\T<NN>\<producer folder>\<master>\<master>_[#####].dpx` (DPX sequence, folder made by the producer with the wav); bumpers `PRICES\finals\T<NN>\DIGITAL_<NN>A_6\…`; Świeżaki `SWIEZ\finals\T<NN>\…`. Method: `SKILL\references\render-prep.md`.
- **_out**: `vfx\_out\…` deliveries (2026 `Plansze_Do_Spotu`; 2027 `vfx\_out\SHOT_SPOT\…`, always overwritten in place per CLAUDE.md).
- **«випусти» / «надпиши»** (Artem's render words, CLAUDE.md 2026-12-15): «випусти» = render to a NEW file with the next free name (start it yourself); «надпиши» = overwrite the existing file. «запускай рендер» / «випускай фрейми» in older notes = start the render.
- **transfernow**: download links in UWAGI for new agency material; downloaded only with Artem's «так».

## 2027 offer and packshot terms

- **Packshot** (2027): 62-frame product shot designed by Darya; price card, sticker, date and legal animate in AE only, in fixed zones (pack on the left). Memory `D:\Claude\memory\D--Biedr\packshot-rules-2027.md`.
- **SUPER CENA**: the generic shelf price tag that replaces readable shelf prices in 2027 close-ups (`C27\client\PRZEDPRODUKCYJNE\20261214_SUPERCENA\`). Not a price card, not the `SUPERCENA` mechanism. Memory `D:\Claude\memory\D--Biedr\price-tags-super-cena-2027.md`.
- **Week branch**: a Claude session per campaign week (`W01`, `W02`…) started by the offers branch from `D:\Biedr\_tools\cards\week_brief.md`.
