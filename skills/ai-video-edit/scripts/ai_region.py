# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "opencv-python-headless"]
# ///
"""ai_region.py - targeted fixes for AI video edits (Seedance edit etc.).

Commands
  diff    ORIG AI -o out.mp4 [--region x0 y0 x1 y1] [--scale 0.5]
          Side-by-side review clip (original | AI | change heatmap), a per-frame
          CSV of change scores, an accumulated heat PNG and a suggested crop box.
  crop    SRC --box x0 y0 x1 y1 -o crop.mp4 [--size 1920x1080] [--pad 0]
          Cuts a zone out of the clip, grows it to 16:9, upscales it for the model.
          Writes crop.json next to it (box, source size, fps, AE scale/position).
  uncrop  CROP BASE -o out.mp4 (--json crop.json | --box x0 y0 x1 y1) [--feather 40]
          Scales a (generated) crop back and composites it over BASE through a
          feathered box matte. Quick preview; the final comp is done in AE.

Frame counts and fps are kept as they are (Seedance: 24 fps, N = s*24+1 frames).
Never overwrites an existing output unless --force is given.
ffmpeg: env FFMPEG, else Orkan-x Flow media-tools, else PATH.
"""
import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

FLOW_TOOLS = Path(os.environ.get("LOCALAPPDATA", "")) / "Programs/orkan-x-flow/resources/media-tools"


def find_tool(name):
    env = os.environ.get(name.upper())
    if env and Path(env).exists():
        return env
    cand = FLOW_TOOLS / f"{name}.exe"
    if cand.exists():
        return str(cand)
    found = shutil.which(name)
    if found:
        return found
    sys.exit(f"{name} not found (set env {name.upper()})")


FFMPEG = find_tool("ffmpeg")
FFPROBE = find_tool("ffprobe")


def probe(path):
    out = subprocess.run(
        [FFPROBE, "-v", "error", "-select_streams", "v:0", "-count_frames",
         "-show_entries", "stream=width,height,r_frame_rate,nb_read_frames",
         "-of", "json", str(path)],
        capture_output=True, text=True, check=True).stdout
    s = json.loads(out)["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return {"w": int(s["width"]), "h": int(s["height"]),
            "fps_str": s["r_frame_rate"], "fps": float(num) / float(den),
            "frames": int(s.get("nb_read_frames") or 0)}


def reader(path, w, h):
    """Yields RGB uint8 frames scaled to w x h."""
    p = subprocess.Popen(
        [FFMPEG, "-v", "error", "-i", str(path), "-vf", f"scale={w}:{h}:flags=area",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        stdout=subprocess.PIPE)
    size = w * h * 3
    try:
        while True:
            buf = p.stdout.read(size)
            if len(buf) < size:
                break
            yield np.frombuffer(buf, np.uint8).reshape(h, w, 3)
    finally:
        p.stdout.close()
        p.wait()


def writer(path, w, h, fps_str, crf=14):
    return subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{w}x{h}", "-r", fps_str, "-i", "-",
         "-c:v", "libx264", "-preset", "slow", "-crf", str(crf),
         "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(path)],
        stdin=subprocess.PIPE)


def check_out(path, force):
    path = Path(path)
    if path.exists() and not force:
        sys.exit(f"Output exists, not overwriting: {path} (use --force)")
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def spans(flags, min_len=3, gap=2):
    """Frame spans where flags is True, small gaps merged, short runs dropped."""
    out, start, last = [], None, None
    for i, f in enumerate(flags):
        if f:
            if start is None:
                start = i
            elif i - last > gap + 1:
                out.append((start, last))
                start = i
            last = i
    if start is not None:
        out.append((start, last))
    return [(a, b) for a, b in out if b - a + 1 >= min_len]


# ---------------------------------------------------------------- diff
def cmd_diff(a):
    pa, pb = probe(a.orig), probe(a.ai)
    if (pa["w"], pa["h"]) != (pb["w"], pb["h"]):
        print(f"Note: sizes differ {pa['w']}x{pa['h']} vs {pb['w']}x{pb['h']}, AI is scaled to the original")
    if pa["frames"] != pb["frames"]:
        print(f"Note: frame counts differ: orig {pa['frames']}, AI {pb['frames']} - compared up to the shorter")
    W, H = pa["w"], pa["h"]
    w, h = int(W * a.scale) // 2 * 2, int(H * a.scale) // 2 * 2
    k = w / W
    region = None
    if a.region:
        x0, y0, x1, y1 = a.region
        region = (int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k))

    out = check_out(a.output, a.force)
    stem = out.with_suffix("")
    enc = writer(out, w * 3, h, pa["fps_str"], crf=18)
    heat_acc = np.zeros((h, w), np.float32)
    rows = []
    font = cv2.FONT_HERSHEY_SIMPLEX
    for i, (fa, fb) in enumerate(zip(reader(a.orig, w, h), reader(a.ai, w, h))):
        ga = cv2.GaussianBlur(fa.astype(np.float32), (0, 0), a.blur)
        gb = cv2.GaussianBlur(fb.astype(np.float32), (0, 0), a.blur)
        d = np.abs(ga - gb).mean(axis=2) / 255.0          # 0..1
        heat_acc = np.maximum(heat_acc, d)
        overall = float(d.mean())
        reg = float(d[region[1]:region[3], region[0]:region[2]].mean()) if region else None
        rows.append((i, i / pa["fps"], overall, reg))

        vis = np.clip(d / a.gain, 0, 1)
        cm = cv2.applyColorMap((vis * 255).astype(np.uint8), cv2.COLORMAP_JET)[:, :, ::-1]
        over = (fb.astype(np.float32) * 0.45 + cm.astype(np.float32) * 0.55).astype(np.uint8)
        panels = [fa.copy(), fb.copy(), over]
        labels = ["ORIGINAL", "AI", "CHANGE"]
        for p, lab in zip(panels, labels):
            if region:
                cv2.rectangle(p, region[:2], region[2:], (255, 255, 0), 1)
            cv2.putText(p, f"{lab}  f{i:03d}", (8, 20), font, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
        txt = f"all {overall*100:.1f}" + (f"  zone {reg*100:.1f}" if reg is not None else "")
        cv2.putText(panels[2], txt, (8, h - 10), font, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
        enc.stdin.write(np.hstack(panels).tobytes())
    enc.stdin.close()
    enc.wait()

    with open(f"{stem}.csv", "w", newline="") as f:
        cw = csv.writer(f)
        cw.writerow(["frame", "sec", "change_all", "change_zone"])
        for r in rows:
            cw.writerow([r[0], f"{r[1]:.3f}", f"{r[2]*100:.2f}", "" if r[3] is None else f"{r[3]*100:.2f}"])

    # accumulated heat + suggested crop box (full-res coordinates)
    hm = np.clip(heat_acc / a.gain, 0, 1)
    hm_img = cv2.applyColorMap((hm * 255).astype(np.uint8), cv2.COLORMAP_JET)
    mask = (heat_acc > a.thresh).astype(np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    ys, xs = np.nonzero(mask)
    if len(xs):
        bx = [int(xs.min() / k), int(ys.min() / k), int(xs.max() / k), int(ys.max() / k)]
        cv2.rectangle(hm_img, (xs.min(), ys.min()), (xs.max(), ys.max()), (255, 255, 255), 1)
        print(f"Changed area (max heat > {a.thresh}): box {bx[0]} {bx[1]} {bx[2]} {bx[3]}")
    if region:
        cv2.rectangle(hm_img, region[:2], region[2:], (0, 255, 255), 1)
    cv2.imwrite(f"{stem}_heat.png", hm_img)

    key = 3 if region else 2
    vals = np.array([r[key] for r in rows])
    thr = a.span_thresh / 100 if a.span_thresh else float(vals.mean() + vals.std())
    sp = spans(vals > thr)
    print(f"Frames: {len(rows)}  mean {'zone' if region else 'all'} change {vals.mean()*100:.2f}  peak f{int(vals.argmax())} {vals.max()*100:.2f}")
    print(f"Spans above {thr*100:.2f} ({'zone' if region else 'all'}):")
    for s0, s1 in sp:
        print(f"  f{s0:03d}-f{s1:03d}  {s0/pa['fps']:.2f}-{(s1+1)/pa['fps']:.2f} s")
    print(f"Wrote {out}\n      {stem}.csv\n      {stem}_heat.png")


# ---------------------------------------------------------------- crop
def fit_box(x0, y0, x1, y1, W, H, aspect, pad):
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    bw, bh = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if bw / bh < aspect:
        bw = bh * aspect
    else:
        bh = bw / aspect
    if bw > W or bh > H:
        s = min(W / bw, H / bh)
        bw, bh = bw * s, bh * s
    bw, bh = int(round(bw / 2)) * 2, int(round(bh / 2)) * 2
    x = int(round(min(max(cx - bw / 2, 0), W - bw)))
    y = int(round(min(max(cy - bh / 2, 0), H - bh)))
    return x, y, bw, bh


def cmd_crop(a):
    p = probe(a.src)
    ow, oh = map(int, a.size.lower().split("x"))
    x, y, bw, bh = fit_box(*a.box, p["w"], p["h"], ow / oh, a.pad)
    out = check_out(a.output, a.force)
    vf = f"crop={bw}:{bh}:{x}:{y},scale={ow}:{oh}:flags=lanczos"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", str(a.src), "-vf", vf, "-an",
                    "-c:v", "libx264", "-preset", "slow", "-crf", str(a.crf),
                    "-pix_fmt", "yuv420p", "-r", p["fps_str"], str(out)], check=True)
    q = probe(out)
    info = {
        "source": str(Path(a.src).resolve()), "source_size": [p["w"], p["h"]],
        "box": [x, y, x + bw, y + bh], "box_wh": [bw, bh], "crop_size": [ow, oh],
        "fps": p["fps_str"], "frames_src": p["frames"], "frames_crop": q["frames"],
        "upscale": round(ow / bw, 4),
        "ae": {"scale_percent": round(bw / ow * 100, 4),
               "position": [x + bw / 2, y + bh / 2]},
    }
    with open(out.with_suffix(".json"), "w") as f:
        json.dump(info, f, indent=1)
    print(f"Box {x} {y} {x+bw} {y+bh} ({bw}x{bh}) -> {ow}x{oh}, x{ow/bw:.2f}")
    print(f"Frames {p['frames']} -> {q['frames']} at {p['fps_str']}")
    print(f"AE: put the crop layer in a {p['w']}x{p['h']} comp, scale {bw/ow*100:.3f}%, position {x+bw/2} {y+bh/2}")
    print(f"Wrote {out}\n      {out.with_suffix('.json')}")


# ---------------------------------------------------------------- uncrop
def cmd_uncrop(a):
    if a.json:
        info = json.load(open(a.json))
        x0, y0, x1, y1 = info["box"]
    elif a.box:
        x0, y0, x1, y1 = a.box
    else:
        sys.exit("Give --json or --box")
    pb, pc = probe(a.base), probe(a.crop)
    if pb["frames"] != pc["frames"]:
        print(f"Note: frame counts differ: base {pb['frames']}, crop {pc['frames']}")
    W, H = pb["w"], pb["h"]
    bw, bh = x1 - x0, y1 - y0
    m = np.zeros((bh, bw), np.float32)
    f = max(1, a.feather)
    m[f:bh - f, f:bw - f] = 1.0
    m = cv2.GaussianBlur(m, (0, 0), f / 2.5)[:, :, None]
    out = check_out(a.output, a.force)
    enc = writer(out, W, H, pb["fps_str"], crf=a.crf)
    n = 0
    for fb, fc in zip(reader(a.base, W, H), reader(a.crop, bw, bh)):
        o = fb.copy()
        patch = o[y0:y1, x0:x1].astype(np.float32)
        o[y0:y1, x0:x1] = (fc.astype(np.float32) * m + patch * (1 - m)).astype(np.uint8)
        if a.outline:
            cv2.rectangle(o, (x0, y0), (x1 - 1, y1 - 1), (255, 255, 0), 1)
        enc.stdin.write(o.tobytes())
        n += 1
    enc.stdin.close()
    enc.wait()
    print(f"Composited {n} frames, box {x0} {y0} {x1} {y1}, feather {f}px")
    print(f"Wrote {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("diff", help="original vs AI change heatmap")
    d.add_argument("orig")
    d.add_argument("ai")
    d.add_argument("-o", "--output", required=True)
    d.add_argument("--region", type=int, nargs=4, metavar=("X0", "Y0", "X1", "Y1"))
    d.add_argument("--scale", type=float, default=0.5, help="analysis/preview scale (default 0.5)")
    d.add_argument("--blur", type=float, default=2.0, help="blur sigma before diff, hides grain")
    d.add_argument("--gain", type=float, default=0.25, help="diff value shown as full red")
    d.add_argument("--thresh", type=float, default=0.12, help="heat level for the suggested box")
    d.add_argument("--span-thresh", type=float, default=0.0, help="score in %% for spans (0 = mean + 1 std)")
    d.add_argument("--force", action="store_true")
    d.set_defaults(fn=cmd_diff)

    c = sub.add_parser("crop", help="cut and upscale a zone")
    c.add_argument("src")
    c.add_argument("--box", type=int, nargs=4, required=True, metavar=("X0", "Y0", "X1", "Y1"))
    c.add_argument("-o", "--output", required=True)
    c.add_argument("--size", default="1920x1080")
    c.add_argument("--pad", type=int, default=0, help="grow the box by N px on every side first")
    c.add_argument("--crf", type=int, default=12)
    c.add_argument("--force", action="store_true")
    c.set_defaults(fn=cmd_crop)

    u = sub.add_parser("uncrop", help="composite a crop back over the base")
    u.add_argument("crop")
    u.add_argument("base")
    u.add_argument("-o", "--output", required=True)
    u.add_argument("--json")
    u.add_argument("--box", type=int, nargs=4, metavar=("X0", "Y0", "X1", "Y1"))
    u.add_argument("--feather", type=int, default=40)
    u.add_argument("--crf", type=int, default=14)
    u.add_argument("--outline", action="store_true", help="draw the box for review")
    u.add_argument("--force", action="store_true")
    u.set_defaults(fn=cmd_uncrop)

    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
