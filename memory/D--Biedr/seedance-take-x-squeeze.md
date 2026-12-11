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
