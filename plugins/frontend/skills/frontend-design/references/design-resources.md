# Design resources

Start with a specific gap in the chosen direction. If the project already has a suitable component, typeface, or interaction, use it. Consult only the relevant examples below. A reference can inform a decision without adding a dependency.

## Choose by design problem

| Need | Resource | How to apply it |
| --- | --- | --- |
| A layout for comparing products or showing a sequence | [UI Layouts](https://github.com/ui-layouts/uilayouts) | Study how the blocks group content. Rebuild the arrangement with local components if the example assumes React and Tailwind. Check reading order when columns collapse. |
| Feedback when a control changes state | [SmoothUI](https://github.com/educlopez/smoothui) | Consider its animated controls in React projects using Tailwind and Motion. Elsewhere, adapt the timing with CSS and keep the native control. |
| A headline that must fit several widths | [Mona Sans](https://github.com/github/mona-sans) | Try the variable width axis with the actual headline. Check line breaks before and after the font loads. |
| Code samples with easily confused characters | [Maple Mono](https://github.com/subframe7536/maple-font) | Compare the project's operators, digits, and punctuation with ligatures on and off. Use the smallest font build that covers the required scripts. |
| Short labels for a pixel display | [Departure Mono](https://github.com/rektdeckard/departure-mono) | Test the pixel grid at the rendered size and at zoom. Keep longer instructions in the body face. Check the [font license](https://github.com/rektdeckard/departure-mono/blob/main/public/assets/LICENSE) separately from the demo site. |
| A palette for long-form reading or code | [Flexoki](https://github.com/kepano/flexoki) | Map paper, ink, and accent colors to [semantic tokens](design-tokens.md). Measure the contrast of muted text, links, and focus rings on their actual surfaces. |
| A texture that separates content regions | [Pattern Craft](https://github.com/megh-bari/pattern-craft) | Extract the gradient or grid from the JSX and Tailwind example. Use local CSS and check text over the busiest area at narrow widths. |
| Interactive mixing of paint colors | [Spectral.js](https://github.com/rvanwijnen/spectral.js) | Use pigment mixing when the blend itself is part of the product. For a fixed swatch or decorative gradient, precompute the colors and ship CSS. |
| A state change such as play to pause | [Morphicons](https://github.com/guillermolg00/morphicons) | Name the button independently of the icon. Enable the option that follows the user's reduced-motion setting. Verify the correct final icon with animation disabled. |
| A playful illustration for an empty or success state | [Fluent Emoji](https://github.com/microsoft/fluentui-emoji) | Use an individual illustration alongside clear copy. Keep navigation and controls in the product's icon set. |
| An effect over interactive HTML | [Canvas UI](https://github.com/DavidHDev/canvas-ui) | Keep links and text usable without GPU rendering. The [license](https://github.com/DavidHDev/canvas-ui/blob/main/LICENSE.md) restricts redistribution of the components themselves. |
| A view where rotating an object reveals useful detail | [ThreeUI Community](https://github.com/MengTo/threeui) | Use a still image when it explains as much. Check the [asset terms](https://github.com/MengTo/threeui/blob/main/ASSET-LICENSES.md). Remote catalog previews fall outside the repository's MIT license. |

## Before reusing code or assets

1. Inspect the exact example, its dependencies, and the license for each file you intend to ship. Retain required notices. If reuse terms are unclear, use an original implementation or a project asset.
2. Adapt the example to the project's tokens, semantics, and interaction states. Avoid adding a second UI framework for a single effect.
3. Compare the rendered result with the simpler version on desktop and mobile. Check loading cost against the project budget and apply the [heavy effects requirements](web-interface-standards.md#heavy-visual-effects) to canvas and 3D. Remove additions that slow the primary task or obscure the content.

## Verify a scroll-driven section

For an existing or explicitly requested pinned scene, reveal sequence, or scroll-controlled video, use this review adapted from [scroll-craft](https://github.com/nateherkai/scroll-craft). A screenshot of the finished section can hide failures during the transition.

1. Identify what the visitor should see at entry, during each transition, and at exit. Mark any deliberate pause for reading.
2. Scroll through the section in both directions on desktop and mobile. Pause at intermediate positions and compare the rendered frames after they settle. Check for unintended stretches without visible progress, clipped copy, and a pin that fails to release.
3. Check that each text reveal reaches full readability. For moving backgrounds, measure contrast against the least favorable frame behind each line.
4. Confirm that scroll-controlled video advances and reverses with the input. Moving captions can hide a video stuck on its poster.
5. Test reduced motion and failed media loading separately. All essential content and actions must remain reachable in reading order without scrolling through a blank scene.
6. Recheck any failed positions after the fix. Distinguish viewport emulation from real-device playback in the report.
