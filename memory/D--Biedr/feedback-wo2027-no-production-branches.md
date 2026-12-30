---
name: feedback-wo2027-no-production-branches
description: WO 2027 handles offers (planszas) only; no relaying or reporting on production shot branches, no common board watcher
metadata:
  type: feedback
---

WO 2027 does not touch production branches: no relaying board comments to them, no reports about them (Artem 2026-12-30: «гілки продакшену не стосуються тебе»).

**Why:** the common board watcher in WO 2027 caught a comment on meat0140, and WO 2027 passed it on and reported it.
**How to apply:** WO 2027 listens only with `wait_request.py --main wo` (offer shots without a listening branch, split by Fable 12-30); offer branches use `--shot`. Production comments belong to the shot branch and PROD 2027. See [[feedback-wo2027-milestones-only]].
