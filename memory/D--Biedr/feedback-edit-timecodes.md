---
name: feedback-edit-timecodes
description: Every shot comp - mark the edit timecodes (edit IN/OUT from the latest edit preview) and plan tech files / generation ranges against them
metadata:
  type: feedback
---
Before making tech frames (PSD, stills, screenshots), Seedance sources or renders for a shot, find where the shot sits in the latest edit (offline\<date>_PREVKI...\<SPOT>_vsN.mp4), put comp markers EDIT IN / EDIT OUT with the timecodes, and plan everything against that range: a tech frame / AI take must start at least 5 frames before EDIT IN and run at least 5 frames past EDIT OUT. Parts outside the edit = "blind zones" (handles). That is WHERE seams go: joins between plate and AI take, transitions/fades, the frame a tech file (PSD, still, screenshot) is made on and where an AI layer starts or ends. Clean range = EDIT IN - 5 frames .. EDIT OUT + 5 frames (Artem 2026-12-11: 5 clean frames before IN and after OUT as a safety margin). Inside that clean range there must be no seam, no layer start/end, no switch between takes; blind zones begin only beyond those 5 frames.

**Check on every frame request:** when Artem says "make a still on frame X" (then fixed in Photoshop etc.), first check X against the edit: it must lie in a blind zone (before EDIT IN - 5 fr or after EDIT OUT + 5 fr). Check silently: do not report the check when the frame is fine. Only if it falls inside the clean range, warn before doing anything and propose the nearest blind-zone frame.

**Also when I pick the frame myself:** breakdown stills (Nano Banana stills from a plate frame) are tech frames too: take the plate frame from a blind zone where the action still shows (Artem 2026-12-16, HOME CARE: I had taken stills inside the edit, moved to fr 42/42/104). Then Artem: make BOTH — one still from a blind-zone frame and one from inside the edit where everything shows (2 gens per snippet); a close blind-zone frame gets wide frames of the same take as extra refs so the shelf is changed correctly.

**Why:** Artem 2026-12-11 after fish0080: the freezer PSD tech frame was at 1.16 s while the work area started at 1.0 s; he said «на майбутнє - треба відмічати і враховувати таймкоди монтажу і робити технічні файли, як у нас псд і скріни, на сліпих зонах».

**How to apply:** same marker style as fish_piekarnik A/B (EDIT IN at handle end, EDIT OUT on the last frame, work area = edit range). See [[feedback-gen-edit-range-only]], [[feedback-ae-swap-keep-masks]].
