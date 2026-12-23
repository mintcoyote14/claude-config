---
name: feedback-seedance-gen-route
description: "Seedance edit route in force since 2026-12-18 evening: ProRes plate cut 24 fps, edit range only, 480p draft batch 1, Artem finalizes to 4K, FRAMING lock, X-squeeze check"
metadata:
  node_type: memory
  type: feedback
  originSessionId: a6695d38-256b-4440-8f80-a3755bf9150c
  modified: 2026-12-19T14:22:15.124Z
---

Route for every Seedance edit (Artem 2026-12-18 evening «Так, повертаємо», now in `D:\Biedr\_tools\cards\shot_gen.md`; applies to all spots):

- **Source:** ProRes cut from the camera plate (`PRODUCTION\<SPOT>\<shot>\source\<shot>.mov`), never an AE render with effects. 24 fps frame for frame, N = s×24+1 frames (min 97), plate resolution, 16:9 with the plate's bars. Flow conforming is all OFF (0.1.23), so the source must be valid as delivered. Over 200 MB fails: cut with `py -I D:\Biedr\_tools\seedance_src.py <plate> <start> <N> <out_base>` (ProRes HQ → 422 → LT → H.264 under 190 MB). Don't turn on Oversize.
- **Edit range only** (Weronika + Artem 2026-12-09 «де можеш - заощадь»): source = the edit range + a small margin, centred, shortest valid length. Note the start frame S; in AE the take starts at S/25 s.
- **Chained pass** (generation on a previous take): source = the previous finalized take, trimmed the same way when that saves at least one 24-frame second, otherwise the whole take (12-09 overrides 12-07). In AE every take layer stays full length, no trim (12-07, «щоб генерації були однакові»).
- **Snippet:** one 480p Draft node (`"resolution": "480p", "draft": true`; without `draft` it can't be finalized), `batchCount: 1` for video (12-01; stills stay 3). Artem picks a draft and finalizes it to 4K in Flow. A direct 4K node only when he asks. AE and chained passes use finalized takes only.
- **FRAMING block** before STYLE in every edit prompt (Artem 12-18: «в нас завжди має бути фіксація кадру, ми поправляємо кадри, не генеруємо нові»): same field of view, size, positions, camera path; no zoom, crop, reframe, re-centre or stabilisation; black bars stay at the same width; a far or small person stays so. AVOID adds "a zoomed-in or cropped frame".
- **X squeeze:** takes come back 1-3 % narrower in X. Measure every take against the plate (`take_in.py` does it; by hand `take_xscale_fit(_4k).py`) and stretch X only in AE, before reporting (Artem 12-11). Bartek's Seedance_fix v4 is off (12-15 evening, «наш метод був краще»). Stills made from a take frame inherit its squeeze; Nano Banana 16:9 4K is 5504x3072, scale X and Y separately. Don't change a layer Artem has adjusted himself.
- **Stutter check** on every take: `take_stutter_check.py` (see [[feedback-ae-take-import-checklist]]).
- **Sharpness** (Laplacian vs our ProRes plate cut, full / centre, `X:\_users\ArtemP\scripts\lapl_compare.py`): finalized 4K 46/58 (home0200) and 53/56 (home0170), old direct 4K 33/47, draft 10-15/27-31; each chained pass costs ~10 points full frame. Measure only against the plate cut, never an AE render (Artem sharpens there) or Flow's input-0.
- Full-AI i2v shots: whether to finalize the draft or run a fresh 4K node is Artem's call per shot (12-11: a fresh 4K came out choppy and with different action).

- **Never a draft as the source of the next pass**, also on the mannequin route: only the finalized take (Artem 2026-12-09 «не роби більше генерацій з драфтів», confirmed 2026-12-19 «Тільки finalized»).

**Why:** after Bartek's conform fix the finalize is sharper than direct 4K (home0200 test, 12-18); drafts are cheap tries; edit range saves generation; reframed takes can't go over the plate.

**How to apply:** every Seedance edit snippet. Related: [[feedback-flow-nodes-merge]], [[mannequin-route-faces]], [[feedback-no-i2v-exact-frame]], [[orkan-flow-app]].
