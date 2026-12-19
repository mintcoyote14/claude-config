---
name: workflow-frames-first-2027
description: "Biedronka 2027 shot changes from Weronika's breakdown: frames (stills) first, client approves the breakdown, only then video"
metadata:
  node_type: memory
  type: project
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-07T13:07:14.661Z
---

Since 2026-12-07 (Piotr Kłosowicz, Teams, to Artem / Pavel Radkevich / Jędrzej Sosnowik): for the shot changes Weronika distributed on the cloud we make **only frames (klatki) for now**. The breakdown with the changed frames goes back to the client, and **video shots are made only after the client accepts it**. Artem hadn't heard about this before the message; we had already started video swaps (DAIRY 10/12/13, FISH r057 Martyna v3, r063 noboy + Luiza in AE; Grzegorz v2 and Natan v1 drafts as snippets).

**Why:** the client approves changes on stills first, so no video is spent on rejected changes.

**How to apply:** for each of Artem's shots ([[biedronka-2027-production]]) deliver one changed frame matching the breakdown frame (`D:\Biedr\breakdown\_frames\ARTEM\...`). Where a video take already exists, a frame can come from it; the rest are still edits. Video passes wait for the client's OK (Artem paused video the same day; snippets and AE takes kept).

**Frame recipe (Artem, 2026-12-07):** take the frame from the shot's AE comp, at the moment where the changes show best: faces of every swapped person plus the product. Render it from AE to `source\<clip>_AP\frames\<clip>_f<comp frame>_<take>.png`. Then write a Nano Banana fix snippet (`nano-banana-2-1`, 2K, 16:9, thinkingLevel high, batch 3, gen `WF_<clip>_frame_vN`) that adds whatever the video doesn't have yet. Several people in one still pass is OK. The outfit chosen for the frame becomes the outfit for the video later. Products need the client's wizka: don't invent packs. Delivery folder: still open.

**Update 2026-12-08 (Weronika's brief):** actors are swapped straight in video and the shot is sent for OK; only the product / aisle swap is approved on a still (or on the shot). Order (Weronika 12-08): swap the actors first and send the shot; after her OK swap the product / aisle.
