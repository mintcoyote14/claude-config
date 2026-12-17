---
name: feedback-out-timecodes
description: "AE shot comps / _out renders must carry the shot's plate timecode (the TC of the file in _out); check it every release"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-16T14:51:28.462Z
---

Artem 2026-12-16: «в проектах треба контролювати тайм коди шотів, які вказані в ауті, це допомагає при монтажі».

**Why:** the editor conforms our `vfx\_out\SHOT_SPOT\<SPOT>\<shot>.mov` back into the edit by timecode; a wrong start TC means manual re-sync.

**How to apply:** for every shot comp and its OUT comp, the comp start timecode (displayStartTime) = the plate's source TC (the TC of the original/plate file in `_out` or `PRODUCTION\<SPOT>\<shot>\source\<shot>.mov`, ffprobe `format_tags=timecode`), same length/frame rate (25 fps). After every `_out` render check with ffprobe that the new file's TC and frame count equal the plate's; report the TC in the release note. Per-shot projects inherit this. Related: [[delivery-rules-2027-shot-spot]], [[feedback-edit-timecodes]].

**Float trap (12-16, home0220/home0230/GROCERIES):** displayStartTime set to the exact plate TC can render the _out one frame early (e.g. 18:11:55:04 instead of :05). Fix: nudge the start a fraction of a frame later (seconds value whose frame fraction is ~0.15, e.g. 66557.8046875 instead of .796875; HOME used displayStartFrame +1 on both shot and OUT comp). Never trust the comp value: ffprobe the rendered _out TC every time.
