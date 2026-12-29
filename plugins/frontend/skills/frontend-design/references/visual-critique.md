# Visual Critique

Use this procedure to verify a requested change or critique a rendered interface. For review only, report findings and skip the correction loop. Start with the current screen for cleanup or the first rendered pass for a new design.

## Evidence

Review representative desktop and mobile screenshots. Include important interaction states when they affect the design. For refinement work, keep comparable baseline screenshots when practical.

Record the product goal, audience, intended tone, and the role of each supplied reference. Use inspiration to judge quality and direction. Use an approved implementation mockup to check the views and states it specifies.

Check each requested outcome against the render and any supplied design system. Look for evidence of regressions. Compare the same data, theme, viewport, and interaction state. Measure dimensions, colors, and contrast with tools. Mark missing measurements explicitly. Exercise keyboard navigation, zoom, and motion when relevant. A still image alone cannot verify behavior.

Keep captures local unless sharing is authorized. Use representative data without private content.

## Compare an Approved Mockup

1. Render the same viewport, content, and interaction state where possible. Identify any differences in the setup that limit comparison.
2. Compare hierarchy, geometry, type, color, imagery, and controls side by side. For each material gap, record what the mockup shows, what the render shows, and the correction. For example, a primary action visible beside the title in the mockup wraps below it in the render at the same width.
3. When fixes are in scope, reproduce that view after the fix and mark the gap resolved only when the new render confirms it. Recheck affected responsive states. For unspecified sizes, judge usability and hierarchy and identify the adaptation as a design decision.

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

## Clean up an existing UI

Identify the user's next decision. Capture desktop and mobile views before editing. Keep anything the user needs to understand, complete, or recover from the task.

| Check | Decision |
| --- | --- |
| [Copy](ui-copy.md) | Cut explanations that repeat a label or fact. Name the action on each button. Keep field requirements, consequences, and recovery instructions visible. |
| Data | Replace invented metrics with verified figures or omit them. Keep counts and badges that affect a decision. When the selected Overdue tab stays visible, drop repeated “Overdue” badges from rows and keep “Disputed” warnings. |
| Hierarchy | Remove nested cards, borders, or decorative icons where spacing and type already convey the grouping. Place controls beside what they change and give the primary action clear priority. |
| States | Reserve space while results load. Show an empty state only once the result is known. Let users clear filters that hide all results. Explain how to recover from a failed request. |

When removing UI, check for other consumers before deleting obsolete handlers, styles, or data requests. Leave unrelated screens alone.

Compare the same data and states at the original desktop and mobile widths. Check wrapping and layout shifts during loading. Repeat the primary task by keyboard and check visible focus. For shareable views, reload the URL and confirm it restores the selected tab and filters. Report any checks you couldn't perform.

## Output

Return:

- one sentence that states the overall judgment
- the strongest element to preserve
- no more than five gaps, ordered by user impact
- one concrete correction for each gap
- any critical functional, responsive, or accessibility problem
- a verdict per requested goal with the supporting viewport, state, and observation

Use `ACHIEVED` when all required evidence supports the goal, `PARTIALLY ACHIEVED` for a demonstrated mix of successes and failures, and `NOT ACHIEVED` for a demonstrated failure. Use `UNVERIFIED` when evidence is missing and name the check still needed.

## Correction Loop

Only when edits are requested, fix the highest-impact gaps first, then render the affected viewports and states again. Use no more than two critique passes by default. Stop earlier when remaining changes are subjective, repetitive, or outside the requested scope.

Report only checks supported by rendered or interaction evidence.
