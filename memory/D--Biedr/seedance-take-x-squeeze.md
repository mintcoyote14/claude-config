---
name: seedance-take-x-squeeze
description: Some Seedance edit takes come back squeezed horizontally (1-3 %); check every take vs the 24 fps source and stretch X in AE
metadata:
  type: feedback
---

Some Seedance edit takes are narrower than the source: the picture is squeezed horizontally by 1-3 % (Y stays 1.000), so the edges don't line up in Difference. Artem fixes it by hand with X-only scale (2026-12-09, GROCERIES 13: 230.89 x 224.82).

**Why:** checked on 12-09: 13 Ewa sx 1.013 (feature fit), 18 Dominika 1.020; 12 and 14 Luiza 1.000. The black side bars do not show it reliably, the picture inside is what is squeezed.

**How to apply:** after importing a take, measure it with `D:\Biedr\_tmp\plates4k\take_xscale_fit.py <24fps source> <take>` (uv, numpy + opencv: ORB matches, linear fit source_x = f(take_x)). If sx differs from 1 by more than ~0.3 %, set the layer scale to [base*sx, base*sy] and check one frame in Difference. Don't change a layer Artem has already adjusted himself.

**Artem 2026-12-11 («контролюй ширину, бо генерує трохи вузько»):** check the width for EVERY generation put into AE, myself, before reporting, against the plate (not against another AI take). fish0080 zmanekina v5 4k needed X 102.083 % (fixed by Artem in Difference). Stills made from a take frame inherit its squeeze: freezer fill v2 = [3840/5504*1.0208, 2160/3072] = 71.22 x 70.31 %, checked to ~1 px against plate frame 15 (phase correlation on unchanged regions: freezer edge, floor, lid). Nano Banana 16:9 4K output is 5504x3072, not exact 16:9: scale X and Y separately.

**12-15 (day only): measured with Seedance_fix v4** (`X:\3d_storage\AI_scripts\Seedance_fix_v4\seedance_align.py --spatial`, Artem: «візьми собі в роботу»; Bartek recommends it). It prints sx/sy/tx/ty (take = s·orig + t); AE scale = base/s, position = (centre − t)/s. Agrees with take_xscale_fit (WD60 anna manekin 4K: 1/0.9799 = 1.0205 vs 1.0211). Full command in skill ai-video-edit (Seedance_fix section).

**2026-12-15 evening, Artem: «відключай той скрипт Бартека по перевірці шотів, наш метод був краще».** Seedance_fix v4 is off: measure with take_xscale_fit_4k.py / take_xscale_fit.py again. Don't run Seedance_fix unless he asks.
