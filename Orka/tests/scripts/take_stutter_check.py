# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "opencv-python-headless"]
# ///
"""Local QC for AI video takes: duplicate frames and motion stutter.

Detection only, never touches the take. Same idea as BytePlus AI MediaKit
"Video Smoothness Enhancement" (periodic stutter + duplicate frames), run locally.

Usage:
  uv run --quiet --script take_stutter_check.py TAKE [--ref SOURCE] [--out DIR]
  Needs uv (https://docs.astral.sh/uv/) and ffmpeg/ffprobe on PATH or in C:\\Program Files\\FFmpeg\\bin.

  TAKE    the AI take (mov/mp4, any fps).
  --ref   optional source video with the same frame count (Seedance edit source,
          24 fps N frames). Then the take's motion is compared frame by frame with
          the source, so motion that is already in the plate is not flagged.
  --out   folder for <take>_stutter.csv and <take>_stutter.png (default: %TEMP%\\take_stutter).

Per frame pair it measures the mean absolute difference (MAD, 0-255) and the
median optical-flow magnitude (px at 480 px width). Flags:
  DUP     frame identical to the previous one (MAD < --dup).
  FREEZE  motion drops below --freeze x the local median while the scene moves.
  JUMP    motion above --jump x the local median (catch-up after a freeze, skipped phase).
  STUTTER a FREEZE followed by a JUMP within 2 frames (the classic Seedance hitch).
With --ref the ratios are computed on take motion / source motion instead.
Frame numbers are 0-based (AE style): "frame 7" = the 8th frame, compared with frame 6.
Exit code: 0 clean, 1 issues found, 2 error.
"""
import argparse
import csv
import os
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

W = 480


def find_tool(name):
    for p in (shutil.which(name), rf"C:\Program Files\FFmpeg\bin\{name}.exe"):
        if p and os.path.exists(p):
            return p
    sys.exit(f"{name} not found")


def probe(path):
    out = subprocess.run(
        [find_tool("ffprobe"), "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True).stdout.strip().split(",")
    w, h = int(out[0]), int(out[1])
    num, den = out[2].split("/")
    return w, h, float(num) / float(den)


def frames(path):
    w, h, fps = probe(path)
    hh = int(round(h * W / w / 2)) * 2
    cmd = [find_tool("ffmpeg"), "-v", "error", "-i", str(path), "-map", "0:v:0",
           "-vf", f"scale={W}:{hh}:flags=area,format=gray", "-f", "rawvideo", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    size = W * hh
    out = []
    while True:
        buf = p.stdout.read(size)
        if len(buf) < size:
            break
        out.append(np.frombuffer(buf, np.uint8).reshape(hh, W))
    p.wait()
    return out, fps


def motion(fr):
    mad, flow = [], []
    for a, b in zip(fr[:-1], fr[1:]):
        mad.append(float(np.mean(cv2.absdiff(a, b))))
        f = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 3, 21, 3, 5, 1.1, 0)
        flow.append(float(np.median(np.linalg.norm(f, axis=2))))
    return np.array(mad), np.array(flow)


def local_median(x, k=9):
    h = k // 2
    pad = np.pad(x, h, mode="edge")
    return np.array([np.median(pad[i:i + k]) for i in range(len(x))])


def draw(path, series, flags, title):
    hgt, wid, m = 360, max(900, 8 * len(series[0][1])), 40
    img = np.full((hgt, wid, 3), 255, np.uint8)
    top = max(float(np.max(s)) for _, s, _ in series) or 1.0
    n = len(series[0][1])
    xs = lambda i: int(m + i * (wid - 2 * m) / max(1, n - 1))
    ys = lambda v: int(hgt - m - v / top * (hgt - 2 * m))
    for i, kind in flags:
        col = {"DUP": (0, 0, 255), "FREEZE": (0, 140, 255), "JUMP": (255, 0, 200), "STUTTER": (0, 0, 180)}[kind]
        cv2.line(img, (xs(i - 1), m), (xs(i - 1), hgt - m), col, 1)  # series index = frame - 1
    for name, s, col in series:
        pts = np.array([[xs(i), ys(v)] for i, v in enumerate(s)], np.int32)
        cv2.polylines(img, [pts], False, col, 2)
    cv2.putText(img, title, (m, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 1)
    cv2.imwrite(str(path), img)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("take")
    ap.add_argument("--ref")
    ap.add_argument("--out", default=os.path.join(os.environ.get("TEMP", "."), "take_stutter"))
    ap.add_argument("--dup", type=float, default=0.35, help="MAD below this = duplicate frame")
    ap.add_argument("--freeze", type=float, default=0.35)
    ap.add_argument("--jump", type=float, default=1.7)
    ap.add_argument("--min-motion", type=float, default=0.25, help="px; below this the scene counts as still")
    a = ap.parse_args()

    tk, fps = frames(a.take)
    if len(tk) < 3:
        print("too few frames"); return 2
    mad, flow = motion(tk)
    n = len(flow)
    print(f"take: {a.take}\n  {len(tk)} frames, {fps:g} fps")

    if a.ref:
        rf, rfps = frames(a.ref)
        rmad, rflow = motion(rf)
        if len(rf) != len(tk):
            print(f"  WARNING ref has {len(rf)} frames vs take {len(tk)}: comparing the first {min(len(rf), len(tk))}")
        k = min(len(rflow), n)
        mad, flow, rflow, rmad = mad[:k], flow[:k], rflow[:k], rmad[:k]
        n = k
        base = np.maximum(local_median(rflow), a.min_motion)
        ratio = flow / np.maximum(rflow, a.min_motion * 0.5)
        moving = rflow > a.min_motion
        dup_src = rmad < a.dup
    else:
        base = local_median(flow)
        ratio = flow / np.maximum(base, 1e-6)
        moving = base > a.min_motion
        dup_src = np.zeros(n, bool)

    flags = []
    for i in range(n):
        # exact copy, or near-copy while the neighbouring frames move (a slow tail is not a dup)
        if not dup_src[i] and (mad[i] < 0.08 or (mad[i] < a.dup and moving[i] and ratio[i] < 0.5)):
            flags.append((i + 1, "DUP"))
        elif moving[i] and ratio[i] < a.freeze:
            flags.append((i + 1, "FREEZE"))
        elif moving[i] and ratio[i] > a.jump:
            flags.append((i + 1, "JUMP"))
    kinds = dict(flags)
    stutters = []
    for f, kind in flags:
        # a hold (DUP/FREEZE) followed within 2 frames by a catch-up step (> 1.4x the usual motion)
        if kind in ("FREEZE", "DUP") and any(f + d - 1 < n and moving[f + d - 1] and ratio[f + d - 1] > 1.4 for d in (1, 2)):
            stutters.append(f)
    allflags = flags + [(f, "STUTTER") for f in stutters]

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    stem = Path(a.take).stem
    with open(out / f"{stem}_stutter.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["frame", "mad", "flow_px", "ref_flow_px" if a.ref else "local_median_px", "ratio", "flag"])
        for i in range(n):
            w.writerow([i + 1, f"{mad[i]:.3f}", f"{flow[i]:.3f}",
                        f"{(rflow[i] if a.ref else base[i]):.3f}", f"{ratio[i]:.2f}", kinds.get(i + 1, "")])
    series = [("take", flow, (200, 80, 0))]
    if a.ref:
        series.append(("ref", rflow, (120, 120, 120)))
    draw(out / f"{stem}_stutter.png", series, allflags,
         f"{stem}  blue=take flow" + ("  grey=source flow" if a.ref else "") + "  red=DUP orange=FREEZE pink=JUMP")

    tc = lambda f: f"{f} ({f / fps:.2f} s)"
    cnt = {k: sum(1 for _, x in allflags if x == k) for k in ("DUP", "FREEZE", "JUMP", "STUTTER")}
    print(f"  DUP {cnt['DUP']}  FREEZE {cnt['FREEZE']}  JUMP {cnt['JUMP']}  STUTTER {cnt['STUTTER']}")
    for f, kind in sorted(allflags):
        print(f"  frame {tc(f)}  {kind}  ratio {ratio[f - 1]:.2f}  mad {mad[f - 1]:.2f}")
    events = sorted({f for f, k in flags if k in ("DUP", "FREEZE", "JUMP")})
    if len(events) >= 3:
        gaps = np.diff(events)
        print(f"  event spacing (frames): {list(map(int, gaps))}" + ("  -> PERIODIC" if np.std(gaps) <= 2 else ""))
    print(f"  csv: {out / (stem + '_stutter.csv')}\n  png: {out / (stem + '_stutter.png')}")
    return 1 if (cnt["DUP"] or cnt["STUTTER"] or cnt["FREEZE"] + cnt["JUMP"] >= 2) else 0


if __name__ == "__main__":
    sys.exit(main())
