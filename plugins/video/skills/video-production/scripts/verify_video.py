#!/usr/bin/env python3
"""Check a local export or prove the time and image bounds of a lossless edit."""

import argparse
from fractions import Fraction
from itertools import groupby
import json
from pathlib import Path
import struct
import subprocess as sp
import sys


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def inspect(path):
    path = Path(path).resolve(strict=True)
    require(path.is_file(), f"expected a file at {path}")
    fields = ("stream=index,codec_type,codec_name,width,height,pix_fmt,avg_frame_rate,time_base,"
              "color_space,color_transfer,color_primaries,color_range,duration:"
              "frame=stream_index,best_effort_timestamp:format=duration")
    data = json.loads(sp.check_output([
        "ffprobe", "-v", "error", "-show_entries", fields, "-of", "json", str(path)
    ]))
    streams = data["streams"]
    videos = [v for v in streams if v["codec_type"] == "video"]
    require(len(videos) == 1, f"{path.name} must contain one video stream")
    v = videos[0]
    rate, tick = Fraction(v["avg_frame_rate"]), Fraction(v["time_base"])
    pts = [f.get("best_effort_timestamp") for f in data["frames"] if f["stream_index"] == v["index"]]
    require(rate > 0 and tick > 0 and pts and None not in pts, "missing rate or timestamps")
    require(all(b > a for a, b in zip(pts, pts[1:])), "duplicate or reversed timestamps")
    require(max(abs((t - pts[0])*tick - i/rate) for i, t in enumerate(pts)) <= tick,
            "nonuniform timing, conform the clip to a constant frame rate first")
    length = len(pts) / rate
    return dict(name=path.name, size=f"{v['width']}x{v['height']}", fps=str(rate),
                frames=len(pts), seconds=round(float(length), 6), start=str(pts[0]*tick),
                codec=v["codec_name"], pixel_format=v["pix_fmt"], streams=len(streams),
                color=[v.get(k, "unknown") for k in ("color_space", "color_transfer",
                       "color_primaries", "color_range")], bytes=path.stat().st_size,
                video_duration=v.get("duration"), file_duration=data.get("format", {}).get("duration"))


def fast_start(path):
    # Read top-level MP4 boxes. Byte strings inside compressed media are not headers.
    with path.open("rb") as f:
        limit = path.stat().st_size
        seen_moov = False
        while f.tell() + 8 <= limit:
            start = f.tell()
            size, kind = struct.unpack(">I4s", f.read(8))
            if size == 1:
                size = struct.unpack(">Q", f.read(8))[0]
            elif size == 0:
                size = limit - start
            require(f.tell() <= start + size <= limit, "bad MP4 box length")
            if kind == b"mdat":
                return seen_moov
            if kind == b"moov":
                seen_moov = True
            f.seek(start + size)
    return False


def probe(a):
    v = inspect(a.file)
    print(json.dumps(v, indent=2))
    if a.frames is not None:
        require(v["frames"] == a.frames, f"expected {a.frames} frames")
    if a.size:
        require(v["size"] == a.size, f"expected {a.size}")
    if a.fps:
        require(Fraction(v["fps"]) == Fraction(a.fps), f"expected {a.fps} fps")
    if a.silent_web:
        require(v["streams"] == 1 and v["codec"] == "h264" and v["pixel_format"] == "yuv420p",
                "expected one H.264 yuv420p video stream and no other streams")
        require(v["start"] == "0", "web movie should start at zero")
        require(fast_start(a.file), "expected a fast-start MP4 with moov before mdat")
        for key in ("video_duration", "file_duration"):
            require(v[key] is not None and abs(float(v[key])-v["seconds"]) <= .0011,
                    f"{key} differs from frame count / fps")
    sp.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(a.file.resolve()),
            "-map", "0:v:0", "-f", "null", "-"], check=True)
    print("PASS — decoded the complete video and verified the requested properties")


def hashes(path, fmt, mask=None):
    cmd = ["ffmpeg", "-nostdin", "-xerror", "-v", "error", "-i", str(path.resolve()),
           "-map", "0:v:0", "-an", "-fps_mode", "passthrough", "-pix_fmt", fmt]
    if mask:
        x, y, w, h = mask
        cmd += ["-vf", f"drawbox=x={x}:y={y}:w={w}:h={h}:color=black:t=fill:replace=1"]
    rows = sp.check_output(cmd+["-f", "framemd5", "-"], text=True)
    return [row.split(",")[-1].strip() for row in rows.splitlines() if row and row[0] != "#"]


def differences(a, v, mask=None):
    before, after = (hashes(path, v["pixel_format"], mask) for path in (a.before, a.after))
    require(len(before) == len(after) == v["frames"], "decoded frame counts differ")
    return [i for i, (old, new) in enumerate(zip(before, after)) if old != new]


def compare(a):
    v, w = inspect(a.before), inspect(a.after)
    for key in ("size", "frames", "fps", "start", "pixel_format", "color"):
        require(v[key] == w[key], f"{key} changed from {v[key]} to {w[key]}")
    start, stop = a.allow
    require(0 <= start < stop <= v["frames"], "allowed frame range is out of bounds")
    if a.region:
        x, y, width, height = a.region
        rw, rh = map(int, v["size"].split("x"))
        require(v["pixel_format"] in ("yuv420p", "yuv422p", "yuv444p", "gray", "rgb24"),
                "use matching 8-bit masters for the rectangular check")
        require(x >= 0 and y >= 0 and width > 0 and height > 0 and x+width <= rw and y+height <= rh,
                "region is outside the frame")
        if v["pixel_format"] in ("yuv420p", "yuv422p"):
            require(all(c % 2 == 0 for c in a.region), "use even region boundaries for chroma alignment")
    changed = differences(a, v)
    require(changed, "no changed frames found, check the selected files")
    runs = []
    for _, pairs in groupby(enumerate(changed), key=lambda p: p[1]-p[0]):
        ids = [j for _, j in pairs]
        runs.append(f"[{ids[0]}, {ids[-1]+1})")
    print(f"{len(changed)}/{v['frames']} frames differ in", ", ".join(runs[:12]))
    outside = [i for i in changed if not start <= i < stop]
    require(not outside, f"unexpected changes outside the edit at {outside[:10]}")
    if a.region:
        outside = differences(a, v, a.region)
        require(not outside, f"changed pixels outside the region at frames {outside[:10]}")
        print(f"All {v['frames']} decoded frames match outside the repair rectangle")
    print("PASS — changes stay within the specified bounds")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    p = modes.add_parser("probe", help="inspect one constant-rate video and verify requested properties")
    p.add_argument("file", type=Path)
    p.add_argument("--size", help="WIDTHxHEIGHT")
    p.add_argument("--fps", help="integer or fraction, for example 30000/1001")
    p.add_argument("--frames", type=int)
    p.add_argument("--silent-web", action="store_true", help="require silent, fast-start H.264 MP4")
    p = modes.add_parser("compare", help="compare decoded pixels on two same-format lossless masters")
    p.add_argument("before", type=Path)
    p.add_argument("after", type=Path)
    p.add_argument("--allow", nargs=2, type=int, required=True, metavar=("START", "STOP"),
                   help="only allow changes in this zero-based range, excluding STOP")
    p.add_argument("--region", nargs=4, type=int, metavar=("X", "Y", "WIDTH", "HEIGHT"),
                   help="also require identical pixels outside this rectangle")
    a = parser.parse_args()
    try:
        (probe if a.mode == "probe" else compare)(a)
    except (KeyError, ValueError, OSError, ZeroDivisionError, struct.error, sp.CalledProcessError) as error:
        sys.exit(f"FAIL — {error}")


if __name__ == "__main__":
    main()
