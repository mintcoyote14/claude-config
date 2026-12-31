---
name: feedback-no-generation-from-generation
description: Still fix = new prompt on the clean inputs with sizes in % of the frame; never a generated variant or a rough collage as input
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1fd0e57d-cf6a-4a30-b1e7-b571cef10323
  modified: 2026-12-31T09:19:54.519Z
---

Artem 2026-12-23 (froz0070 shrimp still): «не роби генерацію з генерації, поправ промпт». He picked variant 3 and asked to turn the pack; I had used that variant as Image 1 of the next version.

**Why:** he asked for the prompt to be fixed instead; (my reading) each generation on top of a generation loses quality in the label and the plate.

**How to apply:** for a still fix keep the original inputs (clean plate crop + pack photo) and describe the liked place, size and pose in words / % of the frame. Seedance chained passes on a FINALIZED take (mannequin route) are a separate, approved method. Related:, [[feedback-plansza-reuse-good-composition]].

**Also when he likes a take and asks for a local change (Artem 2026-12-31, KONSERWY v4-v6):** «ти запустив генерацію з генерації і воно пішло в мадженту, перепиши основний промпт». Edits of a take (v4 → v5 → v6) drifted to magenta. So «останній тейк хороший, але…» still means: rewrite the BASE prompt on the original refs, not an edit of the take. This overrides the exception in price_card_still.md.

**No collage refs either (merged, Artem 2026-12-22):**
For a plansza/packshot still where the pack size or place must change, do NOT build a rough collage (old bag painted out, new pack pasted) and feed it as the composition ref. Artem (2026-12-22, Cafe d'Or v4): «погано з цими рефами, не роби більше так. генеруй пакшот заново промптом, просто вкажи розмір».

**Why:** the collage gives smeared patches and artifacts; NB copies them; he wants a clean fresh generation.

**How to apply:** one pack ref + a full text prompt (scene, people, light) with the pack's size/position in % of the frame (x, y range, free strip below for legal); check each take against the red card zones. Related: [[feedback-price-card-fit-still-first]], [[price-card-base-kawa]].

**Failed take (Artem 2026-12-31):** «якщо вже не вийшов якийсь тейк, то гілки не поправляють його, а роблять наступний»: new version from the original refs; repairs only on a take he has picked (label patches, edges).
