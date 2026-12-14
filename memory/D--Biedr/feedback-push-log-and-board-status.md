---
name: feedback-push-log-and-board-status
description: "After every OneDrive push write a W-NNN entry in _pipeline\\agents\\WORK.md for the home Claude; keep production_shots.json step states/status current (state \"ae\" when a take is in AE)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ce8738f3-f744-4b56-a947-6488c983d1c3
  modified: 2026-12-09T17:50:18.944Z
---

On 2026-12-08 Artem asked «ти пишеш інфо про пуш в якомусь логу для домашнього клода?». Answer then: no. Only odp's machine files (`state\log.csv` on the work PC, `_pipeline\state.json` / `STATUS_D326.html` in the mirror) existed, and `WORK.md` was still empty. Then he added «і оновлюй статуси на борді».

**Why:** the home Claude and Artem at home must know what came over and what the current version is, without digging through files. The board is where Artem follows the shots.

**How to apply:**
- After every push or cleanup, add a `### W-NNN · YYYY-MM-DD HH:MM · OPEN|DONE · тема` entry at the top of «Записи» in `<mirror>\_pipeline\agents\WORK.md`. Write it in Ukrainian with relative paths and cover:
  - what was pushed;
  - which project version is current;
  - what was removed;
  - what is expected from home.
- Before pushing, read `HOME.md` and reply there with «Re: H-NNN».
- Whenever a take goes into AE, a new .aep version is made, or a step is paused, update `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\GEN_AI\LOKACJA_SKLEP\TESTY\ARTEM\_tools\production_shots.json`. Back it up first and write it via a .py file. The fields to set:
  - step `"state": "ae"` (✓ in AE), `"wait"` or `"todo"`;
  - shot `status`;
  - the `ae` path. Shot-level `ae` is ALWAYS the path string `"<aep> · _MASTER\<comp>"`; the board JS calls `.split` on it. On 2026-12-09 I set `ae: true` and the whole board broke. The "in AE" flag goes only into the step's `state`. Write Windows paths in `r"..."` strings: a plain string turned `\v`, `\20` and `\14` into control characters.
- Also after every new snippet / version for a shot (step `gen` = the newest gen node, status says what's wrong with the previous one). Artem reminded again 2026-12-09 «оновляй статуси на борді, не забудь» — do it in the same step as the snippet, without being asked.

Related: [[onedrive-mirror-pipeline]], [[orka-katalog-naming]].
- 2026-12-14 «на борді прибирай неактуальні сніпети, теж це пропустив мабуть після компакту»: every new snippet gets a step (gen, state todo) and every superseded / failed one gets state done (in AE = ae) in production_shots.json, the same turn — the board folds by these states. Writing that file on X: is blocked for me: write a small python updater (backup + MD5 inside) to D:\Biedr\_tmp and give Artem the one-line `uv run --quiet python -X utf8 -I <script>`.
