---
name: ai-video-edit
description: "Use when changing something inside existing live-action footage with AI (Seedance edit video: product swap, swapping an actor, a face that keeps the plate actor, SUPER CENA tags, several people by colour roto): choosing the route in Orkan Flow or Magnific Modify video, and bringing the take back over the plate in After Effects."
---

# AI video edit: routes for changing shot footage (revised 2026-12-31)

Plate 25 fps → 24 fps source clip frame for frame → Seedance edit in Flow → take conformed to 25 fps in AE = 1:1 over the plate.

**Production shots (Biedronka 2027): the mechanics are in the cards, not here.** Source clip, snippet, prompt skeleton, refs: `D:\Biedr\_tools\cards\shot_gen.md`. Take import, matte, AE, renders: `D:\Biedr\_tools\cards\shot_tech.md`. Placing nodes: skill `orkan-flow`. This file only helps to choose a route; read the one section you need. Old text, tests and dates: `references/archive-2026-12.md` (history, do not read it for a task).

## Which route

| Change | Route |
|---|---|
| Product on a shelf, same pack shape; one person | plain edit pass (`shot_gen.md`) |
| Face keeps the plate actor | 4C2 mannequin |
| Held pack of another shape | 4C |
| One small zone of a good take | 4D, or a second edit pass on the finalized take |
| Readable shelf prices → SUPER CENA | 4E |
| Several people at once, clean roto exists | 4F |
| Motion must change (head turn) | plate as a REFERENCE video, only after edit failed (`shot_gen.md`, Passes) |
| New camera angle | 4G, a new generation, not an edit |

Seedance edit is faithful to the source: it keeps silhouettes, rough paste-ins and motion. Magnific only when Artem asks or Flow is not available.

## 4B. Magnific Modify video (alternative)

- Ask Artem which board. Upload: `creations_request_upload` → PUT the file → `creations_finalize_upload`, one file per call, into the board's project folder.
- `video-modify` node with `data.model: "video-modify-seedance2.5"` (not `slug`), `data.resolution: "1080p"`; source → `video`, refs → `references`, result → a `list` (video, accumulate) on its right. Mentions `@[<nodeId>:<label>:<port>]` with ids as returned, never from memory.
- `spaces_run` only on Artem's word for that node, 1 take. Download the `type: original` file and check the frame count.

## 4C. Held pack with a different silhouette

Edit keeps the source outline in the hand, whatever the prompt says. Order to try:
1. Two passes: pass 1 = opaque matte light-grey prop of the new shape, pass 2 = the product on the finalized pass 1.
2. Kling 4.0 (Magnific Modify video) on a crop of the hand zone + packshot reference: worked on B003C008. Crop and way back: 4D.

Failed, do not repeat: a rough paste-in of the new pack in the source; a bigger crop with Seedance; a shape-lock prompt; Seedance reference mode with the plate for a held object (it copies the plate).

## 4C2. Face keeps the plate actor: mannequin route

Prompts such as «replace the face completely» and face-crop passes change the hair and clothes, not the face. Two edit passes on the whole take:
1. **Mannequin:** source = the current take. The prompt turns the face, ears and neck into a smooth matte white 3D mannequin head without eyes, brows or skin texture, following the head's position, turns and timing. Everything else stays. Losing the hair is fine.
2. **Actor:** source = the FINALIZED mannequin take, never its draft. Refs: 3 face photos (front smile, 3/4 smile, 3/4). The prompt gives the mannequin head the actor's face and hair and keeps the head motion. If white or a bald head stayed in the last take, ban that one thing inside CHANGE.

In AE the result goes over the old take, the old take off.

## 4D. One zone of a take: `scripts/ai_region.py`

`uv run --quiet --script D:\Claude\skills\ai-video-edit\scripts\ai_region.py <cmd>` (never overwrites without `--force`):
- `diff ORIG AI -o diff.mp4 --region x0 y0 x1 y1`: heatmap of what the AI changed; blue on an object that should have changed = the source was kept. An even 1-6 % everywhere is only a colour shift.
- `crop SRC --box x0 y0 x1 y1 -o crop.mp4`: 16:9 box upscaled, plus `crop.json` with the AE scale and position. The hand must stay inside the box on every frame. Crop the take whose surroundings you keep.
- `uncrop CROP BASE --json crop.json -o out.mp4`: preview only. Final comp in AE: scale and position from `crop.json`, feathered mask, 25 fps.

## 4E. Readable shelf prices → SUPER CENA

Order to try: `shot_gen.md`, section «SUPER CENA tags». Full mask pipeline and scripts: `references/supercena-price-tags.md`.

## 4F. Several people in one pass: colour roto

Only with a clean roto; not the default.
- Source: the plate with one flat colour per person (hair included) and per area whose content changes; the rest stays plate.
- Prompt: the colours are labels only, never clothes colours, no tint may remain; tie each person to their image, outfit item by item. Say things positively («both hands free, hip bare»: «NO bag» still gave a bag). Small coloured things: «exactly as in image N».
- The AI fills the pillarbox bars, so the take needs the X scale against the plate (`take_in.py` measures it).
- Colour table and prompt template: `references/colour-roto-multi-person.md`.

## 4G. New camera angle

- Edit stays near the original angle. Use `reference` mode, `duration "5"`, 16:9: Video 1 = action and timing only, plus 3-4 stills from the plate (person, product, place, bars cropped). Describe the new set-up concretely: height, place, direction, lens, move.
- Lock left and right: work out from the plate on which side the shelf is and which hand takes the product, and write both. Facing the camera, the person's left is frame right. A mirrored take shows reversed pack text.
- Still on the old angle: make a new-angle still first and give it as Image 1.
- Camera inside a fridge or shelf: packs are printed on one side, so we see their backs; say so.

## Lessons that hold for every pass

- Refs for products and people: `shot_gen.md` (Products, People).
- Privacy filter: Flow recovers from the real-person refusal by itself and it can take a few Generate presses (Artem's); still refused = report it, no asset conversion.
- Full-AI shot without a plate, stutter check: `uv run --quiet --script D:\Biedr\_tools\take_stutter_check.py <take>` (edit takes: `take_in.py` runs it).
- The exact spot the hand reaches must hold a block of the new product.
- Rigid packs: «stays rigid to the last frame», with no bend or size change.
- A take that is good except for one detail: a second edit pass on the finalized take, not a new one from the plate.
- Flow pads the source to whole seconds: use the first N frames.
- BytePlus smoothness repair only for full-AI shots and through Bartek: it breaks the 1:1 mapping.

## Test projects (not production)

`X:\BiedronkaAITest_231450\vfx\shots\ai_video_edit\`: ask Artem which project to use and check that it is the open one. Working comps `BAZA_<clip>_<change>`, demos `DEMO_<clip>_<change>`; only our own tests. Nothing goes into `offline\`. Details: the archive.
