---
name: feedback-take-shorthand
description: "Artem's shorthand for generations: 13-3 or 13 3 = generation v13, take 3"
metadata:
  type: feedback
---

Artem (2026-12-22): «щодо версій генерацій буду писати так: 13-3, це означає тринадцята генерація, третій дубль»; it may also be «13 3» with a space.

**Why:** short and the same in every branch.

**How to apply:** first number = the gen node version (vN), second = the take in its batch, counted as Flow shows them from 1. Name takes back to him the same way. If the branch has two series with the same number (still and video, or a patch), and the context does not settle it, ask which one.

**Finding the take:** a batch of 3 = three jobs `%APPDATA%\orkan-flow\jobs\<id>\` (`job.json` + `output-0.png`) with the same `sourceName`; take number = LEFT TO RIGHT in Flow, as Artem sees them (`position.x` in job.json; the same as the order by `createdAt`, 64 batches checked), never by file or finish time (checked 12-22 on 5 earlier picks).
