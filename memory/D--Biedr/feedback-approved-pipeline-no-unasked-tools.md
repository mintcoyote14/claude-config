---
name: feedback-approved-pipeline-no-unasked-tools
description: Do not build a tool around a step of an approved pipeline, or run scripts in Artem's Photoshop, when he did not ask; ask the owning 2027 session first
metadata:
  type: feedback
---

2026-12-22 evening, pipeline session. WO 2027 proposed (its own idea, "Artem did not ask for a tool") a shared take/put tool for the label patches of plansza stills (price_card_shot.md step 4a, points 6-7). I built `ps_patch.py` and tested it in Artem's running Photoshop on my own test PSD, which kept popping up while he worked there. Artem: «ти ганяєш фотошопо скриптами?», then «не роби цього, у нас затверджений пайплайн і він ок, щапитай у 2027».

**Why:** the patch workflow had been agreed with him step by step the same day and works; a new tool was not wanted, and test documents appearing in his Photoshop disturbed live work.

**How to apply:** (my reading) a peer's proposal that Artem did not ask for is not a go: for a step that already has an approved way, ask the owning session how it runs and whether anything is missing, and put a new tool to Artem before building. Never start scripts in his Photoshop while he works there.

**Update, same evening (19:20):** Artem: «ну все ж можеш спробувати розробити той свій патч інструмент і розповісти про нього. але тестуй вночі, зараз я маю працювати в фотошопі». So: developing is allowed, Photoshop tests ONLY at night (my rule for the run: only my test PSD on D:, skip if he has unsaved documents open, never save or close his). The tool stays parked (`D:\Biedr\_tmp\ps_patch_test\ps_patch_PARKED.py`, night run `night_test.py`) and is not for branches until he decides after my report. See [[feedback-patch-artem-picks]], [[feedback-pipeline-pieces-to-fable]].

**Artem's own Photoshop scripts (he told me 12-22 ~20:00: «в мене вже є скрипт у фш, я просто виділяю зону, а він робить з неї смарт обджект і називає його порядковим номером»):** `Presets\Scripts\create_select_smart_object_placeholder.jsx` (selection → Smart Object `01`, `02`… with the crop inside as layer `original` and a mask) and `Auto_Align_To_Original.jsx`. Cutting patches is his step with his script: no tool of mine repeats it; anything I build starts from those numbered Smart Objects.

**Why the patches are 1:1 (Artem 12-22 ~20:10):** «я вирізаю патч з пропорціями 1:1, бо в нано банана є функція генерації 1:1 і він ідеально з цим справляється, не треба допасовувати, просто вкладаєш генерацію в смарт обджект». So putting a generation back = fit it to the Smart Object's canvas and nothing else: no align step, no offer of one; a patch or a generation that is not square is the thing to flag.
