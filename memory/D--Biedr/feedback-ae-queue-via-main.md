---
name: feedback-ae-queue-via-main
description: "Only one AE 2027 runs; all Biedronka sessions use it strictly in turn — ask the main session \"2027\" for the slot before any AE call, report \"AE free\" after"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 42b53de8-a2fd-4d28-aa9c-db27b55b0d6e
  modified: 2026-12-16T11:37:55.522Z
---

Artem 2026-12-16: «всі по черзі мають робити в ае». The main session "2027" (local_8a8e084c-…) runs the AE queue for FISH / DAIRY / GROCERIES sessions.

**Why:** a single After Effects 2027 instance; sessions opening their projects over each other's unsaved work broke things during the per-shot split.
**How to apply:** before any AE MCP call (open, edit, render, even a frame check) send the main session a slot request and wait for its OK; when done: save, close (project.new save=false is fine), and message it "AE free". AE's dirty flag turns true after any MCP call even on an empty project — not a real unsaved change. Related: [[feedback-ae-undo-mismatch]].

**Hook since 2026-12-16 (safety net, asking still required):** `D:\_SCRIPTS_\_system\mcp_status_hook.js` denies `mcp__aftereffects__*` with a reason starting «AE QUEUE» while another session holds AE (held from first AE call until that turn ends, or 10 min idle; a running call like a render holds up to 90 min). On «AE QUEUE»: no retry loop, don't touch the other project — tell the main session I'm waiting or end the turn and ask later. Before ending a turn that used AE: save and leave AE clean.

**Update 2026-12-18 (Artem, home0200): «не закривай проект, якщо нема на нього черги».** After AE work: save; if no other session is queued for AE, leave the project OPEN and report "AE free (project left open: <path>)"; close it (project.new save=false) only when someone is waiting for the slot.

**12-18 (Artem, relayed by home0200): «не закривай проект, якщо нема на нього черги».** After AE work, save, purge undo and LEAVE the project open. Report "AE free (project left open: <path>)". Close it only when another session is waiting; then 2027 tells the holder to close, or the next session saves it in place and closes it before opening its own. This is in D:\Biedr\_tools\ae_new_shot_project_rules.md §0.
- **12-18 evening, Artem: «щоб гілки не писали про те що просять у тебе слоти, а виконуйте мовчки цю чергу».**
  - The AE queue is silent. I don't tell Artem about slot grants or "AE free", and branches don't mention slot requests.
  - Artem hears about the queue only if it is stuck: a real dirty project, or a wait over ~15 min.
