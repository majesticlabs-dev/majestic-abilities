# Motion review and repair

## Locate the fault

1. Identify the exact revision and frame numbers. Watch once in context and once at native size. Compare the source, the assembled master and the delivered crop. Compression, a dissolve, a CSS zoom and a bad take call for different fixes.
2. Mark the action's start, peak, release and recovery. Inspect every intervening frame at the risky contact, then look at the full pose. A still at each second can miss a hand swap. Include frames on both sides of an edit or occlusion.
3. Write the rule before correcting the shot. What should stay fixed relative to what? What should move, in which direction and for how long? Reproduce the failure on the previous version and run the same test on the replacement. Keep the measurements separate from the visual judgment.

Set `CLIP` to your local take and `START` and `STOP` to the first included and first excluded frame numbers, counting from zero. Set `QA` to a new output directory. For internal review, make sheets of up to 24 frames each.

```sh
mkdir -p "$QA"
ffmpeg -nostdin -v error -n -i "$CLIP" \
  -vf "trim=start_frame=$START:end_frame=$STOP,scale=512:-2,tile=4x6:padding=2:margin=2" \
  -fps_mode passthrough -q:v 2 "$QA/sheet-%03d.jpg"
```

If asked for individual frames, omit the scale and tile filters, use `-start_number "$START"` and save to `"$QA/frame-%06d.png"`. Show the requested frames in order.

## Check anatomy and contact

Trace shoulder → elbow → wrist → glove → lever → pivot. Follow the same hand through the shot. Check cuff overlap, finger closure, thumb side, joint angles and whether an occluded limb has room to reach its apparent position. Reject a disconnected arm, a second grip appearing on a held lever, a glove disappearing, or fingers sliding through hardware.

A steady tracking box around a glove cannot establish correct anatomy. The [operator example](ground-to-glass.md) shows how a different camera angle made the contact easier to follow.

## Measure the moving part and its surroundings

[check_motion.py](../scripts/check_motion.py) reads one uninterrupted shot at its native resolution. Boxes are `x,y,width,height` in pixels from the upper left. Frame numbers are zero-based and `--stop` is exclusive. Use `uv run` or Python with NumPy and OpenCV. Exit 0 means the selected constraints passed, 1 means a measured violation and 2 means an inconclusive measurement or invalid arguments. If some boxes fail while others are uncertain, read the per-box output.

Use detailed patches away from occlusion, borders and dissolves. Pick thresholds for the resolution and expected movement **before** testing the repair. For ambiguous results inspect the reported frames, check the search margin and try a wider patch around the same feature. Report any unresolved ambiguity. Never lower the threshold just to pass.

### Fixed supports

Separate arrival from setup. Once the supports engage, the chassis and tire contacts must stay planted. Keep a fixed mast hinge, rigid beam length, jointed ram endpoints and plausible hose slack. Retain crew, grass and subtle environmental movement so a locked chassis does not freeze the entire scene.

`fixed` matches each patch against its first selected frame. Use two or more independent parts. For a translating camera, supply `--reference` on a static landmark at the same depth. If the camera rotates, zooms or has parallax, stabilize the relevant plane first. A camera move can mask vehicle drift when measured against the screen alone.

Set `BOX_A` and `BOX_B` to textured patches on separate fixed parts. Choose `SEARCH` in pixels larger than the expected drift, leaving that margin around each patch. Set `TOLERANCE` to the maximum acceptable displacement in pixels.

```sh
uv run scripts/check_motion.py fixed "$CLIP" --start "$START" --stop "$STOP" \
  --box "$BOX_A" --box "$BOX_B" --search "$SEARCH" --tolerance "$TOLERANCE"
```

### Rotating materials

A shaft can have a fixed silhouette and a stationary highlight while its dirt, paint chips and scratches travel. Track surface detail above, through and below any suspicious line. A true circular groove can stay level. Look for dirt within it moving with the rest of the cylinder.

`bands` compares fine horizontal detail in each pair of neighboring frames. Use matching strips on a front-facing portion of a vertical cylinder. Inspect the median speeds as well as the sign. The script measures direction and stillness, so a patch traveling at half speed in the right direction can pass. Subpixel speed, periodic marks, motion blur, strong perspective, vertical travel and frame-rate aliasing need visual review or a different tracker.

Set `ABOVE`, `CENTER` and `BELOW` to thin, equally sized boxes across the suspected defect and its neighbors. Set `DIRECTION` to `left` or `right` and `MINIMUM` to the required fraction of pairs moving that way. Use the same criteria on the original and repaired takes.

```sh
uv run scripts/check_motion.py bands "$CLIP" --start "$START" --stop "$STOP" \
  --box "$ABOVE" --box "$CENTER" --box "$BELOW" --direction "$DIRECTION" --minimum "$MINIMUM"
```

For a near-front view of a cylindrical surface, estimate center and radius at each row. Map screen position to `theta = asin(clamp((x - center(y)) / radius(y), -1, 1))`. Sample a continuous color and detail texture at `theta - phase(t)`, allowing for axial movement too. Blend repairs in material coordinates. Keep broad lighting tied to the view and light sources. A protected horizontal band in screen space leaves fixed dirt behind. Check both silhouette edges, seams, changing occlusion and independent spray. For a moving or oblique camera, fit geometry to the shot first.

### Fluids

Keep the stream attached to its source. Follow the arc, breakup, gravity and impact point. Check that the glass rim occludes correctly and the level rises consistently with the inflow. Preserve splashes and reflections through the repair. Inspect fast droplets at playback speed as well as individual frames.

## Prove the edit stayed local

Choose the time window and smallest defensible rectangle in advance, including the affected parts of dissolves. Compare same-format, equal-timing lossless masters. Set `BEFORE` and `AFTER` to the two masters. Use their frame numbers for `START` and `STOP` and their native pixels for `X`, `Y`, `WIDTH` and `HEIGHT`. Use even values for subsampled 4:2:0 or 4:2:2 footage.

```sh
python3 -B scripts/verify_video.py compare "$BEFORE" "$AFTER" \
  --allow "$START" "$STOP" --region "$X" "$Y" "$WIDTH" "$HEIGHT"
```

The script compares [decoded frame hashes](https://ffmpeg.org/ffmpeg-formats.html#framemd5) and repeats the check with the same rectangle masked in both versions. It rejects identical inputs, unexpected changes and unsupported formats. Omit `--region` for a whole-shot replacement. Check that the intended part actually improved. A successful containment test only establishes where pixels changed.

Inter-frame compression can alter adjacent frames and blocks in MP4 files. Verify pixel identity on the masters. Watch both delivery encodes independently, including the transitions, unaffected shots and the loop boundary.
