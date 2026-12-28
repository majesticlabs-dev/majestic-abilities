#!/usr/bin/env python3
"""Join constant-rate SDR shots with eased dissolves and a continuous wrap on take one.
The silent master is re-encoded without automatic global metadata copying.
Check source permissions and provenance requirements before use.
"""

import argparse
from fractions import Fraction
from pathlib import Path
import subprocess as sp
import sys

from verify_video import inspect, require


def plan(args):
    w, h = map(int, args.size.split("x"))
    fade, wrap, fps = args.fade, args.wrap, args.fps
    require(w > 0 and h > 0 and w % 2 == h % 2 == 0, "use even output dimensions")
    require(fps > 0 and fade > 0 and wrap > fade, "use positive fps and a wrap longer than the fade")
    require(len(args.take) >= 2, "supply at least two takes")
    clips = []
    inputs = []
    for i, (filename, first, stop) in enumerate(args.take):
        path = Path(filename).resolve(strict=True)
        first, stop = int(first), int(stop)
        v = inspect(path)
        require(Fraction(v["fps"]) == fps, f"{filename} needs conforming to {fps} fps")
        require(0 <= first < stop <= v["frames"], f"{filename} has {v['frames']} frames")
        require(v["color"][1] not in ("smpte2084", "arib-std-b67"), "tone-map HDR to SDR first")
        if i == 0:
            tail = ("tail", first, first+wrap)
            first += wrap
        require(stop-first > (fade if i == 0 else 2*fade), f"too few frames between fades in {filename}")
        clips.append(("roll" if i == 0 else f"{i}:v", first, stop))
        inputs.extend(["-i", str(path)])
    clips.append(tail)
    graph = ["[0:v]split=2[roll][tail]"]
    for i, (stream, first, stop) in enumerate(clips):
        graph.append(f"[{stream}]trim=start_frame={first}:end_frame={stop},settb=1/{fps},setpts=N,"
                     f"scale={w}:{h}:force_original_aspect_ratio=increase:force_divisible_by=2:"
                     f"flags=lanczos:out_color_matrix=bt709,crop={w}:{h},setsar=1,format=yuv444p[v{i}]")
    last = "v0"
    length = clips[0][2] - clips[0][1]
    for i, (_, first, stop) in enumerate(clips[1:], 1):
        at = length-fade
        print(f"Dissolve {i} at [{at}, {length})")
        graph.append(f"[{last}][v{i}]xfade=transition=custom:duration={fade/fps:.9f}:"
                     f"offset={at/fps:.9f}:expr='round(B+(A-B)*P*P*(3-2*P))'[mix{i}]")
        length = at + stop - first
        last = f"mix{i}"
    print(f"{length} frames, {length/fps:g}s. Wrap from input frame {tail[2]-1} to {tail[2]}.")
    require(length == args.frames, f"expected {args.frames} frames, revise the handles or trims")
    grade = args.grade + "," if args.grade else ""
    graph.append(f"[{last}]{grade}format=yuv420p,setsar=1,settb=1/{fps},setpts=N,"
                 "setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709[master]")
    return inputs, ";\n".join(graph)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path, help="new FFV1 .mkv master, silent")
    p.add_argument("--take", action="append", nargs=3, required=True, metavar=("FILE", "IN", "OUT"),
                   help="repeat in order, frame numbers are zero based and OUT is exclusive")
    p.add_argument("--size", required=True, help="even WIDTHxHEIGHT, center crop to cover")
    p.add_argument("--fps", type=int, required=True, help="input and output integer frame rate")
    p.add_argument("--frames", type=int, required=True, help="intended runtime in frames")
    p.add_argument("--fade", type=int, required=True, help="overlap per transition in frames")
    p.add_argument("--wrap", type=int, required=True, help="frames moved from the opening take to the end")
    p.add_argument("--grade", default="", help="optional trusted FFmpeg color filter chain, applied once")
    p.add_argument("--plan", action="store_true", help="verify sources and print the filter graph only")
    a = p.parse_args()
    require(a.output.suffix.lower() == ".mkv", "use an .mkv master")
    require(a.plan or not a.output.exists(), "output already exists, choose a new revision")
    inputs, graph = plan(a)
    if a.plan:
        print(graph)
        return
    sp.run(["ffmpeg", "-nostdin", "-hide_banner", "-v", "error", "-xerror", "-n",
            "-filter_complex_threads", "6", *inputs, "-filter_complex", graph, "-map", "[master]",
            "-map_metadata", "-1", "-an", "-fps_mode", "passthrough", "-color_primaries", "bt709",
            "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-c:v", "ffv1",
            "-level", "3", "-g", "1", "-slices", "12", "-slicecrc", "1", str(a.output.resolve())],
           check=True)
    v = inspect(a.output)
    require((v["size"], v["frames"], v["fps"], v["streams"]) == (a.size, a.frames, str(a.fps), 1),
            f"unexpected output {v}")
    require(v["color"] == ["bt709", "bt709", "bt709", "tv"], f"unexpected color tags {v['color']}")
    print(f"Verified {a.output}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, ZeroDivisionError, OSError, sp.CalledProcessError) as error:
        sys.exit(f"FAIL — {error}")
