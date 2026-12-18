import sys, json
sys.path.insert(0, r"D:\Biedr\_tools")
import board_lock, board_config, flow_clip
from pathlib import Path
SN = Path(r"D:\Biedr\_tools\snippets")
out = SN / "MOJA_MA_GROCERIES_groc0090_supercena_v7.json"
assert not out.exists()
SRC = r"X:\BiedronkaMojaMaWiecej2027_233050\vfx\shots\PRODUCTION\MOJA_MA_GROCERIES\groc0090\source"
p = ("EDIT Video 1, one change only: on every plain ochre card on the shelf rails, print the SUPER CENA! logo of Image 1. Everything else, including the colour, brightness, size and position of every card, the woman, the jars, the camera, the light and every movement, stays exactly as in Video 1.\n\n"
 "REFERENCES\n"
 "Video 1 = the shot: a supermarket aisle with jams, honey and tea. The camera rushes in along the aisle, then follows a smiling young woman with long dark-brown hair in a cream sweater who pushes a red shopping cart full of groceries; she reaches into the shelving on the right, takes a jar of strawberry jam and turns towards the camera holding it, the camera moves close to the shelf. Along the front edge of every shelf rail there are price tags in dark holders; their faces are plain, dull ochre cards with nothing printed on them yet.\n"
 "Image 1 = the SUPER CENA shelf tag: the words SUPER CENA! in two lines inside an open rounded frame line in the middle of a wide ochre card, a thin barcode strip along the right edge. Use it only for what is printed on the card.\n"
 "Image 2 = a crop of the end of Video 1 with two of the cards already printed: this is exactly how every printed tag must look, the same dull ochre card, soft dark SUPER CENA! lettering about half of the card width, as soft as the shot.\n\n"
 "THE TAGS\nEvery plain ochre card on every rail, near and far, and every card that enters the frame later, gets the same soft SUPER CENA! lettering in the middle, in dark letters inside the thin dull-red rounded frame line, following the card's perspective, focus and motion blur in every frame. The lettering does not need to be sharp or fully readable: soft letters that only look like SUPER CENA! are enough. The card itself keeps exactly its colour, brightness, size and shape from Video 1: only the print is added.\n\n"
 "KEEP EXACTLY AS VIDEO 1: the colour, brightness and size of every ochre card, the dark holders and rails, the woman (face, hair, cream sweater, hands, every movement and expression), the jar of strawberry jam in her hand, every product and pack on the shelves with all its labels and text, the red cart and everything in it, the other shoppers, the aisle, ceiling, lights and floor, the black bars at the left and right edges, the camera move, framing, focus, motion blur, and the exact colours, white balance and grade of the whole frame.\n\n"
 "AVOID: brighter, more yellow, more saturated or glowing cards, any change of card colour, digits, prices or numbers on any card, letters filling the card from edge to edge, cards left blank, extra tags where there were none, changing any product or pack label, a different woman, a sharper or cleaner look than Video 1. No scene cuts throughout, one continuous shot.")
nodes = [
 {"type": "ref", "name": "G90C7_src_fill", "path": SRC + r"\groc0090_out4K_24fps_f013_97fr_cenafill_v1.mp4"},
 {"type": "ref", "name": "G90C7_tag_ochre", "path": SRC + r"\ref\groc0090_supercena_tag_plate_ochre.png"},
 {"type": "ref", "name": "G90C7_still_supercena", "path": SRC + r"\ref\groc0090_orig_labels_crop_f084_supercena_c.png"},
]
refs = [{"name": "G90C7_src_fill", "port": "source-video"}, "G90C7_tag_ochre", "G90C7_still_supercena"]
base = {"referenceTaskType": "edit", "generateAudio": False, "videoOutputFormat": "mov", "batchCount": 1}
nodes += [
 {"type": "gen", "name": "MG090_cena_v7_draft", "preset": "seedance-2-5-reference", "params": {**base, "resolution": "480p", "draft": True}, "refs": refs, "prompt": p},
 {"type": "gen", "name": "MG090_cena_4k_v7", "preset": "seedance-2-5-reference", "params": {**base, "resolution": "4k", "draft": False}, "refs": refs, "prompt": p},
]
snip = {"title": "MOJA MA GROCERIES · groc0090 SUPER CENA v7: pre-filled source (label mask from the v1 draft), Seedance only prints the logo",
 "label": "MG090 super cena v7", "shot": "MOJA_MA_GROCERIES_r069", "page": "video edit", "doc": board_config.load()["doc"],
 "note": "Artem 12-17: v1 draft found every label well -> use it. Label mask = v1 draft vs source (bright yellow + brighter, per frame, 480p -> 4K smoothed, dilated 4 px, feather 3). Source groc0090_out4K_24fps_f013_97fr_cenafill_v1.mp4 = the same 97 fr 4K 24 fps source with every label face filled flat muted ochre (RGB 115,67,12 x local brightness of the label, digits gone, grain). That file is also the compo fallback (flat fill rule 12-16). v7 asks Seedance only to print soft SUPER CENA on the cards. Draft 480p first, then MG090_cena_4k_v7 with the same prompt. Take frame k = _out frame 13+k, edit = take 37-84. Tools: D:\\Biedr\\_tmp\\groc0090_cena\\mask\\v1mask.py, fill4kb.py.",
 "nodes": nodes}
r = flow_clip.build(snip); print("build ok", len(r["nodes"]), len(r["edges"]))
with board_lock.locked(who="groc0090"):
    board_lock.write_json_atomic(out, snip)
with board_lock.update_shot("MOJA_MA_GROCERIES_r069") as s:
    st = s["steps"]
    v6 = [x for x in st if x.get("gen") == "MG090_cena_v6_draft"][0]
    st.insert(st.index(v6) + 1, {"label": "SUPER CENA v7", "gen": "MG090_cena_v7_draft", "state": "todo", "note": "pre-filled source from the v1 label mask (source\\groc0090_out4K_24fps_f013_97fr_cenafill_v1.mp4, also the compo fallback); Seedance only prints SUPER CENA; then MG090_cena_4k_v7 (snippet MOJA_MA_GROCERIES_groc0090_supercena_v7)"})
print(out)
