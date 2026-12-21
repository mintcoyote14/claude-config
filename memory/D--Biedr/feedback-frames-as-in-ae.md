---
name: feedback-frames-as-in-ae
description: "Artem wants frame numbers in AE's own display (absolute TC frame count, e.g. 1392038), not plate frame indices"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6054a01f-8a82-4022-b719-dd96fdf0cc9f
  modified: 2026-12-21T10:03:39.126Z
---

When telling Artem frame numbers, give them as the AE time indicator shows them in the shot comp: the absolute frame count of the timecode (Frames display), e.g. `1392038` = TC 15:28:01:13 @25. Plate/source indices ("plate fr 48") alone are not OK; TC in brackets is fine.

**Why:** Artem 2026-12-21 (snac0050), screenshot of AE's comp timer: «вказуй фрейми як в афтері».

**How to apply:** AE frame = TC-of-plate-frame-0 in frames + plate index (comp start TC = plate TC, the 0.05 fr nudge doesn't change the shown number; check `displayStartTime*25` floor). E.g. snac0050: plate fr 0 = 15:28:00:06 = 1392006, so plate fr 48 = 1392054. Source/take frames: convert via the layer start (src fr k on a layer from plate fr S = AE frame base+S+k). Related: [[feedback-edit-timecodes]], [[feedback-chat-style]].
