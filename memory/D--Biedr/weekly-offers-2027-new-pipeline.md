---
name: weekly-offers-2027-new-pipeline
description: Weekly offers 2027 are a brand-new project: build a new pipeline around Artur's ORKA Katalog, do not carry the 2026 price-spot pipeline over
metadata:
  type: project
---

Artem 2026-12-20: «важливо памятати - це абсолютно новий проект, ми маємо вибудувати новий пайплайн, згідно з каталогом Артура».

Said while the 2027 weekly offers (WIĘCEJ NIŻ F&V, branch «WO 2027 · control via ORKA Katalog») were being set up and the 2026 `biedronka-spot-assembly` skill was being cleaned.

Same day, two more lines from him: «це не ті шоти, що ми будували з 2027» and «тут треба буде генерувати шоти з цінівками». So an offer is NOT a live-action production shot (no plate, no edit range, no camera clip, no `_out\SHOT_SPOT`): it is a GENERATED product shot that carries a price card (cenówka). The shot tools built for 2027 production (`new_shot.py`, `new_shot_project.py`, `edit_watch.py`, `release.py check` against a plate TC, `cards\shot_tech.md`) do not apply as they are. Reusable pieces: the Flow board (offers profile on port 8767), `snippet_new.py`, `take_in.py`, the AE slot hook, `x_block.py` (it allows `vfx\shots\2027\...`). Price-card rules that already exist: [[packshot-rules-2027]] (Darya designs, we animate, 62 frames, price card animated in AE only) and «Artem makes price tags himself, never a tag or its text in a generation prompt» (memory `D--Claude\feedback_pricetags_user_makes.md`).

**Why:** the 2026 price spots had their own structure (week folders, `finals\BIEDR_REG…`, CNC sheet, templates). In 2027 Artur's Katalog defines where files live, how they are named, which pack image belongs to which week (tags), tasks and output.

**How to apply (my reading, he gave only the principle):**
- Structure, names, statuses and sources for 2027 offers come from the Katalog: folders `vfx\shots\2027\<KAMPANIA>\<KATEGORIA>\<MIESIAC>\...`, file names by the Katalog scheme, pack images by tags in `_katalog.csv`, tasks in `_zadania`, output `output\<WIECEJ|MOJA_MA>\<date>`. Details: [[orka-katalog-naming]].
- The 2026 skill and its memory are a reference for techniques only (how a cenówka PSD is built, how a 2026 board looks); never copy their folder scheme, naming or step order into 2027 without checking it against the Katalog.
- Where the Katalog has no answer yet (plan object, output names for offers, where finished boards go), make it a proposal for Artur through Artem, not a private convention.
- Working files of the offers pipeline: `D:\Biedr\_tools\offers_2027.md`, `offers_check.py`, `offers\plan_2027.json`, `cards\week_brief.md`; glossary `D:\Claude\Orka\biedronka-glossary.md`.

**Artem's decisions after the first price-card day (2026-12-20 evening, to the pipeline session):**
- Price cards come from the agency as PSD. We do NOT build a pipeline around changing them and no AE project builder for card versions: «цінівки ми діставатимемо від агенції, тому не варто будувати якийсь пайплайн навколо їх змін». Only when the agency asks to change specific digits or letters: change exactly that, without breaking the layout, keeping the font types and look; legal can be fixed in Photoshop, text in Illustrator; that happens at the air-prep stage.
- The three versions (ACTUAL / SEMI_TRANSPARENT / WHITE) were pre-production only: the agency decides how the cards look and sends PSDs. «ми це не робимо».
- Deliverable: mp4 for now («побачимо чи не треба буде прорес, але поки мп4»).
- Flow: split by weeks, with the products on their own tabs inside («якось треба розподілити по тижнях, а в них продукти конкретні по закладках»).
- Legals can differ per card: the zones script must read them each time. TV safe zones get a rule of their own ([[feedback-tv-safe-zones]]).
- Tools built on his «так»: `card_zones.py`, `still_crop.py`, `offer_check.py`, the price-card folders in `x_block.py` ([[pipeline-scripts]]). Still to do on his «так»: `snippet_new.py` / `take_in.py` for offer records.
- Length of a price-card shot: **4 seconds** (Artem 2026-12-20: «4 секунди»; 100 frames at 25 fps, generate 6 s for the handle). This replaces the 62 frames of [[packshot-rules-2027]] rule 11 for 2027 price-card shots.
