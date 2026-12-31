---
name: feedback-one-run-block
description: Everything Artem has to run in one step goes in ONE command block, also copy + delete
metadata:
  type: feedback
---

Give Artem one block to run per step, never two in a row (2026-12-31: «чому ти не об'єднуєш 2 блоки в один?», after an x_block copy and a separate Remove-Item).

**Why:** x_block.py only copies, so the delete came as a second command; for him it is an extra click.
**How to apply:** one single-line command: the x_block, then the Remove-Item of the exactly named file, only if the MD5 of the new file is right (the .ps1 returns no error code on failure). Deletes only for files he named or I just released.
