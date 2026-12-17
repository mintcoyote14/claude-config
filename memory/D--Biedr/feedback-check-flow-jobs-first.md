---
name: feedback-check-flow-jobs-first
description: "Before saying a Flow node is \"ready/not run\", check the jobs folder; Artem often runs and re-runs nodes himself, so poll it after every snippet and report new takes unasked"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5b8a500a-b4dc-4798-8483-acaa8a9fd62a
  modified: 2026-12-15T16:52:05.181Z
---

On 2026-12-15 (DAIRY dair0080 Gouda v2) I wrote a snippet and said "run the draft, then 4K", while Artem had already generated the v2 draft, looked at it, deleted that v2 take and started v2 again. I missed it, and he had to tell me.

**Why:** Artem runs nodes in Flow himself and often re-runs them (and deletes the take he rejects). If I only look at the board once, my picture of "what is generated / pending" is stale, and I give instructions for steps already done.

**How to apply:**
- After writing a snippet, and whenever Artem comes back to a shot, read the newest jobs in `%APPDATA%\orkan-flow\jobs\*\job.json` (`sourceName`, `state`, `createdAt`, `output-N.mov`) before answering. Note a re-run: same `sourceName` with a newer `createdAt` replaces the older take.
- When a take lands (`succeeded` + output file), tell him unasked: frame check, MD5 copy to the shot's genai, board step state. A deleted take is gone, so do not link or copy it.
- Treat Magnific runs the same way: `spaces_run_status` / `creations_get` after he says "run".
- Do not assume a node is un-run because I never started it. His message is the source of truth, then the jobs folder.

Related: [[feedback-ae-takes-only-on-command]], [[feedback-flow-nodes-merge]].

**Artem 2026-12-16:** «сесії питають чи я запущу генерації сам. звичайно сам, поки нема мср до флоу… такі питання неактуальні, краще відслідковувати генерації через борд». Never ask whether he will run a node; after a snippet is on the board, watch its state on the board (`/api/snippets?status=1`, or the jobs folder) and report new takes / failures unasked.
