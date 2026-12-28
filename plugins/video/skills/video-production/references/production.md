# Production and editing

## Before spending a render

Keep the source frame, the proposed keyframe and the generated take distinct. A still can establish the panel layout. A video or a domain expert can establish the sequence of movements. A prompt establishes neither. When an important detail is unknown, find a better view or choose a composition that avoids the unsupported claim.

Use a compact shot record. For example, a delivery truck at a warehouse might read as follows.

| Field | Example |
| --- | --- |
| Placement | Wide hero. Reserve the left half for copy at desktop width. Check the tall phone crop. |
| Evidence | Owner's dock photograph for hinges and door scale. Field clip for wheel and ramp timing. |
| Start and end | Truck already parked. Ramp lowered by the end. |
| One action | The hinged ramp descends at a steady rate. Camera locked. |
| Fixed and connected | Tires on the same asphalt marks. Ramp rotates about the bed hinge. Load remains supported. |
| Reject if | Vehicle slides, door grows, hinge wanders, ramp passes through the ground, or the subject crosses the headline. |

Track the common features in a wide shot and each insert. A tight shot can omit the cab while retaining the mast, paint wear, bolts and light direction. When two requested actions compete, split them or start after the first action. A change that drops a required story beat deserves an explicit note.

## Choose the method

- **Available footage** works well for hard-to-simulate work, human contact and fluids. Confirm suitability and permission. Keep the source timecodes.
- **Image-to-video** works when an approved frame establishes the setting and subject. Generate a still only if needed. Inspect hands, support points, shadows and reflections first. Use a second anchor only when its geometry agrees. A final guide that repeats the start can undo a progressive action such as filling a glass.
- **Geometry and compositing** work well for exact constraints such as a pin, fixed-length beam or rotating texture. Keep useful live motion such as grass, spray and cloth. Model contact and occlusion. A translated or warped still seldom conveys the motion of an articulated machine.
- If no suitable generator is available, inspect installed tools and existing takes. Preserve the distinction between a storyboard, animatic and finished footage. Do not incur external charges or upload private media without authorization.

In a still prompt specify the lens or shot scale, position, environment, material, light, anatomy, connected structure and exclusions. In a motion prompt describe the event in time, the parts that stay put, the camera and the end state. Start with visible positive constraints. Avoid a long list of contradictory actions.

**Example motion prompt**

> One continuous six-second documentary shot from behind a driller at dawn. The camera holds still. The black glove stays closed around the same short lever, with a relaxed wrist and bent elbow. The other arm remains naturally occluded by the torso. The operator lowers his head slightly toward the mast and settles. The vest moves with his breathing. The instrument cabinet, gauges, steel supports and lever pivot stay fixed. Grass moves softly in the distance.

## Check rights and provenance

Check source permissions and the terms for the exact weights before use and distribution. Lightricks links different licenses for [LTX-2.3](https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2) and [LTX-2.5](https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x). Section 6 of the 2.5 license requires preserving transparency features applied for regulatory compliance, including metadata, watermarks, provenance and latent disclosures. Check any labeling duties separately. A page notice cannot replace a required feature in the file.

The loop script and [web encodes](web.md) re-encode the picture, omit audio and disable automatic copying of global metadata with [`-map_metadata -1`](https://ffmpeg.org/ffmpeg.html#Advanced-options). Use them only when the source permits these changes. If a feature must survive, use an approved workflow that preserves it and verify the master, each delivery file and the poster with the appropriate validator. A successful video probe alone cannot establish this. Keep private metadata out of public exports and hold distribution if compliance is uncertain.

## A recorded Apple Silicon workflow

This take used ImageGen for starting frames, [LTX-2.3](https://huggingface.co/Lightricks/LTX-2.3) through [ltx-2-mlx at `fb838fbd`](https://github.com/dgrauet/ltx-2-mlx/tree/fb838fbdde30b8f93b6bdf27099528946181c524), the [Q8 weights](https://huggingface.co/dgrauet/ltx-2.3-mlx-q8) and a separate [Gemma 3 12B 4-bit](https://huggingface.co/mlx-community/gemma-3-12b-it-4bit) encoder.

Verify the installed flags with `ltx-2-mlx generate --help`. This checkout uses `8k + 1` frames and rounds off-grid counts down. LTX-2.3 requires `-f`. For six usable seconds at 24 fps, generate 145 frames and trim one. The operator settles into the starting pose, so the same image serves as a softer final guide. With the approved image, prompt and both local model directories in place, the recorded command was equivalent to the following.

```sh
HF_HUB_OFFLINE=1 ltx-2-mlx generate --distilled \
  --model "$MODEL" --gemma "$GEMMA" \
  --image first-frame.png 0 1.0 replace 18 \
  --image first-frame.png last 0.84 guide 18 \
  --prompt "$(cat motion.txt)" -W 1920 -H 1088 -f 145 \
  --frame-rate 24 --no-audio --seed 30927 -o operator-v2.mp4
```

Check available memory before choosing resolution. That full-size take took about 20 minutes. Test framing with a short take first. Record elapsed time, seed, actual frame count, weights revision and command. Keep the rendered take for later edits.

### Using LTX-2.5

[Lightricks recommends LTX-2.5](https://github.com/Lightricks/LTX-2#full-model-list) for new work. The [recorded MLX checkout](https://github.com/dgrauet/ltx-2-mlx/blob/fb838fbdde30b8f93b6bdf27099528946181c524/README.md#ltx-25) detects it from the pack.

1. Confirm [access](https://huggingface.co/docs/hub/models-gated) to the [gated Q8 pack](https://huggingface.co/dgrauet/ltx-2.5-mlx-q8). For the offline command above, have the complete pack and required assets available locally.
2. Set `MODEL` to the 2.5 pack directory and remove `--gemma "$GEMMA"`. The pack includes its own Gemma 4 encoder.
3. Keep `-f 145` for the same frame budget. Omitting `-f` lets 2.5 predict the length from the prompt.
4. Choose a new output path and retune the prompt and seed. Check the actual duration, motion and continuity before cutting.

## Cut a seamless loop

Work in integer frames. Use zero-based intervals `[in, out)`. A dissolve overlaps both takes and reduces total duration. Give the outgoing shot enough tail and the incoming shot enough lead. Inspect both subjects during the blend for conflicting silhouettes. Normalize frame rate, time base, resolution, pixel aspect, color and pixel format before [FFmpeg xfade](https://ffmpeg.org/ffmpeg-filters.html#xfade).

For a true wrap, reserve a short lead-in from the opening take. Start playback immediately after that lead-in. Dissolve the last scene back to the reserved lead-in and finish on the frame directly preceding the public opening frame. Use a lead-in longer than the overlap so the dissolve clears before the wrap. Matching stills alone can conceal a jump in velocity. Watch at least two passes, including the cut from the final frame to frame zero.

[assemble_loop.py](../scripts/assemble_loop.py) writes a new silent FFV1 master for matched, constant-rate, limited-range BT.709 SDR material. The inputs should be square-pixel, upright and composed for a centered crop. Reframe separately when necessary. It produces an 8-bit BT.709 4:2:0 master, lossless from that point forward. [FFmpeg setparams](https://ffmpeg.org/ffmpeg-filters.html#setparams) labels the output. Convert other color spaces first and retain high-bit-depth and HDR sources separately. Do not pass untrusted FFmpeg expressions to `--grade`. Use `--plan` first to inspect the math without rendering.

- Specify each take as `--take FILE IN OUT` in playback order. The first take includes the frames reserved for the wrap.
- For `N` takes and a uniform `F`-frame overlap, the output length is `sum(OUT - IN) - N × F`. The wrap moves frames within this budget.
- The script uses a smoothstep blend with zero endpoint slopes. It requires two or more takes and leaves a fully visible interval in each. For one shot, first look for a naturally periodic point, or overlap two successive cycles with matched velocity.

For a ten-second loop, set `OPENING` and `SECOND` to two 24 fps takes with at least 144 frames each. Set `MASTER` to a new writable `.mkv` path. Two 24-frame overlaps leave 240 frames. Change the trims, dimensions and timing to match your project.

```sh
python3 -B scripts/assemble_loop.py "$MASTER" \
  --size 1280x720 --fps 24 --frames 240 --fade 24 --wrap 28 \
  --take "$OPENING" 0 144 --take "$SECOND" 0 144
python3 -B scripts/verify_video.py probe "$MASTER" --size 1280x720 --fps 24 --frames 240
```

The last frame of this loop comes from frame 27 of the opening take. Playback resumes at frame 28. Check the wrap again after the [delivery encode](web.md).

## Keep the edit recoverable

Retain the accepted versions in a project-owned location. Save source URLs and permissions, successive prompts, model and tool revisions, native takes with handles, editable masks and tracking data, grade, assembly command, export commands, poster and verification hashes. A prepared cut can reproduce an export even when it cannot recreate each original element. State what the archive includes. Remove credentials and machine-specific secrets. Rebuild in a separate folder and compare decoded masters. Only claim byte-for-byte reproduction after checking the exported files themselves.
