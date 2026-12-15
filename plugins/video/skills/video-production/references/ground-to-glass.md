# Ground to glass

Water Well Atlas needed a quiet 30-second homepage loop behind a white headline and search form. The film carries no text, logos, controls or audio. A generic rural US setting at dawn, muted color, a 45% dark overlay and right- or lower-third framing keep the center and left clear. Check the actual page at each crop. These choices belong to this brief.

## Watch the failures

Each clip plays the earlier version on the **left** and the accepted change on the **right**. These are cropped comparisons made from generated project footage. They illustrate visual defects. Use the photography below for real machinery.

| Comparison | What went wrong | What changed |
| --- | --- | --- |
| [Truck and mast · 6 s](examples/rig.mp4) | The truck traveled while its mast rose. The cab moved 39 px and the front wheel 38 px. | Begin after arrival. Hold the truck, ground contacts and supports fixed. Raise the mast around its hinge. All four tracked patches stayed fixed through 144 frames. |
| [Operator and controls · 6 s](examples/controls.mp4) | The invented pair of sticks encouraged hand switching, a broken grip and a disappearing glove. A replacement still also lacked convincing arm continuity. | A rear view shows a real-world style of equipment panel. One gloved hand maintains its grip while the operator glances down. A close crop leaves the cab out. Check arm continuity even if the tracker reports a steady hand. |
| [Dirt on the drill pipe · 5 s](examples/pipe.mp4) | A strip of dirt remained still on turning steel. The earlier renderer protected a horizontal joint in screen space. | Remove the fixed mask. Carry the wet texture and its irregular boundary around the cylinder while keeping broad lighting stable. Preserve nearby cuttings and spray. |

The pipe problem survived a full-scene review. The texture above and below it moved about 5 px per frame. The center strip stayed still for **119 of 119** neighboring frame pairs. After the repair all three strips moved right for **119 of 119** pairs, with the same 5 px median. This is why the [motion checks](motion.md#rotating-materials) target the reported spot as well as its neighbors.

For the full 1920 × 1080 movie use frames `[252,372)` and boxes `1444,544,152,8`, `1444,578,152,8` and `1444,612,152,8`. In the 960 × 540 export use `722,270,76,8`, `722,287,76,8` and `722,304,76,8` with `--radius 3 --search 5`. For the side-by-side clips use the different coordinates in the motion guide.

## Equipment references

- [Clouser Drilling field photography](https://clouserdrilling.com/products-and-services/environmental-geothermal-wells/) supplied the key visual precedent. The photograph shows the operator from behind, wearing a hard hat and safety vest, at a light-colored equipment cabinet with gauges and short levers.
- [Geoprobe DM450 product gallery](https://geoprobe.com/drilling-rigs/dm450-water-well-drill-rig) and [field article](https://geoprobe.com/articles/money-well-spent-water-wells-drilling) provide additional views of a real rig and operating position. Controls vary by model. None of these sources establishes an exact model match to the generated truck.

When asked for source images, show the actual photographs with attribution and explain what each supports. A generated interpretation should be clearly identified. Confirm rights before incorporating any third-party image into a public deliverable. No third-party reference photographs are bundled here.

## Edit decision list

The six nominal story windows include dissolves. Source ranges and dissolve ranges below use zero-based frames with an exclusive end. The edit uses 24 fps and a one-second eased overlap at every transition.

| Nominal time | Approved action | Source frames | Outgoing dissolve in master |
| --- | --- | --- | --- |
| 0–5 s | Aerial of one house, quiet land at dawn | `[1,161)` including wrap | `[108,132)` |
| 5–10 s | Parked rig lifts mast, crew small in frame | `[1,145)` | `[228,252)` |
| 10–16 s | Rotating drill, damp cuttings | `[1,169)` after repair | `[372,396)` |
| 16–21 s | Rear panel and downward glance | `[1,145)` | `[492,516)` |
| 21–26 s | Backlit stream breaks free | `[1,145)` | `[612,636)` |
| 26–30 s | Outdoor glass fills, return to land | `[9,113)` | `[692,716)` |

The 864 source frames lose 144 frames to overlaps. The result is 720 frames. Reserve the first 28 selected aerial frames for the return. The last frame of the movie is aerial frame 28 and the first is aerial frame 29. This preserves camera speed through the cut. Export the poster from the public first frame.

## Assemble a practice loop

The original six takes and editable master are separate from this skill. To check the assembly workflow with the bundled comparisons, run these commands from the skill directory. They produce a ten-second timing test that retains both sides of each comparison. Use the original takes and confirmed color space for a production render.

```sh
OUT="$(mktemp -d)"
python3 -B scripts/assemble_loop.py "$OUT/practice.mkv" \
  --size 756x340 --fps 24 --frames 240 --fade 24 --wrap 28 \
  --take references/examples/rig.mp4 0 144 \
  --take references/examples/controls.mp4 0 144
python3 -B scripts/verify_video.py probe "$OUT/practice.mkv" --size 756x340 --fps 24 --frames 240
```

Two 144-frame takes with two 24-frame dissolves yield 240 frames. The first displayed frame is frame 28 of the rig comparison. The last is frame 27. Watch the wrap at speed to check that motion continues across it.

## Verify a local repair

In the six-shot edit, the corrected drill pipe changed 167 frames, `[229,396)`. All decoded pixels outside `x=1340, y=390, width=366, height=366` remained identical. The dissolve starts at frame 228 with zero contribution from the new pipe. This explains the one-frame offset in the [comparison command](motion.md#prove-the-edit-stayed-local).

[Delivery notes](web.md) cover the two MP4 versions and first-frame fallback.
