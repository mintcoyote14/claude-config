---
name: weekly-offers-2027-new-pipeline
description: Weekly offers 2027 are a brand-new project: build a new pipeline around Artur's ORKA Katalog, do not carry the 2026 price-spot pipeline over
metadata:
  type: project
---

Artem 2026-12-20: «важливо памятати - це абсолютно новий проект, ми маємо вибудувати новий пайплайн, згідно з каталогом Артура».

Said while the 2027 weekly offers (WIĘCEJ NIŻ F&V, branch «WO 2027 · control via ORKA Katalog») were being set up and the 2026 `biedronka-spot-assembly` skill was being cleaned.

Same day, two more lines from him: «це не ті шоти, що ми будували з 2027» and «тут треба буде генерувати шоти з цінівками». So an offer is NOT a live-action production shot (no plate, no edit range, no camera clip, no `_out\SHOT_SPOT`): it is a GENERATED product shot that carries a price card (cenówka). The shot tools built for 2027 production (`new_shot.py`, `new_shot_project.py`, `edit_watch.py`, `release.py check` against a plate TC, `cards\shot_tech.md`) do not apply as they are. Reusable pieces: the Flow board (production board 8766, section per table tab; the offers profile on port 8767 is paused since 12-21), `snippet_new.py`, `take_in.py`, the AE slot hook, `x_block.py` (it allows `vfx\shots\2027\...`). Price-card rules that already exist: [[packshot-rules-2027]] (Darya designs, we animate, 62 frames, price card animated in AE only) and «Artem makes price tags himself, never a tag or its text in a generation prompt» (memory `D--Claude\feedback_pricetags_user_makes.md`).

**Why:** the 2026 price spots had their own structure (week folders, `finals\BIEDR_REG…`, CNC sheet, templates). In 2027 Artur's Katalog defines where files live, how they are named, which pack image belongs to which week (tags), tasks and output.

**How to apply (my reading, he gave only the principle):**
- Structure, names, statuses and sources for 2027 offers come from the Katalog: folders `vfx\shots\2027\<KAMPANIA>\<KATEGORIA>\<MIESIAC>\...`, file names by the Katalog scheme, pack images by tags in `_katalog.csv`, tasks in `_zadania`, output `output\<WIECEJ|MOJA_MA>\<date>`. Details: [[orka-katalog-naming]].
- The 2026 skill and its memory are a reference for techniques only (how a cenówka PSD is built, how a 2026 board looks); never copy their folder scheme, naming or step order into 2027 without checking it against the Katalog.
- Where the Katalog has no answer yet (plan object, output names for offers, where finished boards go), make it a proposal for Artur through Artem, not a private convention.
- Working files of the offers pipeline: `D:\Biedr\_tools\offers_2027.md`, `offers_check.py`, `offers\plan_2027.json`, `cards\price_card_shot.md` (start page) + `cards\price_card_reference.md` (`cards\week_brief.md` is not in use since 12-21); glossary `D:\Claude\Orka\biedronka-glossary.md`.

**Artem's decisions after the first price-card day (2026-12-20 evening, to the pipeline session):**
- Price cards come from the agency as PSD. We do NOT build a pipeline around changing them and no AE project builder for card versions: «цінівки ми діставатимемо від агенції, тому не варто будувати якийсь пайплайн навколо їх змін». Only when the agency asks to change specific digits or letters: change exactly that, without breaking the layout, keeping the font types and look; legal can be fixed in Photoshop, text in Illustrator; that happens at the air-prep stage.
- The three versions (ACTUAL / SEMI_TRANSPARENT / WHITE) were pre-production only: the agency decides how the cards look and sends PSDs. «ми це не робимо».
- Deliverable: mp4 for now («побачимо чи не треба буде прорес, але поки мп4»).
- Flow: split by weeks, with the products on their own tabs inside («якось треба розподілити по тижнях, а в них продукти конкретні по закладках»).
- Legals can differ per card: the zones script must read them each time. TV safe zones get a rule of their own ([[feedback-tv-safe-zones]]).
- Tools built on his «так»: `card_zones.py`, `still_crop.py`, `offer_check.py`, the price-card folders in `x_block.py` ([[pipeline-scripts]]). Still to do on his «так»: `snippet_new.py` / `take_in.py` for offer records.
- Length of a price-card shot: **4 seconds** (Artem 2026-12-20: «4 секунди»; 100 frames at 25 fps, generate 6 s for the handle). This replaces the 62 frames of [[packshot-rules-2027]] rule 11 for 2027 price-card shots.

**Order of a price-card shot (Artem 2026-12-21, to the pipeline session, verbatim):** «спочатку робимо стілку, агенція затверджує і присилає нам разом з цінівкою, тоді ми оживляємо стілку».
- **Changed 12-22 (Artur + Artem)**: the video starts right after the agency approves the still, the price card is NOT awaited; accepted files are copied to `genai\Approved STILL\` and `genai\Approved VIDEO\`. Replaces the 12-21 «card first» gate in the next line. How: card `price_card_shot.md` step 4c.
- Two stages with the agency in between: (A) still: table row, wizka, refs, location → Nano Banana still → into `output`; the producers send it to the agency (we do not: [[producers-2027]]); (B) after the agency approves and sends the price card: fit the still under the card, crop, Seedance video, AE, output.
- So the agency card PSD does NOT exist when the still is made. My proposal of the same day («card PSD on disk before the branch starts») was wrong for stage A; the card is the entry condition of stage B only. Corrected with WO 2027 the same evening.
- Layout of the still without the agency card (Artem 2026-12-21, minutes later): «до стілки можна приблизно приміряти елементи цінівки». So in stage A the still is tried roughly against card elements from a provisional 2027 card of the same kind (WO 2027 uses e.g. `X:\BiedronkaMojaMaWiecej2027_233050\client\PRZEDPRODUKCYJNE\20261219_cenowki\WHITE\Stilomatic_v10_pomidory_v03.psd`); the exact fit (`card_zones.py`, AE, `still_crop.py`) is stage B with the agency's card. Standing rules still apply ([[feedback-tv-safe-zones]]).
- Wizki land in `client\<KAMPANIA>\<YYYYMMDD>_WIZKI\<product>\` (Artem unpacks the table's transfernow link there; via WO 2027 12-21).
- `plansza_start.py <record> [--stage still|video]` checks the gate of each stage ([[pipeline-scripts]]).
