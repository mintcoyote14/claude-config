# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "opencv-python-headless"]
# ///
"""Compare sharpness (variance of the Laplacian) of several takes against a reference (e.g. the plate).

Usage:
  uv run --quiet --script lapl_compare.py REF.mov TAKE1.mov [TAKE2.mov ...] [--frames 10,30,50,70,90] [--size 3840x2160]

Every frame is resized to --size (default 3840x2160, cubic) before measuring, so a 480p draft,
a finalized draft and a native 4K take are compared on the same grid. The Laplacian variance is
taken on the whole frame and on the centre crop (middle 50 %), averaged over the given frames,
and printed as an absolute value and as % of the reference. Higher = more fine detail.
Reads the files only; needs uv (OpenCV decodes mov/mp4, including HEVC).
"""
import argparse
import sys

import cv2
import numpy as np


def grab(path, idx):
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        sys.exit(f"cannot open {path}")
    out, i, want = {}, 0, set(idx)
    while want - out.keys():
        ok, f = cap.read()
        if not ok:
            break
        if i in want:
            out[i] = f
        i += 1
    missing = want - out.keys()
    if missing:
        print(f"  warning: {path} has no frame(s) {sorted(missing)}")
    return out


def measure(path, idx, w, h):
    full, centre = [], []
    for i, f in sorted(grab(path, idx).items()):
        g = cv2.cvtColor(cv2.resize(f, (w, h), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2GRAY)
        full.append(cv2.Laplacian(g, cv2.CV_64F).var())
        c = g[h // 4: h * 3 // 4, w // 4: w * 3 // 4]
        centre.append(cv2.Laplacian(c, cv2.CV_64F).var())
    return float(np.mean(full)), float(np.mean(centre))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ref")
    ap.add_argument("takes", nargs="+")
    ap.add_argument("--frames", default="10,30,50,70,90")
    ap.add_argument("--size", default="3840x2160")
    a = ap.parse_args()
    idx = [int(x) for x in a.frames.split(",")]
    w, h = (int(x) for x in a.size.lower().split("x"))
    base = measure(a.ref, idx, w, h)
    print(f"frames {idx}, measured at {w}x{h}")
    for p in [a.ref] + a.takes:
        f, c = base if p == a.ref else measure(p, idx, w, h)
        name = p.replace("\\", "/").split("/")[-1]
        print(f"{name:45s} full {f:9.1f} ({100 * f / base[0]:4.0f}%)   centre {c:9.1f} ({100 * c / base[1]:4.0f}%)")


if __name__ == "__main__":
    main()
