---
name: feedback-task-queue
description: "When Artem gives a new task mid-work, queue it — finish the current one, then do the queued ones in order without being reminded"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-01T14:01:45.456Z
---

When Artem sends a new task while another is in progress (e.g. "перепиши промпт дорша" during the trout video, then "спочатку пструг"), put it in a queue: finish the current task, then take the queued ones in order and deliver them on my own, without waiting to be asked again. Keep the queue visible in the task list (update_plan) and say in one line what is next in the queue.

**Why:** Artem (2026-12-01): "якщо я даю тобі нове завдання, став його в чергу" — I had held back the dorsz prompt after "спочатку пструг" and only promised it for later.

**How to apply:** "спочатку X" = reorder, not cancel. After finishing X, immediately continue with the next queued item. Related: [[orka-katalog-naming]], [[feedback-flow-nodes-merge]].
