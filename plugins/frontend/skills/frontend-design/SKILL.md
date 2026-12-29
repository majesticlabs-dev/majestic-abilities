---
name: frontend-design
description: "Design, restyle, or visually verify interfaces. Write or review UI copy (microcopy) for buttons, dialogs, errors, and empty states. Review UI code, accessibility, and Core Web Vitals. Use for cleanup requests like 'deslop this UI' or 'remove visual clutter'."
---

# Frontend Design

Start with the user’s task and the existing design system. Preserve working behavior, design the relevant interaction and recovery states, and target WCAG 2.2 AA unless the project sets a stricter requirement.

## References

| Need | Reference | Content |
|------|-----------|---------|
| Missing product or visual direction | [references/ux-brief.md](references/ux-brief.md) | Implementation-ready UX brief |
| Choosing a direction | [references/art-direction.md](references/art-direction.md) | Direction catalog, signature element, texture, anti-patterns |
| Selecting an external resource | [references/design-resources.md](references/design-resources.md) | Components, fonts, color, illustration, effects, and scroll verification |
| Token system | [references/design-tokens.md](references/design-tokens.md) | Token contract, role notes, extension rules |
| CSS implementation | [references/css-patterns.md](references/css-patterns.md) | Typography, color, motion, spatial composition |
| Measurable UI constraints | [references/ui-implementation-guide.md](references/ui-implementation-guide.md) | Typography spacing, forms, buttons, tables, dark mode |
| Motion | [references/motion-patterns.md](references/motion-patterns.md) | Timing, scroll triggers, hover, performance, repeatable frame checks |
| UI copy | [references/ui-copy.md](references/ui-copy.md) | Action labels, consequences, status messages, and localized strings |
| States, a11y, failure paths | [references/web-interface-standards.md](references/web-interface-standards.md) | Keyboard, touch targets, failure states, budgets |
| Polish | [references/css-polish-tips.md](references/css-polish-tips.md) | Accessibility debugging, focus, defensive CSS |
| React/Vue | [references/react-vue.md](references/react-vue.md) | Motion for React, Vue Transitions, token-driven components |
| Landing pages | [references/landing-page-design.md](references/landing-page-design.md) | Section design, typography pairings |
| Rendered critique | [references/visual-critique.md](references/visual-critique.md) | Screenshot review, approved mockup comparison, and bounded correction loop |

## Workflow

Leave files unchanged for review-only requests.

For requests limited to interface wording, follow [UI copy](references/ui-copy.md) and stop there. Keep layout and behavior unchanged.

For verification only, [inspect the rendered change](references/visual-critique.md) and return a verdict per goal. For a [UI code review](references/web-interface-standards.md#review-ui-code) or [performance audit](references/web-interface-standards.md#measure-performance), run only the requested procedure.

For cleanup, follow the [UI cleanup checklist](references/visual-critique.md#clean-up-an-existing-ui). Keep the project's visual direction, reuse its tokens and components, and apply the quality gate to the affected elements.

For a new design or restyle, follow the steps below.

### 1. Establish context

Determine purpose, audience, constraints (framework, performance budget, accessibility target), and any brand anchors. Load `ux-brief.md` when goals, states, responsive behavior, or acceptance criteria are unclear. Ask only for information that blocks correct execution.

### 2. Commit to an art direction

Preserve the approved design and the project's established patterns. Identify the views and states they specify. When creating a new direction, use `art-direction.md` and name the signature element before writing code.

When the project lacks a suitable pattern or asset, use `design-resources.md` to choose an example that fits the direction and the existing stack.

### 3. Define tokens

Reuse the project's tokens. For a new system, define the roles in `design-tokens.md` before layout.

### 4. Implement

Build with `css-patterns.md` and `ui-implementation-guide.md`. Apply framework patterns from `react-vue.md` when relevant. Every interactive element implements default, hover, active, focus-visible, disabled, loading, error, and empty where applicable. Check [UI copy](references/ui-copy.md) against the behavior of each affected control.

### 5. Design the failure paths

Use `web-interface-standards.md`. Cover offline, partial or delayed data, user error and recovery. Silent failures and default browser error states are invalid output.

### 6. Validate

Run `css-polish-tips.md` and `motion-patterns.md`, then the quality gate below. For a substantial build or refinement, render representative desktop and mobile views and apply `visual-critique.md`. Preserve comparable baseline screenshots for refinement work when practical. Fix the highest-impact gaps and re-render before completion.

For pinned sections, scroll-triggered sequences, or scroll-controlled media, [verify intermediate scroll states](references/design-resources.md#verify-a-scroll-driven-section) even when the design uses no external assets.

## Output Shape

For cleanup, summarize what changed, which behavior you preserved, and what you verified.

For a new design or restyle, put the art direction brief before the code.

1. **Brief:** direction and tone, type pairing concept, palette logic, motion grammar, material choice, signature element
2. **Code:** complete and runnable at the requested scope, with implementation complexity matched to the aesthetic vision
3. **Extension notes** when relevant: how to extend tokens, components, and states without breaking coherence

## Quality Gate

Check the affected elements against the brief and the project's conventions. Apply original art direction checks only when creating a new direction.

- [ ] Signature element exists and carries a function
- [ ] Tokens drive styling decisions
- [ ] Typography fits the project and stays legible
- [ ] Palette is limited, intentional, and contrast-safe
- [ ] Layout follows the approved mockup where supplied. Original layouts use a consistent grid with deliberate exceptions where helpful.
- [ ] Motion communicates structure or feedback and honors `prefers-reduced-motion`
- [ ] All interaction states implemented
- [ ] Failure and recovery states designed on brand
- [ ] Keyboard access and visible focus integrated into the aesthetic
- [ ] Responsive rhythm and narrative preserved at the supported widths and between breakpoints
- [ ] Copy matches the verified action, scope, and state, with no filler
- [ ] Narrative consistency holds across typography, motion, layout, and copy
- [ ] No anti-patterns from `art-direction.md` are present
