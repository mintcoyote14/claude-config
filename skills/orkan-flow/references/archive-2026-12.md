# Archive: the orkan-flow skill as it was on 2026-12-30 (old pages, version history)

Read ONLY for a question about the older board pages (/work, /nodes, /board, /edit), old Flow versions or how a rule came to be. Paths and documents named here may be out of date.


Orkan-x Flow is the studio's desktop node app for AI generation (Seedream, Seedance, Nano Banana, GPT Image, Ideogram, FLUX via Magnific). Since Flow 0.1.25 it has a **CLI for agents** (`orkan-x-flow-cli.exe`, no MCP server): Claude writes nodes as a *snippet* and places it straight on the open canvas (`_tools\flow_cli.py put`, or Artem's «▸ Put in Flow» on the board). No clipboard any more. Artem presses Generate in Flow; Flow's job records on disk feed the **Flow board** (`localhost:8766/`, the review page since 2026-12-24), where he looks at takes, stars them and writes comments for Claude.

Division of work (Artem's rule): **he gives the request, Claude writes the prompt and picks the model/parameters, he picks the generations.** Talk to him in Ukrainian («ти»), spot names as-is (WIECEJ DAIRY, MOJA MA FROZEN…).

## Where things are

| What | Path |
|---|---|
| Tools folder | **`D:\Biedr\_tools`** (Artem's working copy since 2026-12-14: org policy denies Claude any edit/overwrite on X:, so code, `snippets\` and `production_shots.json` live on D:; board started with `uv run --quiet --script D:\Biedr\_tools\flow_board.py`; `%LOCALAPPDATA%\orkan-flow-board\settings.json` has `snippets_dir` / `shots_file` on D:). Since 2026-12-15 the board lives only on D: (the X: copy `X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\GEN_AI\LOKACJA_SKLEP\TESTY\ARTEM\_tools` is retired and deleted by Artem; its old `_backup` is in `D:\Biedr\_tools\_backup_x_tools`); the preview launcher `D:\Biedr\.claude\launch.json` (`flow-board`) starts the D: copy |
| Snippets (Claude's nodes) | `_tools\snippets\*.json` — one file per round, e.g. `WIECEJ_DAIRY_packshots_v3.json` |
| Board state (picks, notes, targets) | `X:\BiedronkaMojaMaWiecej2027_233050\production\PROJEKT_ORKAN\GRUDZIEN\ARTEM\_flow_board.json` |
| Ask-Claude request | same folder, `_claude_request.json` |
| Flow document we paste into | **`X:\BiedronkaMojaMaWiecej2027_233050\production\PROJEKT_ORKAN\GRUDZIEN\AP_003.ofl` since 2026-12-17 11:22** (Artem's new doc after `AP_002.ofl` got stuck with "Save failed / EBUSY rename" from 09:53: some process held a handle on it, not the board; `AP_002.ofl` = 12-14 evening .. 12-17 09:53, `AP_001.ofl` = everything before). It is the `"doc"` in `%LOCALAPPDATA%\orkan-flow-board\settings.json`; new snippet scripts take it from there (`board_config.load()["doc"]`), never copy it from an old snippet (gzip JSON, format orkan-flow v10 since the Flow 0.1.19 build of 2026-12-07 — v10 is only a version bump over v9, Flow opens v8/v9 as is; v9 (0.1.18) added a "trash" page) |
| Flow job records | `%APPDATA%\orkan-flow\jobs\<id>\job.v3.json` (Flow 0.1.25+; results only in the `TEMP` folder beside the `.ofl`) or old `job.json` + `output-N.*` (0.1.24 and earlier). Read-only; our tools read both through `flow_check.job_record` |
| Flow CLI bridge | `_tools\flow_cli.py` (status / put / prompt / count / tidy / cost / find / undo / look / state; never generates, never saves: Artem presses Generate on the board). Details: `references/flow-cli.md` |
| Flow app | `%LOCALAPPDATA%\Programs\orkan-x-flow` (`resources\app.asar` = source, for lookup only) |
| Workflow doc (UA) | `TESTY\ARTEM\ORKAN_FLOW_robota_z_Claude.md`; packshot plan `TESTY\ARTEM\PACKSHOTY_WIECEJ_plan.md` |
| ORKA Katalog (Artur) | shortcut `X:\BiedronkaMojaMaWiecej2027_233050\ORKA_Katalog.lnk`, docs `vfx\assets\PRODUKTY\PROGRAM\v03\CZYTAJ.txt` |

**Never:** edit an `.ofl` (Flow may have it open — read only), read the central Flow config/credentials (`X:\3d_storage\orkan-flow\config`), call model providers directly (that bypasses Flow's accounting). Drive X: is the company server — no overwrites, no deletes except files you just created, MD5 after copies.

## The loop

1. **Request** from Artem (e.g. "5 packshots for WIECEJ FISH").
2. **Gather**: the spot's latest render/AE edit (price-card slots, locations), product pack photos (`vfx\assets\PRODUKTY\WIZKI_PNG_PSD`, client packshots `client\20261125_PACKSHOTY`, frames from the edit), style refs (`X:\BiedronkaAITest_231450\production\packshots\NA_CC` — client-approved packshot look). Look at the images (contact sheets) before writing.
3. **Write a snippet** `_tools\snippets\<NAME>_vN.json` (format in `references/snippet-and-presets.md`), validate it (all ref files exist, `flow_clip.build` runs).
4. **Place it**: `py -I _tools\flow_cli.py status`; if the snippet's document and page are in front, `py -I _tools\flow_cli.py put <snippet>`. If not, do not ask him to switch just for that: the board shows the set with «▸ Put in Flow» and a takes count, he places it when he is on that page. Each version is a new row under the page, refs in a group, the version label on a sticky note. Nothing is saved and nothing is generated by you.
5. Artem presses Generate in Flow or «▶ Generate» on the board (his click only). Takes appear on the board live (`localhost:8766/`). He presses **★** (copies the take into genai with the ORKA name), writes **comments** on a take or on the whole node set, then **📨 Send to Claude**. «⇶ Tidy Flow page» lines the takes up on the canvas; «💾 Save» saves the document (his click only).
6. Claude's watcher wakes → read the new notes + look at the takes → write the next version → mark the request done with one reply per note → re-arm the watcher.

**Versioning rule:** if the latest version's nodes have **not been generated yet** (no job with that `_gen_vN` sourceName in the jobs folder), add the new fixes into **that same snippet** — don't make a new file per note. Start vN+1 only after vN was generated. Put only the shots that change into the new version.

## Running the board

- In the D:\Biedr project: `preview_start` with name `flow-board` (`.claude\launch.json`) ONLY in the session that runs the board (the main one). Every other session (branches) attaches with `preview_start` name **`flow-board-view`** (attach-only config, url http://localhost:8766, no command): the board then shows under Servers in that session's sidebar (Artem 2026-12-17).
- Elsewhere: add the same launch config (`uv run --quiet --script <tools>\flow_board.py`, port 8766) or run it in the background with Bash. **Never** run `flow_board.py` in the foreground or with extra args — it is a server and blocks.
- After editing `flow_board.py` or `flow_clip.py` restart the server; `flow_board.html` changes need only F5.
- **Flow 0.1.21 (2026-12-15):** 4K jobs get a priority queue and longer generation/download timeouts (0.1.20 and earlier failed 4K with "4K submission timed out", so 12-15 DAIRY/FISH 4K went to Magnific). Audio is off by default; a native Draft 480p mode for Seedance 2.5; resumable downloads; sticky-note node kind (flow_check reports it as info only). Snippets still set `generateAudio: false` and `draft` explicitly. 4K now waits at BytePlus ("Queued at BytePlus" / "Waiting for BytePlus capacity", per-job Priority 0-9, submission window up to 72 h). Results (drafts too) must be downloaded within 24 h, so Flow stays open until takes land; Finalize refuses a too-old draft. A lost submission can be linked to a BytePlus task ID instead of resubmitting. Edit sources: exact frame count and true 24 fps are verified; source + guide videos share one duration limit.
- **Flow 0.1.25 (2026-12-23), read `references/flow-cli.md`:** Seedance 2.6 and 2.6 Flash presets (`seedance-2-6-…`, `seedance-2-6-flash-…`; no Draft, 2.6 has no 480p; our default stays 2.5 with Draft). Job records moved to `job.v3.json`, results live only in `TEMP` beside the `.ofl` (no `output-N` in the job folder). Flow edit conforms the source clip to 24 fps itself. A CLI for agents: `_tools\flow_cli.py put <snippet>` places a snippet on the active page without the clipboard and without Ctrl+S; `flow_cli.py prompt <gen> --file …` rewrites the prompt and parameters **of the generator already on the canvas** (the «same generator, new prompt» fix that pasting could not do). The installer also ships Bartek's own agent skill, named `orkan-flow` like this one: **never copy it into `~\.claude\skills\orkan-flow`** (that folder is this skill); its rules are folded into `references/flow-cli.md`. Flow has no MCP server.
- **Flow 0.1.26 (2026-12-29):** the CLI creates pages and edits pages that are not shown, so `flow_cli.py put` puts a snippet on the page named in it (`--create-page` adds a missing one) without moving Artem's view; give every snippet its `page`. Takes are now named «<generator> Gen N». Prompt length is a warning, not a block. Do not clean `%APPDATA%\orkan-flow\jobs`. Bartek's skill 1.1.0 is folded into `references/flow-cli.md`; still never copy it over this one.
- **Flow 0.1.27 (2026-12-30, Bartek; on this PC from the day Artem installs it, check `--version`):** the CLI sets a finalize node's `resolution` (1080p / 4k) and `videoOutputFormat` (mp4 / mov), so the board's «⬆ Finalize» is one click to 4K MOV again (`flow_cli.py finalize` asks `models --kind finalize-draft` and falls back to the 0.1.26 behaviour when Flow lists no controls). New `export` command copies a node's original media to a path and RELINKS the node to that copy: we do not use it for genai copies (the board's ★ / Save path stays). The CLI waits up to 500 ms before answering `editor_busy`. BytePlus reference registration that got stuck (jobs hanging 30 min in `prepared`) is fixed on the server. Bartek's skill is 1.2.1: read, never copied over ours.
- **Flow format self-check** (`_tools\flow_check.py`): Flow's files are not a stable API (Bartek, the Flow dev, keeps them stable "if he can"). The check reads Flow's paste schema from app.asar (`orkan-flow-selection` v1, strict key list, node kinds/ports our snippets use), the job state enum, recent `job.json` (version 2 + the fields the board reads), the .ofl (orkan-flow v9 since Flow 0.1.18, pages + viewport) and `library.json` (v3, providerAssetId/referenceName/status). The board runs it every 2 min and shows a banner at the bottom of both boards when something differs (red = paste/board will break, yellow = looks different). After a Flow update, or when Artem says the banner is red: `py -I <tools>\flow_check.py`, then adapt `flow_clip.py` / `flow_board.py` and update the expected values at the top of `flow_check.py`. Since 2026-12-24 it accepts job versions 2 and 3 and goes red when Flow's code knows a job record file name the board does not read.

Board features (for answering Artem's questions): second header row with **Flow page tabs** (from each job's `pageId` + page names read from the saved .ofl), **product chips** (shot name without Pnn and the sklep/dom/video words, e.g. "FISH · pstrag"; video generations are separate "▶" products) and **version tabs Latest/All/v1…** ("Latest" = newest version per product); rows per generator node, ←→ takes / ↑↓ shots / P pick-unpick / N note / H hide / Esc, lightbox with prompt+refs, ★ toggles (unpick deletes the board's own genai copy, no dialog), "★ also: V01 · v3 ✕" shows/removes picks of the same shot in other versions, 💬 Notes panel (● not sent / ⏳ sent / ✓ Claude did it + reply), ✎ on a row overrides the genai target name. The browser's own `confirm()` is blocked in the Claude browser pane — the board uses in-page dialogs.

## «📨 Ask Claude» watcher

Keep one watcher running in the background while Artem works on the board:

```
py -I "<tools>\wait_request.py"          # run_in_background; exits when a request arrives, prints REQUEST + NOTE lines
```

When it fires:

```
py -I "<tools>\claude_status.py" working "reading notes"
... read notes, look at the takes (the output paths in the job record), write/update the snippet ...
py -I "<tools>\claude_status.py" done "v4 nodes ready (Claude nodes)" --reply <jobId:i> "v4: what changed" [--reply ...]
```

then start `wait_request.py` again. `claude_status.py keep --reply …` adds replies without touching status. Reply to every note you handle (`--reply <key>`, keys can be `job:i`, `snip:<snippet file>`, `gen:<snippet file>|<gen>`). On the video-edit board (`localhost:8766/edit`) comments are sent per snippet as one batch ("📨 Send to Claude" under the snippet; request field `snippets`) — answer each batch with ONE new version of that snippet; while you are working batches wait in the request's `queue` and the board server sends them after your `done` — so only ever change the request file through `claude_status.py` (it keeps `queue` / `held`). The watcher lives only as long as the session; in a new session start it when Artem says «запусти вотчер борду».

## Review page (`localhost:8766/` = `/flow`, since 2026-12-24): Artem's main page now

Artem 12-24: «переходимо на новий борд». `_tools\flow_review.html`, same server, same state files and APIs as the older pages, so picks, notes and the Ask-Claude watcher work unchanged.

- **Left:** spots and shots (search; sort «my order» with drag, shared with `/work`, or «by name»), under them the gallery of the chosen shot: takes grouped by generator, newest generator first. A star on every tile picks it. Video tiles carry the real resolution: DRAFT / 720p / 1080p / 4K. «▣ Open Flow page» = generators on Flow's open page that belong to no shot on the board.
- **Middle:** one take large, strip of the same generator's takes. ← → stay inside the generator, ↑ ↓ walk the gallery, P = star, C = copy image.
- **Right:** the node (state, «▸ Put in Flow» or takes count when it is already on the canvas, prompt), then the comment thread of the shot with the state of each comment (not sent / queued / sent / done + your reply) and the composer («on this take» / «on the whole node set»).
- **Header:** what Flow has in front, «💾 Save», «⇶ Tidy Flow page».
- What this means for you: reply to every comment (`claude_status.py … --reply <key>`), because the reply is shown under the comment; keys are unchanged (`job:i`, `snip:<file>`, `gen:<file>|<gen>`). Do not tell Artem how to use the page.
- A shot shows up only when its snippets carry `shot` = an id from `production_shots.json`; a set without it lands in «Open Flow page».
- Older pages stay as they were: `/work` (cards, clipboard Copy), `/nodes`, `/board`, `/flow-cards`.

## Nodes page (`localhost:8766/nodes`, since 2026-12-07): the previous main page

From 2026-12-08 to 12-24 the root `/` opened this page (Artem: the board kept opening without the shots panel); the old main board (takes, picks, notes) is at `/board`. Only one server may run: if the preview lands on another port (8768…), something else holds 8766 — find it (`Get-NetTCPConnection -LocalPort 8766`), check it is `flow_board.py`, stop it, start the preview again.

Artem: «будемо працювати на ній, вона поки найзручніша». `_tools\flow_nodes.html` (route in `flow_board.py`) = the same shots panel as `/work` (left, live step chain) + per shot only the snippet nodes: refs, generator nodes (preset + params + prompt), «Copy nodes to clipboard». No takes, comments or Ask Claude (those stay on `/work` and the main board). Same data: `production_shots.json` + `"shot"` key in snippets. It is also the page handed over to colleagues (setup guide made in the handover session). When Artem asks where things are, point him to `/nodes` first.

## Work board: production shots (`localhost:8766/work`, since 2026-12-07)

Artem's main page for real production. Left: his shots from `_tools\production_shots.json` (Claude keeps it: id `<KAMPANIA>_<KATEGORIA>_r<row>`, spot, row, clip, client note, actors, wizka, breakdown frame, work folder, AE, status) grouped by spot (`"current": ["WIECEJ DAIRY"]` in the json = the spot being worked on now, ticked by default; tick is browser-local). A shot shows ONLY snippets whose JSON has `"shot": "<shot id>"` — **every production snippet must carry that key**. Since 2026-12-07 (Artem) tests are hidden everywhere: `/work`, `/edit` (video edit nodes) and the main board's Claude nodes drawer list only snippets bound to a production shot; test snippet files stay on disk untouched. **Fold what is done (Artem 2026-12-11: «згортати вже зроблені сніпети і лишати на дошці ті, які треба зробити»):** on `/work` and `/` a shot shows as open cards only the snippets still to make; a snippet folds into the «✓ N done or parked snippets» list when all its gens are generated OR its gen has a step with state `done`/`ae` (a step with state `todo` keeps it open even if generated). So when a snippet is superseded or parked, set its step to `done` with a note; when a new one is the next to generate, give it a `todo` step. «Copy next snippet» copies the newest open one. **Status per shot (Artem: «щоб я на борді бачив статус»)**: each shot in the json has `"steps": [{label, gen?, state?, note?}]` = the chain of passes (person 1 → person 2 → product). `state` = `todo` | `wait` | `ae` | `done`; a step with `gen` and no `state` is read live from the Flow job (snippet ready → ⏳ generating → ✓ generated → AE). **Drafts get their own colours (Artem 2026-12-07):** a draft take is shown in purple («◐ draft 480p → finalize?»), finalizing in yellow, the finished final in cyan («✓ final → AE»), and AE in green. The take pills on `/work` and `/edit` use the same colours. `flow_board.py` reads `plan.settings.draft` and links a finalize job to its draft through `plan.context.draftTaskId` = the draft's `requestId`. The finalize node has its own name, so it is attached to the draft gen as `g.final`. The first unfinished step is highlighted in the sidebar and the shot header. Keep it current: when a take goes into AE set that step's `state: "ae"`, add the next step's `gen` when its snippet is written. Shots are named like their AE comp in `_MASTER` (`10_A003C028`, taken from the `ae` field after `_MASTER\`; `r<row>` until the comp exists) — tabs on `/edit` too. Files are not moved. When a new shot comes in, add it to `production_shots.json`; update its `status` as the work moves (pass 1 → pass 2 → in AE → DONE). Routes: `/work`, `/api/shots`; `/refmedia?path=…&w=640` gives bigger thumbnails.

**/work layout (2026-12-17):** spot order, shot order and folded spots/shots are shared online in `D:\Biedr\_tools\work_layout.json` (`/api/shots` returns it as `layout`; POST `/api/layout` with `spots` / `shots` / `fold` lists). Artem drags spots and shots in the left list and folds them with ▾. MOJA MA GROCERIES is first by default. Branches never rewrite this file; it is Artem's order.

**Write queue + one board (Artem 2026-12-16: «зроби чергу, щоб не було конфліктів»).** Many sessions write the same board files. Every change to `production_shots.json`, a snippet JSON, `_flow_board.json` or `_claude_request.json` goes through `D:\Biedr\_tools\board_lock.py`: in Python `with board_lock.update_json(path) as data: ...` (read + modify + atomic write inside the queue) or `with board_lock.locked(): ...`; from the shell `py -I D:\Biedr\_tools\board_lock.py run -- <command>`; `board_lock.py status` shows who holds it. No direct Edit/Write of `production_shots.json` outside the lock. **One file per shot (2026-12-16):** shot records live in `D:\Biedr\_tools\shots\<shot id>.json`; a branch changes only its own shots with `with board_lock.update_shot("<shot id>") as s: ...` (per-shot lock); the board's `/api/shots` merges `production_shots.json` (about, current) with these files, so every branch works in its own part and the pages pick changes up within 30 s. Only ONE `flow_board.py` may run (single-instance lock; a second start exits): open the board with preview_start `{name: "flow-board-view"}` (shows it under Servers) or `{url: "http://localhost:8766/work"}`, never start `flow-board` by name while it is up.

## OneDrive mirror for home review (since 2026-12-07)

Takes, frames and renders still land on X: first. Since 2026-12-19 there is no separate sync session: each shot branch syncs its own project, only on Artem's «в дом» / «з дому», per `D:\Biedr\_tools\sync_protocol.md`. Do not push without his word. Instead, mention which category got new files. Never write into the mirror by hand. Never move files from X:.

Home edits made in the mirror go back to X: on sync and overwrite it (the old X: version is backed up in `D:\Biedr\_backup_onedrive`). So reload a file from X: before you build on it. Details: memory `onedrive-mirror-pipeline`.

## Picks → genai (ORKA Katalog naming)

★ copies the take to `vfx\shots\2027\<KAMPANIA>\<KATEGORIA>\<MIESIAC>\genai\<KAMPANIA>_<KATEGORIA>_<MIESIAC name>_<PRODUKT>_Vnn.png` (e.g. `WIECEJ_DAIRY_STYCZEN_MLEKO_V01.png`), versions continue from the highest in the folder, never overwrite, MD5-checked. The target comes from the **generator node name**, so name gen nodes `<KATEGORIA>_Pnn_<produkt>_gen[_vN]` (e.g. `FISH_P03_losos_rodzinna_porcja_gen_v2` → WIECEJ / FISH / 01_STYCZEN / LOSOS_RODZINNA_PORCJA). Default month: 01_STYCZEN. Short-name form of the same scheme (no `Pnn`, no `_gen`, 2026-12-01): `references/snippet-and-presets.md`. Production shot work does not use this scheme: there the names come from `snippet_new.py` (`<P>_<what>_vN`, `D:\Biedr\_tools\cards\shot_gen.md`). Shots without a category in the name (tests) go to the picks folder. Don't write Artur's catalog CSV — his program picks up new genai files by itself. Other people's files in genai (e.g. Artur's `SER_V01…V23`) are not ours: don't touch them.

## Prompts

Write prompts for the chosen model in its own format (load `nano-banana-prompting`, `gpt-image-prompting`, `seedance-prompting` as needed). Refs are wired to the generator's `references` port in order — refer to them in the prompt as "image 1, image 2…" in that order. For packshots follow `references/packshot-rules-2027.md` (life situation, pack on the left out of the overlays, hand works on the food, no pouring, no steam, flat packs → top shot…).

Product sheets (refs for a product swap in live-action shots): always include a frame of a hand holding the product on a plain white background (Artem 2026-12-09) — it gives the real scale. Match the hand to the shot (a child's hand if a child holds it). Seedance edit keeps the outline of the object in the source: when the new pack is smaller or another shape than the one held in the plate, say in the prompt how much smaller it is than the source object and that it must not take its outline.

## References

- `references/snippet-and-presets.md` — snippet JSON format, presets and their parameters, clipboard/paste facts learned from Flow's code.
- `references/flow-cli.md` — Flow 0.1.25 CLI: what `flow_cli.py` does, the raw commands, the rules (no generation without Artem's word), job v3 facts, upgrade blocker.
- `references/packshot-rules-2027.md` — Biedronka 2027 packshot rules and Artem's accumulated notes.


# snippet-and-presets.md before 2026-12-31 (full old text)


## Snippet spec (`_tools\snippets\<NAME>_vN.json`, UTF-8)

```json
{
 "title": "WIECEJ FISH · 5 packshots v1",          // card title on the board
 "page": "packshots",                                // Flow page the nodes go to (placement), by page name
 "label": "WIECEJ FISH v1",                          // Flow group name around the refs column; also the v-badge
 "note": "what this round changes / why",            // card text + group annotation (≤500 chars)
 "doc": "X:\\BiedronkaMojaMaWiecej2027_233050\\production\\PROJEKT_ORKAN\\GRUDZIEN\\AP_001.ofl",
 "nodes": [
  {"type": "ref", "name": "F1_pack_krewetki", "path": "X:\\...\\pack.png"},
  {"type": "gen", "name": "FISH_P01_krewetki_gen", "preset": "nano-banana-2-1",
   "params": {"resolution": "2K", "aspectRatio": "16:9", "thinkingLevel": "medium", "batchCount": 3},
   "refs": ["F1_pack_krewetki", {"name": "F1_first", "port": "first-frame"}],
   "prompt": "..."}
 ]
}
```

- **Prompt as a text node — tried 2026-12-01, not used:** pasting a text node only adds a new node set, it cannot update an existing generator, so Artem keeps working with full snippets (new version = new column). Support stays in `flow_clip` but don't use it unless he asks. Details: Flow text node = `data.kind "text"`, output port `text` → generator input `prompt` (the generator then uses the text node as its prompt prefix). In a snippet: `"prompt_node": true` on a gen puts its prompt into a text node `<gen>_prompt` wired to Prompt (gen's own text left empty); a prompt-only fix is a snippet with just `{"type": "text", "name": "...", "text": "..."}` (optional `"for": "<gen name in the same snippet>"`), Artem wires it to the existing generator's Prompt and clears the generator's own text.
- **Since Flow 0.1.25 (2026-12-24):** a prompt-only fix no longer needs a text node or a new column: `py -I _tools\flow_cli.py prompt <gen name> --file p.txt [--param k=v]` rewrites the prompt and parameters of the generator already on the canvas (one Ctrl+Z). And `flow_cli.py put <snippet.json>` places a whole snippet on the active page without the clipboard. See `flow-cli.md`.
- Node **names must be unique on the Flow page**. Prefix refs per round (`D3_…`, `F1_…`) so a new version can be pasted next to the old ones; dedupe a ref used by several gens inside one snippet.
- **Keep node names SHORT so Flow shows the version** (Artem, 2026-12-01; the node header cuts at ~20 chars): gen `<CAT>_<produkt>_vN` (e.g. `FV_pomidory_v5`, `FISH_dorsz_v9`, `DAIRY_skyr_v8`), no `Pnn`, no `_gen`; F&V = `FV` (alias of FRUITS_AND_VEGGIES, also `CHARC` = CHARCUTERIE, see `CAT_ALIASES` in flow_board.py); short ref prefixes (`P5_wizka`, `D9_grade`…); group `label` like `F&V pomidory v5`; short `title`; `note` = one short line (it becomes the group annotation, e.g. "closer, more blur, refs: wizka + grade"); ref names ≤ ~14 chars (`P5_wizka`, `P5_stand`, `P5_grade`, `P5_kolor`). Shorten everything that shows in Flow. The board strips the trailing `_vN` for the shot name, so the genai product is `POMIDORY`, `DORSZ`…
- Gen names drive the genai pick name: `<KATEGORIA>_Pnn_<produkt>_gen[_vN]` (or `<KAMPANIA>_<KATEGORIA>_…`). `_gen` / `_gen_vN` is stripped for the shot; `Pnn` is dropped from the product.
- `refs` order = image 1, 2, 3… in the prompt. Default port `references`; video presets also take `first-frame` / `last-frame` (`-image` mode), `source-video` (`-extend` / edit). Reference mode with a video (fallback when edit cannot change the motion, Artem 2026-12-21): the clip is the FIRST ref on the default port (= Video 1), params `referenceTaskType` `reference` + `duration` (string, seconds of the clip) + `aspectRatio`; scaffold: `snippet_new.py … --kind video --src <clip> --src-as-ref`. It re-renders the whole frame, so check the take against the plate.
- **Wiring to nodes already in Flow (`existing` / `reuse_nodes`) was tried 2026-12-09 and reverted** at Artem's request (the board was more stable before). Snippets always carry their own ref nodes; backup of that code: `_tools\_backup\flow_clip_2026-12-09_post-reuse.py`, `flow_board_2026-12-09_post-reuse.py`.
- Write JSON with the Write tool (bash heredocs mangle backslashes).
- Validate before telling Artem:
  ```
  cd <tools> && py -I -c "import json,sys,pathlib; sys.path.insert(0,'.'); import flow_clip; s=json.load(open('snippets/X.json',encoding='utf-8-sig')); print([n['path'] for n in s['nodes'] if n['type']=='ref' and not pathlib.Path(n['path']).is_file()]); b=flow_clip.build(s,group=s.get('label')); print(len(b['nodes']),len(b['edges']))"
  ```
- **Since 2026-12-24 nodes go to the canvas through `flow_cli.py put` (rows layout, see `flow-cli.md`), not through the clipboard.** The clipboard facts below describe the retired paste path (`/work` still has Copy as a fallback).
- `flow_clip.py put <spec>` also puts a snippet on the clipboard directly, but prefer the board's *Copy to clipboard* (it also computes the free column). Artem tends to overwrite the clipboard — copy right before Ctrl+V.

## Presets (Flow 0.1.x, `generator-catalog` in app.asar)

Image, via Magnific (`batchCount` + controls):

| preset | refs | controls (default) |
|---|---|---|
| `nano-banana-2-1` | 14 | resolution 1K/2K/4K (1K) · aspectRatio auto,1:1,2:3,3:2,3:4,4:3,4:5,5:4,9:16,16:9,21:9,1:4,4:1,1:8,8:1 (1:1) · thinkingLevel minimal/medium/high · googleSearch bool |
| `gpt-image-2-5` | 16 | resolution 1k/2k/4k · aspectRatio auto… · quality low/medium/high/xhigh/max · variant flare/sunburst · outputFormat png/jpeg/webp · background auto/opaque/transparent · moderation auto/low |
| `ideogram-4-5` | 5 | aspectRatio · quality very_low/low/medium/high · magicPrompt auto/on/off · seed |
| `flux-2-pro` | 4 | width/height 256–1440 · seed · promptUpsampling |

Image, BytePlus: `seedream-5-5`, `seedream-5-0-pro|flash|lite` — imageSize auto_2K (lite) / auto_1.5K, aspectRatio auto, outputFormat png, layerDecomposition (pro, 5.5); 10 refs (lite 14).

Video, BytePlus Seedance: `seedance-2-5-{text,image,reference,extend}`, `seedance-2-5-flash-…`, `seedance-2-0[-fast|-mini]-…`.
- **Flow 0.1.25 adds `seedance-2-6-{text,image,reference,extend}`** (720p/1080p/4k, no 480p, **no `draft` control**, refs 30 img / 10 vid) **and `seedance-2-6-flash-{…}`** (480p/720p/1080p, no draft, refs 10/5). 2.5 base keeps `draft` (default true in Flow) and 480p–4k; 2.5 flash 480p/720p. Our default stays 2.5 with Draft until Artem says otherwise. Every `-reference` preset in edit mode (`referenceTaskType: "edit"`, port `source-video`) has duration `-1`, aspectRatio `adaptive`, `videoOutputFormat` default `mov`, and a new control `marginFill` blur/smear (default smear). `seedream-5-5` imageSize also takes `custom` + `customImageSize` `WIDTHxHEIGHT`. The live truth for any preset: `orkan-x-flow-cli.exe models --json` (Flow open).
- duration: string "4"…max ("-1" = auto); **minimum 4 s** (2.0 max 15, 2.5 max 30). Trim in AE (e.g. packshot 62 frames = 2.48 s).
- resolution 480p/720p/1080p/4k (base models; flash/fast/mini only 480p/720p) · aspectRatio (not for 2.5 `-image`/`-extend`: adaptive) · generateAudio (default true — set false for packshots) · draft (2.5 base) · videoOutputFormat mp4 (2.5).
- 2.5 reference mode: up to 30 images / 10 videos (flash 10/5); 2.0: 9/3.

Defaults for **all stills since 2026-12-14 evening** (Artem took back that morning's switch to GPT Image: «давай вернемося на банану, він реалістичніше робить»; confirmed 12-19): `nano-banana-2-1`, 2K, 16:9 (crops 1:1), thinkingLevel medium, batchCount 3; finals 4K + high. Keep its magenta drift in check in the prompt. `gpt-image-2-5` only when Artem asks: `{"resolution": "2k" (final/4K plates: "4k"), "aspectRatio": "16:9" (crops "1:1"), "quality": "high", "variant": "sunburst", "outputFormat": "png", "batchCount": 3}`, prompt in the GPT brief form (Edit the input photo / References / Change / Keep unchanged / Look). `snippet_new.py --kind still` writes the default (`D:\Biedr\_tools\cards\shot_gen.md`). Video (Seedance) nodes: **batchCount 1** for the first round (Artem, 2026-12-01), more only on request.

**Draft → finalize (Seedance 2.5, Flow 0.1.19, Artem 2026-12-07).** A gen node with `"draft": true` must be `"resolution": "480p"` (Flow refuses otherwise), and it works in edit mode too. The take comes out as a draft video (854×480, tag `draft`). If it works, Artem clicks «Add finalization node» on that draft. The `finalize-draft` node (input handle `draft`, exactly one draft video) re-renders the same BytePlus task (`draft_task` id) at 1080p or 4k. A snippet can't carry the finalize node, because it needs the generated draft. Use drafts when Artem asks for them (first used on `WF_A008C024_grzegorz_v1`). Chained passes and AE always use the **final**, never the draft. Whether the final matches the draft frame for frame is not checked yet; check it on the first pair.

## Paste / group facts (from Flow's code)

- Clipboard text = JSON `{"format":"orkan-flow-selection","version":1,sourcePath,documentId,pageId,nodes,edges,groups,assets,generationJobs}`. Ref image nodes: `kind` image, preset `seedream-5-0-lite`, `parameters {batchCount:1}`, `assetId` → external asset with absolute path + ffprobe `mediaMetadata`.
- Paste keeps the snippet's absolute positions (+40 px per repeated paste). The board reads the saved `.ofl` (read-only) and puts the new snippet `COLUMN_GAP` (200 px since 2026-12-10, Artem asked: 600 was too far) right of the right-most node of the snippet's page, top-aligned. **Give every snippet `"page": "<Flow page name>"`** (e.g. `"packshots"`, `"dairy"`, `"video edit"`): without it the board uses the page that was active at Flow's last save, and if Artem switched pages since, the nodes land far off-screen (happened 2026-12-01). The board only sees the **saved** file: nodes deleted or moved since Flow's last save still count, so tell Artem to press Ctrl+S in Flow before Copy (Flow does not autosave often). Its own last copy counts only if it is newer than Flow's last save and for the same page; re-copying the same snippet reuses its place (fix 2026-12-01: unpasted copies used to push every next paste ~900 px further right, nodes ended up far off-screen). Artem keeps versions as columns.
- **Groups may contain only image/video nodes, and each member must carry `data.groupId`** — a group with generator nodes is rejected ("Groups may contain only their own image, video or library nodes"). So the version group wraps the refs column only. Group position = members' top-left − (24, 86).
- **Since Flow 0.1.16 (2026-12-03) people need no assets:** Flow recovers from the BytePlus privacy rejection itself (built-in Seedance cache), so snippets just carry local files. **Flow 0.1.19 (2026-12-07) removed the `asset` node kind** (kinds: text, image, video, generate-image, generate-video, finalize-draft) and conforms video edit inputs itself (<4 s → frame hold, other aspect → padding, transcode above BytePlus limits, fps → 24 losslessly). `flow_clip.py` ignores `"asset"` keys and builds image/video nodes from `path`; `flow_check.py` checks the node-kind list. History before that:
- **Assets (BytePlus library):** any local input showing a real person (video or photo) fails with `Input{Video,Image}SensitiveContentDetected.PrivacyInformation`. Artem converts such nodes to assets himself; Claude only reads `%APPDATA%\orkan-flow\asset-library\<account>\library.json` (`referenceName`, `providerAssetId`, `status` Ready). Asset node = `data.kind: "asset"` + `data.libraryRef`, edge `sourceHandle: "asset"`. Snippet: add `"asset": "<referenceName|providerAssetId>"` to a `ref` node → `flow_clip` uses the Ready asset, else the local `path` (first time Artem converts by hand); `{"type": "asset"}` without path requires it. Full video-edit workflow: skill `ai-video-edit`.
- Job record (`jobs\<id>\job.json`): `sourceName` (= gen node name), `state` (succeeded / failed / canceled / submission_unknown = Magnific 502), `plan.payload` (prompt + params), `outputs[].path` / `tempPath` (doc's `TEMP` folder), `inputs`, `documentPath`.
- **Flow 0.1.25:** new jobs write `jobs\<id>\job.v3.json` only (same fields the board reads; outputs live only in the doc's `TEMP` folder, no `output-N` in the job folder). Read records through `flow_check.job_record(dir)`, never by a fixed file name.

## Board API (localhost:8766), if you need it from code

GET `/api/data` (jobs, state, targets, katalog, claude request) · `/api/snippets` · `/thumb?job=&i=` · `/media?job=&i=` · POST `/api/pick {job,i}` · `/api/unpick {job,i,path,delete}` · `/api/note {job,i,text}` · `/api/hide` · `/api/target {shot,campaign,category,month,product}` · `/api/copy_snippet {file}` · `/api/ask_claude` · `/api/settings {picks_dir}`.
