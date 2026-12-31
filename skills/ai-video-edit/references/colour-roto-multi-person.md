# Colour-roto split by colour (Jędrzej's setup, char0150) — hand-over for the main session / skill update
Written 2026-12-18 by the char0150 branch. Use it to extend the existing note `colour-roto-source-jedrzej` and the `ai-video-edit` skill. It is an OPTION for individual shots (several people in one pass + clean roto), not a default rule.

## 1. The colour split (what Jędrzej did in char0150)
One flat colour per thing that must be replaced, filled into the source video; the prompt says which colour = who. Source = the plate with the roto fills (people and the fridge wall filled, everything else untouched: cart, floor, shelves on the right, background shoppers stay as the plate).

| colour | what | notes |
|---|---|---|
| PURPLE | father pushing the cart | |
| GREEN | mother | |
| RED | son | (in the plate he wears a red top; mask colour is a label only) |
| BLUE | daughter | |
| YELLOW | the whole wall of glass-door fridges on the left | one fill for the area whose CONTENT is replaced (cold cuts) |

Rules that held in the prompt:
- Colours are LABELS ONLY, never clothes colours: the prompt states it in REFERENCES. The take must not keep any mask tint.
- Several mask colours coincide with the target clothes (green shirt, purple cardigan, blue-grey top), which is why the prompt says explicitly "labels, not clothes colours". Jędrzej's reason for choosing these colours is not documented.
- One colour per person, plus one for each non-person area to replace. Anything not filled stays as the plate.
- Fill what must change completely (the whole body incl. hair): more cover = better likeness transfer, fewer plate emotions survive (Jędrzej's own observation).
- Roto quality: Roto Brush layers per person (corka / mama / tata) + colour-fill proxies in `source\char0150_proxy\char0150_kolor_JS_v00N.mp4` (v003 = last). Same geometry as the plate (incl. its black pillarbox bars, 297 px each side).

## 2. References and numbering
Order of refs = `image 1..N` in the prompt: 1 fridge/shelf ref (cold-cuts photo), 2 daughter, 3 son, 4 father, 5 mother. Colour source video = `Video 1`.
- Actor refs are sheets (face + full body). `Ola_PATELSKA_v2.png` is a 45° rotated sheet and still worked; an upright crop would be safer.
- Keep the actor lines in the prompt tied to the ref ("the man from image 4: face, hair, ...") and add the outfit explicitly.

> Section 3 is the old format (WHAT STAYS / STYLE / AVOID) and has rolled-up sleeves: an example of tying colours to people, not a text to copy. Use the generic template below it.

## 3. The prompt (verbatim, v1 as sent to Flow; one fix vs. Jędrzej: glasses "exactly as in image 2")
Preset `seedance-2-5-reference` (edit mode, source-video = colour roto). Snippet: `D:\Biedr\_tools\snippets\WIECEJ_CHARCUTERIE_char0150_v1.json`.

```
EDIT Video 1. This is a Biedronka supermarket. Keep the camera move, framing, lens and timing of Video 1 exactly; every person walks and moves exactly as in Video 1.

If Video 1 has colour masks, they are only labels for who is who, never colours of clothes: PURPLE = the father pushing the cart, GREEN = the mother, RED = the son, BLUE = the daughter, YELLOW = the wall of glass-door fridges on the left. The content under each mask is replaced completely; no mask colour or tint may remain.

1) THE FRIDGES (left wall): from the first frame to the last, every shelf from top to bottom is full of cold cuts exactly like image 1: Kraina Wędlin sliced ham, sausage, salami and smoked pork packs with the blue badge logo, in cardboard trays, rows of sausages on the lowest shelf. The same products on the same shelves in every frame, no morphing. Same fridge structure, glass doors, handles, reflections and perspective as in Video 1, "Zamknij lodówkę" stickers on the doors. No milk, no dairy, no white bottles or cartons at any moment.

2) THE FATHER = the man from image 4: his face, curly dark-brown hair, short beard with grey, small earring; green linen button-down shirt over a light-grey T-shirt, sleeves rolled up, wide blue jeans, white sneakers. He pushes the red cart and walks exactly like the father in Video 1, smiling, not at the camera.

3) THE MOTHER = the woman from image 5: her face, long straight blonde hair; purple knitted cardigan buttoned over a white T-shirt, wide pale-yellow pleated trousers, brown-and-white sneakers. NO bag, no handbag, no strap. She walks and gestures exactly like the mother in Video 1, smiling, not at the camera.

4) THE SON = the boy from image 3: his face, light-blond hair with a fringe, about 5 years old; plain cream sweatshirt with a simple red apple print (apple only, no characters), light-blue jeans, pale sneakers. He walks next to the cart exactly like the son in Video 1.

5) THE DAUGHTER = the girl from image 2: her face, long straight dark-blonde hair, her glasses exactly as in image 2, about 8 years old; blue-white-grey striped long-sleeve top, dark-blue jeans. She walks and turns exactly like the daughter in Video 1.

WHAT STAYS EXACTLY THE SAME: the red cart and the groceries in it, the aisle floor and ceiling, the shelves on the right, the shoppers in the background, the store lights and colour grade of Video 1.

STYLE: warm palette, motivated soft light, soft contrast, natural film grain, real footage from the same shoot, not a render.

AVOID: any store logos or signs of other supermarket chains (no Lidl, no other brand names), any brand logos except Kraina Wędlin on the packs, a bag or handbag on the mother, milk or dairy in the fridges, fridge contents changing, any mask colour left in the frame, clothes coloured like the masks, prices or text on shelf labels, garbled text, morphing faces, extra limbs or fingers.

No scene cuts throughout, one continuous shot.
```

### Generic template (slots in CAPS; current prompt format since 2026-12-23, at most 300 words)
```
EDIT Video 1: change the colour-masked people and areas to the ones below. Modify only the masked regions; leave everything else in Video 1 unchanged.

REFERENCES
Video 1 = the sole editing master: it defines the place, the action, the framing, the camera movement and the timing. Its flat colours are labels for who is who, not colours of clothes.
Image K = WHO (only the person, not the background).

CHANGE
COLOUR1 becomes WHO1 from Image K: OUTFIT item by item, long sleeves; what the hands hold.
COLOURn becomes AREA: what it contains in every frame, the same products on the same shelves.
Each new person takes over every appearance, movement, occlusion and exit of the masked one, with the same timing, path and speed. Every mask is replaced completely, in natural colours.

FRAMING
(the block from shot_gen.md, unchanged)

KEEP AS IN VIDEO 1
UNMASKED THINGS one by one, the light, colour and grain, every movement at the same speed, one continuous shot.
```

## 4. What worked / what to watch (v1 result, 4K take CHARC_0150_4k_v1)
- All four persons transferred with the right faces/outfits from the refs; fridges fully cold cuts, no dairy; no mask colour left anywhere (checked frames 50/72/93).
- Despite "NO bag, no handbag, no strap" the mother carries a woven bag on the hip (frame 72): a negative in the person line is not enough; either say "both hands free, her left hip bare" or run a short edit pass on that take.
- Daughter's glasses: the prompt said "pink", the ref has red-brown frames: always say "exactly as in image N" instead of a colour.
- The AI also fills the plate's black pillarbox bars (take is full 16:9): geometry vs plate needs an X-scale (+1 % here, was +2.2 %/+3.8 % on the old take). Say in the prompt if the bars must be kept.
- The take is ~4-6 levels brighter than the previous one: Artem grades it in AE.
- Source files of this setup: refs in `...\char0150\source\ref\`, colour roto in `...\char0150\source\char0150_proxy\`, our cut of it `char0150_kolor_src4K_24fps_f015_97fr.mp4` (cut done the standard way).

## 5. Suggested skill/memory changes (main session decides)
- `colour-roto-source-jedrzej`: add the colour table pattern above, the "labels not clothes colours" rule + AVOID line, and the bag caveat; mark it as an option for selected multi-person shots.
- `ai-video-edit`: add a short "colour roto variant" section pointing to the generic template; refs numbering = image order; fixed-text-colour (e.g. glasses) rule.
