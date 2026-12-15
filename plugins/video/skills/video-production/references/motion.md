# Motion review and repair

## Locate the fault

1. Identify the exact revision and frame numbers. Watch once in context and once at native size. Compare the source, the assembled master and the delivered crop. Compression, a dissolve, a CSS zoom and a bad take call for different fixes.
2. Mark the action's start, peak, release and recovery. Inspect every intervening frame at the risky contact, then look at the full pose. A still at each second can miss a hand swap. Include frames on both sides of an edit or occlusion.
3. Write the rule before correcting the shot. What should stay fixed relative to what? What should move, in which direction and for how long? Reproduce the failure on the previous version and run the same test on the replacement. Keep the measurements separate from the visual judgment.

For an internal review sheet this example covers every frame of the [controls comparison](examples/controls.mp4) exactly once. Use a new output directory.

```sh
mkdir qa
ffmpeg -nostdin -v error -n -i references/examples/controls.mp4 \
  -vf 'trim=start_frame=0:end_frame=144,scale=524:256,tile=4x6:padding=2:margin=2' \
  -fps_mode passthrough -q:v 2 qa/controls-%03d.jpg
```

If asked to show only new frames, extract the new take alone in order. For example, `ffmpeg -nostdin -v error -n -i new-take.mp4 -vf 'trim=start_frame=1:end_frame=145' -fps_mode passthrough -start_number 1 qa/frame-%04d.png` produces frames 1 through 144. Show those images directly. Keep proof sheets, old takes and explanations out of that handoff.

## Check anatomy and contact

Trace shoulder → elbow → wrist → glove → lever → pivot. Follow the same hand through the shot. Check cuff overlap, finger closure, thumb side, joint angles and whether an occluded limb has room to reach its apparent position. Reject a disconnected arm, a second grip appearing on a held lever, a glove disappearing, or fingers sliding through hardware.

A generated two-stick layout failed this test. [Real panel references](ground-to-glass.md#equipment-references) supported a rear angle, short controls and a visible instrument cabinet. The replacement holds one grip throughout and uses a small head movement. The cab can remain outside the insert. Reinforce continuity with the same machinery, clothes and lighting. A stationary glove box can support a manual review, but cannot establish correct anatomy.

## Measure the moving part and its surroundings

[check_motion.py](../scripts/check_motion.py) reads one uninterrupted shot at its native resolution. Boxes are `x,y,width,height` in pixels from the upper left. Frame numbers are zero-based and `--stop` is exclusive. Use `uv run` or Python with NumPy and OpenCV. Exit 0 means the selected constraints passed, 1 means a measured violation and 2 means an inconclusive measurement or invalid arguments. If some boxes fail while others are uncertain, read the per-box output.

Use detailed patches away from occlusion, borders and dissolves. Pick thresholds for the resolution and expected movement **before** testing the repair. For ambiguous results inspect the reported frames, check the search margin and try a wider patch around the same feature. Report any unresolved ambiguity. Never lower the threshold just to pass.

### Fixed supports

Separate arrival from setup. Once the supports engage, the chassis and tire contacts must stay planted. Keep a fixed mast hinge, rigid beam length, jointed ram endpoints and plausible hose slack. Retain crew, grass and subtle environmental movement so a locked chassis does not freeze the entire scene.

`fixed` matches each patch against its first selected frame. Use two or more independent parts. For a translating camera, supply `--reference` on a static landmark at the same depth. If the camera rotates, zooms or has parallax, stabilize the relevant plane first. A camera move can mask vehicle drift when measured against the screen alone.

```sh
# Rejected side of the comparison. Expect exit 1.
uv run scripts/check_motion.py fixed references/examples/rig.mp4 --stop 144 --search 44 \
  --box 125,484,120,66 --box 114,554,82,72 --box 440,540,153,78 --box 640,575,65,49

# Repaired side. Expect exit 0.
uv run scripts/check_motion.py fixed references/examples/rig.mp4 --stop 144 --search 44 \
  --box 885,484,120,66 --box 874,554,82,72 --box 1200,540,153,78 --box 1400,575,65,49

# Glove relative to cabinet in the new operator shot. Inspect anatomy separately.
uv run scripts/check_motion.py fixed references/examples/controls.mp4 --stop 144 --search 14 \
  --box 922,371,58,48 --reference 863,197,92,47 --tolerance 3
```

### Rotating materials

A shaft can have a fixed silhouette and a stationary highlight while its dirt, paint chips and scratches travel. Track surface detail above, through and below any suspicious line. A true circular groove can stay level. Look for dirt within it moving with the rest of the cylinder.

`bands` compares fine horizontal detail in each pair of neighboring frames. Use matching strips on a front-facing portion of a vertical cylinder. Inspect the median speeds as well as the sign. The script measures direction and stillness, so a patch traveling at half speed in the right direction can pass. Subpixel speed, periodic marks, motion blur, strong perspective, vertical travel and frame-rate aliasing need visual review or a different tracker.

```sh
# Old stripe stays put while the bands above and below move. Expect exit 1.
uv run scripts/check_motion.py bands references/examples/pipe.mp4 --stop 120 \
  --box 180,196,152,8 --box 180,230,152,8 --box 180,264,152,8 --direction right --minimum 1

# Repaired stripe travels with its neighbors. Expect exit 0.
uv run scripts/check_motion.py bands references/examples/pipe.mp4 --stop 120 \
  --box 700,196,152,8 --box 700,230,152,8 --box 700,264,152,8 --direction right --minimum 1
```

For a near-front view of a cylindrical surface, estimate center and radius at each row. Map screen position to `theta = asin(clamp((x - center(y)) / radius(y), -1, 1))`. Sample a continuous color and detail texture at `theta - phase(t)`, allowing for axial movement too. Blend repairs in material coordinates. Keep broad lighting tied to the view and light sources. A protected horizontal band in screen space leaves fixed dirt behind. Check both silhouette edges, seams, changing occlusion and independent spray. For a moving or oblique camera, fit geometry to the shot first.

### Fluids

Keep the stream attached to its source. Follow the arc, breakup, gravity and impact point. Check that the glass rim occludes correctly and the level rises consistently with the inflow. Preserve splashes and reflections through the repair. Inspect fast droplets at playback speed as well as individual frames.

## Prove the edit stayed local

Choose the time window and smallest defensible rectangle in advance, including the affected parts of dissolves. Compare same-format, equal-timing lossless masters. The example below permits frames 229 through 395 only, inside a 366 × 366 rectangle.

```sh
python3 -B scripts/verify_video.py compare before.mkv after.mkv \
  --allow 229 396 --region 1340 390 366 366
```

The script compares [decoded frame hashes](https://ffmpeg.org/ffmpeg-formats.html#framemd5) and repeats the check with the same rectangle masked in both versions. It rejects identical inputs, unexpected changes and unsupported formats. Omit `--region` for a whole-shot replacement. Check that the intended part actually improved. A successful containment test only establishes where pixels changed.

Inter-frame compression can alter adjacent frames and blocks in MP4 files. Verify pixel identity on the masters. Watch both delivery encodes independently, including the transitions, unaffected shots and the loop boundary.
