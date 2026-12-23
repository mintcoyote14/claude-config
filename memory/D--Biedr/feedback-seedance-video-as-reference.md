---
name: feedback-seedance-video-as-reference
description: "When a Seedance edit cannot change motion (head turn), switch the plate from edit source to reference video (Jędrzej's method, Artem 12-21)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5e58ac08-cb66-4fe4-9661-b6544445b16b
  modified: 2026-12-21T17:26:50.384Z
---

A Seedance **edit** keeps the plate's motion. It could not turn the grandpa's head the other way in the A032C004 coffee shot («ja nie mogłem mu odwrócić głowy w inną stronę»). Jędrzej Sosnowik did the same shot by switching the plate to the **reference video** slot instead of the edit source: «zmieniłem na referance to vdie» (Teams 12-21).

**Why:** Artem 12-21: «якщо не йде - пробувати цей метод». Edit mode can't re-act the motion, reference-to-video can.

**How to apply:** first try a normal edit pass. If the change is in the motion itself (head direction, gesture) and edit keeps the old move, make a new node with the plate as the reference video. Check the result: an earlier reference try copied the plate unchanged. Also check framing/timing against the edit range. This replaces the old card line «reference mode copies the plate, don't try». Card: `D:\Biedr\_tools\cards\shot_gen.md`. Related: [[feedback-no-i2v-exact-frame]], [[seedance-add-person-reframes]], [[ai-video-edit-pipeline]].
