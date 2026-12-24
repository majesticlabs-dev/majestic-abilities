# Visual Critique

Use this review to verify a rendered UI change, or after a substantial interface build or refinement has a rendered first pass. Judge the visible result, not the source code or the effort spent producing it.

## Evidence

Review representative desktop and mobile screenshots. Include important interaction states when they affect the design. For refinement work, keep comparable baseline screenshots when practical.

Record the product goal, audience, intended tone, and the role of each supplied reference. Use inspiration to judge quality and direction. Use an approved implementation mockup to check the views and states it specifies.

Start from the assumption that the requested change is not achieved, and look for evidence that it failed. A visible difference is not proof of the intended one. Take sizes, colors, and contrast ratios from computed styles or a measuring tool, never by eye; mark a value unmeasured when no tool is available. Keep data, theme, viewport, and interaction state the same between comparisons.

When an independent reviewer is available, provide only the screenshots and review context. Withhold code, implementation history, prior feedback, and target scores so those details do not bias the review.

## Compare an Approved Mockup

1. Render the same viewport, content, and interaction state where possible. Identify any differences in the setup that limit comparison.
2. Compare hierarchy, geometry, type, color, imagery, and controls side by side. For each material gap, record what the mockup shows, what the render shows, and the correction. For example, a primary action visible beside the title in the mockup wraps below it in the render at the same width.
3. Reproduce that view after the fix and mark the gap resolved only when the new render confirms it. Recheck affected responsive states. For unspecified sizes, judge usability and hierarchy and identify the adaptation as a design decision.

## Review

Assess the interface in this order:

1. **Identity:** Is the chosen direction recognizable and appropriate to the product?
2. **Hierarchy:** Do scale, spacing, density, alignment, and negative space guide attention?
3. **Craft:** Are typography, color, media, texture, controls, and motion consistent?
4. **Clarity:** Are the purpose, primary action, and interactive states understandable?
5. **Restraint:** Which elements, effects, labels, containers, or animations weaken the design?
6. **Credibility:** Are claims, data, controls, and media plausible and functional?
7. **Resilience:** Does the design hold at small viewports, with keyboard input, visible focus, sufficient contrast, and reduced motion?

Compare the result with strong professional work in the selected direction. Do not reward novelty that reduces comprehension or usability.

## Output

Return:

- one sentence that states the overall judgment
- the strongest element to preserve
- no more than five gaps, ordered by user impact
- one concrete correction for each gap
- any critical functional, responsive, or accessibility problem
- when a specific change was requested: `ACHIEVED`, `PARTIALLY ACHIEVED`, or `NOT ACHIEVED`, with the evidence for each goal

## Correction Loop

Fix the highest-impact gaps first, then render the affected viewports and states again. Use no more than two critique passes by default. Stop earlier when remaining changes are subjective, repetitive, or outside the requested scope.

Finish by removing anything that does not improve comprehension, hierarchy, trust, or delight. Report only checks supported by rendered or interaction evidence.
