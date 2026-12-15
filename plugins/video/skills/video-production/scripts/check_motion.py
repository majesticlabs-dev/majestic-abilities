#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "opencv-python-headless"]
# ///
"""Measure anchored objects or horizontal surface detail in a local, single-shot clip."""

import argparse
import math
from pathlib import Path
import sys

import cv2 as cv
import numpy as np


def box(value):
    try:
        x, y, w, h = map(int, value.split(","))
        if min(x, y) >= 0 and min(w, h) > 0:
            return x, y, w, h
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("use X,Y,WIDTH,HEIGHT in pixels")


def frames(path, start, stop):
    if not path.is_file():
        raise ValueError(f"no local file at {path}")
    video = cv.VideoCapture(str(path.resolve()))
    try:
        if not video.isOpened():
            raise ValueError(f"cannot decode {path}")
        # Sequential decoding avoids approximate keyframe seeks.
        for i in range(stop):
            ok, image = video.read()
            if not ok:
                raise ValueError(f"decode ended at frame {i}, expected {stop} frames")
            if i >= start:
                yield i, cv.cvtColor(image, cv.COLOR_BGR2GRAY)
    finally:
        video.release()


def detail(strip, radius):
    # Suppress the broad light gradient. Evaluate fine detail in the interior.
    v = strip.astype(np.float32)
    return v[:, 2*radius:] + v[:, :-2*radius] - 2.0 * v[:, radius:-radius]


def offset(previous, current, region, search, bands, radius):
    x, y, w, h = region
    dx = search + (radius if bands else 0)
    dy = 0 if bands else search
    if x < dx or y < dy or x+w+dx > current.shape[1] or y+h+dy > current.shape[0]:
        raise ValueError(f"box {region} needs {dx}px horizontal and {dy}px vertical margin")
    area = np.s_[y-dy:y+h+dy, x-dx:x+w+dx]
    old, new = previous[area], current[area]
    if bands:
        old, new = detail(old, radius), detail(new, radius)
    template = old[dy:dy+h, search:search+w]
    if template.std() < 1.0:
        raise ValueError(f"box {region} has insufficient detail to measure")
    scores = cv.matchTemplate(new, template, cv.TM_CCOEFF_NORMED)
    _, score, _, (u, v) = cv.minMaxLoc(scores)
    return u - search, v - dy, score


def measure(a):
    bands = a.mode == "bands"
    boxes = list(a.box)
    if a.reference:
        boxes.append(a.reference)
    history = []
    previous = None
    for i, frame in frames(a.video, a.start, a.stop):
        if previous is not None:
            if previous.shape != frame.shape:
                raise ValueError(f"resolution changed at frame {i}")
            history.append([offset(previous, frame, b, a.search, bands, a.radius) for b in boxes])
        if previous is None or bands:
            previous = frame

    data = np.asarray(history)
    shifts, scores = data[:, :, :2], data[:, :, 2]
    uncertain = (scores < a.min_score) | (np.abs(shifts).max(axis=2) == a.search)
    if a.reference:
        shifts = shifts - shifts[:, -1:, :]
        uncertain |= uncertain[:, -1:]
    failed = False
    inconclusive = False
    for k, region in enumerate(a.box):
        valid = ~uncertain[:, k]
        n = int(valid.sum())
        prefix = f"{','.join(map(str,region))}  {n}/{len(valid)} reliable"
        if n < len(valid):
            inconclusive = True
            print(f"{prefix}, inspect frame {a.start+1+np.flatnonzero(~valid)[0]} "
                  "(weak match or hit search limit)")
        if not n:
            continue
        if bands:
            dx = shifts[:, k, 0]
            good = (dx > 0 if a.direction == "right" else dx < 0) & valid
            print(f"{prefix}, median dx {np.median(dx[valid]):g}px/frame, "
                  f"{good.sum()}/{n} {a.direction}, {((dx == 0) & valid).sum()} still")
            if good.sum() / n < a.minimum:
                failed = True
                print(f"  First unexpected pair ends at frame {a.start+1+np.flatnonzero(valid & ~good)[0]}")
        else:
            distance = np.linalg.norm(shifts[:, k, :], axis=1)
            worst = int(np.argmax(np.where(valid, distance, -1)))
            x, y = shifts[worst, k]
            print(f"{prefix}, peak {distance[worst]:.2f}px at frame {a.start+1+worst} "
                  f"(dx {x:g}, dy {y:g})")
            failed |= distance[worst] > a.tolerance
    if failed:
        print("FAIL — a measured motion constraint was violated")
        return 1
    if inconclusive:
        print("INCONCLUSIVE — inspect the flagged frames or choose better tracking regions")
        return 2
    print("PASS — measured regions met the specified motion constraints")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("video", type=Path)
    common.add_argument("--start", default=0, type=int, help="first frame, zero based")
    common.add_argument("--stop", required=True, type=int, help="exclusive end frame")
    common.add_argument("--box", required=True, action="append", type=box, metavar="X,Y,W,H",
                        help="repeat for each region in native pixels")
    modes = p.add_subparsers(dest="mode", required=True)
    fixed = modes.add_parser("fixed", parents=[common], help="compare every frame to the first")
    fixed.add_argument("--reference", type=box, help="subtract translation of a fixed landmark")
    fixed.add_argument("--tolerance", type=float, default=1.0, help="allowed drift in pixels")
    fixed.add_argument("--search", type=int, default=48)
    fixed.add_argument("--min-score", type=float, default=.75)
    fixed.set_defaults(radius=0)
    bands = modes.add_parser("bands", parents=[common], help="track fine detail between consecutive frames")
    bands.add_argument("--direction", required=True, choices=["left", "right"])
    bands.add_argument("--minimum", type=float, default=.9, help="minimum fraction moving in that direction")
    bands.add_argument("--radius", type=int, default=7, help="horizontal detail filter radius, in pixels")
    bands.add_argument("--search", type=int, default=10)
    bands.add_argument("--min-score", type=float, default=.5)
    bands.set_defaults(reference=None)
    a = p.parse_args()
    if a.start < 0 or a.stop < a.start + 2 or a.search < 2 or not 0 < a.min_score <= 1:
        p.error("use two or more frames, search >= 2 and a minimum correlation in (0, 1]")
    if a.mode == "bands" and (not 0 < a.minimum <= 1 or a.radius < 1):
        p.error("use --minimum in (0, 1] and a positive radius")
    if a.mode == "fixed" and (not math.isfinite(a.tolerance) or a.tolerance < 0):
        p.error("use a finite, nonnegative tolerance")
    cv.setNumThreads(2)
    try:
        return measure(a)
    except (ValueError, OSError, cv.error) as error:
        print(f"INCONCLUSIVE — {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
