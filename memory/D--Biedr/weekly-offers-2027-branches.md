---
name: weekly-offers-2027-branches
description: "2027 weekly offers: WO 2027 controls; since 12-21 one branch per product and stage on board 8766 (week branches W01… and board 8767 paused); not reported to 2027; output in vfx\\shots\\2027"
metadata:
  node_type: memory
  type: project
  originSessionId: 45761b89-cf4d-4650-89db-bdd2e3872117
  modified: 2026-12-20T13:36:37.779Z
---

**State since 12-21 (read this first; the 12-20 text below is the history):** WO 2027 starts one branch per product AND per stage (A still, B video) from `D:\Biedr\_tools\cards\price_card_shot.md`, records on the production board 8766. Per-week branches W01… , `cards\week_brief.md` and the offers board 8767 are NOT in use (paused). Milestones: STILL DONE · STILL IN OUTPUT · APPROVED + CARD · SHOT DONE · BLOCKED; the producers send the still to the agency, we do not ([[producers-2027]], [[feedback-wo2027-milestones-only]]).

Artem 2026-12-20: the weekly offers of the 2027 campaign (first WIĘCEJ NIŻ F&V, January W01A–W04B) are controlled by the offers branch via Artur's ORKA Katalog. Per-week branches are named W01, W02, … and are started/controlled by the offers branch. They work from documents and scripts to save credits (`D:\Biedr\_tools\offers_check.py`, `offers\plan_2027.json`, `offers_2027.md`, `cards\week_brief.md`). Weekly offers are NOT reported to 2027 (2027 does the production spots). Output goes to `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\2027\`. Frictions and tool ideas go to the Fable pipeline branch, which optimizes.

Delivery (Artur 12-20): finished packshots/stills → Katalog «Importuj» window (WIECEJ, FRUITS_AND_VEGGIES, 01 Styczeń, product name e.g. BOROWKA, podfolder genai) → program names them `WIECEJ_FRUITS_AND_VEGGIES_STYCZEN_<PRODUCT>_Vnn` into `vfx\shots\2027\…\01_STYCZEN\genai`. Artem drags them in. Tries + Orkan `.ofl` stay in `vfx\shots\PRODUCTION\<SPOT>\…` as before.

New format 2027 (Artem 12-20): only graphics (price cards, stickers) carry over from 2026; boards are generated anew in Orkan Flow. Pavel does borówka + pomidory; we do the other boards. Offers Flow board = same flow_board.py with `BOARD_PROFILE=offers` on http://localhost:8767/work (records `D:\Biedr\_tools\offers\board\records`, built by `offers_board.py`; snippets `offers\snippets`, "shot" = record id like W01B_TRUSKAWKA; gen node `FV_<katalog_name>_gen_vN` so ★ Pick lands in genai with the Katalog name).

**Why:** 2027 is busy with production spots; Artem wants a cheap, scripted weekly routine.
**How to apply:** don't route offer details through 2027; start product branches from `cards\price_card_shot.md` (not from `cards\week_brief.md`); send optimization points to Fable. Related: [[orka-katalog-naming]], [[feedback-kropka-write-on-command]], [[feedback-watch-process-optimize]].

**Update 2026-12-21 (Artem):**
- «всі генерації йдуть окремими гілками»: every offer product's generation runs in its own branch (started by WO 2027 from `cards\price_card_shot.md`), never in WO 2027 itself.
- Source of truth for offers = Artem's table «2027 offer streams» (tabs `WIĘCEJ T1 oferty`, `MOJA MA T1 oferty`; see [[production-table-gsheet]]): product, card text, mechanism, legal, sticker, wizka link, deadline.
- «оновляєш завдання в каталогу»: each product gets an ORKA Katalog task (`KATALOG\_zadania\<id>.json`, CRLF, indent 1, UTF-8), drafted in `D:\Biedr\_tools\offers\katalog_tasks\` and copied by Artem's `x_block.py` block; updated as the work moves (status, sciezki, wynik). x_block can't overwrite `_zadania` yet (only new files).
- «стілки планші кидай в окремий бок розгортки … відповідно до таблиці»: plansza records sit on board 8766 in a sidebar section per table tab, e.g. spot `WIĘCEJ T1 OFERTY` (record id `WIZKI_<PRODUCT>`, kind offer, so tools still treat it as an offer). Pre-production tests KAWA/MAKA/OLEJ stay in spot `WIZKI`.
- Home or store (Weronika 12-21): the client's number next to each product in tab `<KAMP> T1` (e.g. «pomidor (6)») = the category's VO line (tab `SKRYPTY MOJA MA_WIĘCEJ`); the scene under that line in the accepted edit gives home vs store and the location. WIĘCEJ F&V: lines 1-5 home, 6 store aisle.
- «ці інструкції мають бути перевірені гілками з таблиці перед створенням планш»: every plansza branch checks the table (offer row + number → location + UWAGI FOTO) BEFORE the first snippet; section «BEFORE ANY PLANSZA» in `cards\price_card_shot.md`.
- Branch-start gate (12-21, Fable's measurement of the POMIDOR start: a third of the time went into searching for a card PSD that didn't exist): start a plansza branch only when card PSD, wizka, record, Flow doc and Katalog task are on disk; rules first, then the branch; later rule changes = one line «card changed, re-read <section>». Card = start page `cards\price_card_shot.md` + `cards\price_card_reference.md`.
- Wizki from the table/client always land in `X:\BiedronkaMojaMaWiecej2027_233050\client\<KAMPANIA>\<YYYYMMDD>_WIZKI\<product>\` (Artem 12-21: «візки завжди летять в папку клієнт відповідно до шоту і дати»), e.g. `client\WIECEJ\20261221_WIZKI\pomidor_sliwkowy\`.
- **Changed 12-22 (Artur + Artem)**: the video starts right after the agency approves the still, the price card is NOT awaited; accepted files are copied to `genai\Approved STILL\` and `genai\Approved VIDEO\`. Replaces the 12-21 «card first» gate in the next line. How: card `price_card_shot.md` step 4c.
- Order (Artem 12-21): «спочатку робимо стілку, агенція затверджує і присилає нам разом з цінівкою, тоді ми оживляємо стілку» → stage A still (no agency card; a stand-in card only on Artem's OK), agency approves + sends the card, stage B video. The still goes to `output`; the producers send it to the agency (no «SENT TO AGENCY» step of ours). Milestones in `offers\plansza_status.md`: STILL DONE · STILL IN OUTPUT · APPROVED + CARD · SHOT DONE · BLOCKED.

**2026-12-22 (Artem):** week branches may come back («можливо»): `cards\week_brief.md` stays with the NOT IN USE banner, do not delete it and do not start week branches without his word.
