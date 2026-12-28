# Web Interface Standards

## Review UI code

1. Identify the requested files, affected routes, framework, and component conventions. Trace each changed control through its rendered markup, state transitions, and event handlers. Include shared components and their callers.
2. Check semantics, [image purpose](https://www.w3.org/WAI/tutorials/images/decision-tree/), accessible names, labels, reading order, keyboard operation, and error recovery. Inspect generated markup and the accessibility tree where possible. A selector match alone cannot establish a violation.
3. Check relevant lifecycle paths. In React, test reordering with stateful rows and effect cleanup. In Turbo or Stimulus, repeat navigation and partial replacement to catch stale focus, duplicate handlers, or missing targets.
4. Report each supported finding with file and line, user impact, evidence, applicable standard, and a concrete fix. Rank by impact. Separate source findings from reproduced behavior. List skipped files and untested states. An empty scope is unreviewed.

For a review-only request, stop at findings. Use [visual critique](visual-critique.md) when the claim depends on the rendered result.

## Keyboard Operability

All interactive elements must be keyboard-accessible:

| Requirement | Implementation |
|-------------|----------------|
| Tab order follows visual flow | Use semantic HTML, avoid `tabindex > 0` |
| Focus visible on all interactives | `:focus-visible` with 3:1 contrast |
| Escape closes overlays | Modal, dropdown, tooltip dismissal |
| Enter/Space activates buttons | Native `<button>` provides this |
| Arrow keys navigate composites | Radios, tabs, menus, listboxes |

Prefer native controls. For a [modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/), give it a name, move focus inside, keep focus within it while open, and return focus to the trigger or a logical successor on close. Use a [disclosure](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/) for ordinary collapsible navigation. Reserve [menu buttons](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/) for widgets with the corresponding arrow-key behavior.

After a full client-side route change, focus the new heading or main landmark once it renders. Avoid moving focus for every partial update.

```html
<main tabindex="-1"><h1>Search results</h1></main>
```

```javascript
document.querySelector('main').focus();
```

## Touch Targets

[WCAG 2.2 target size (AA, 2.5.8)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) calls for a target of at least 24 × 24 CSS pixels for pointer inputs, subject to exceptions. For the spacing exception, center a 24 CSS pixel diameter circle on each undersized target’s bounding box. It must intersect neither another target nor another such circle. Check the standard for inline, equivalent, user agent, and essential exceptions.

Aim for 44 × 44 CSS pixels for touch comfort where practical. Enlarge a small icon’s clickable area with padding without overlapping neighbors. Verify the actual hit area.

```html
<button type="button" aria-label="Close" class="min-h-[44px] min-w-[44px] p-3">
  <span aria-hidden="true">×</span>
</button>
```

## Animation Accessibility

Keep content and controls usable without animation. Apply optional movement only with [no motion reduction requested](motion-patterns.md#scroll-triggered-reveals). Avoid flashing. Provide pause, stop, or hide controls for nonessential automatic movement lasting over five seconds alongside other content. Check [WCAG 2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide) separately for auto-updating content, which has no five-second exemption.

## Form Behavior

Use a native submit button. Test Enter in single-line fields, preserve newlines in textareas, and respect input method composition.

```html
<form action="/search">
  <label for="query">Search the catalog</label>
  <input id="query" type="search" name="q">
  <button type="submit">Search</button>
</form>
```

### Password Manager Compatibility

| Field | autocomplete Value |
|-------|-------------------|
| Username/email | `username` or `email` |
| Current password | `current-password` |
| New password | `new-password` |
| One-time code | `one-time-code` |
| Credit card | `cc-number`, `cc-exp`, `cc-csc` |

```html
<p><label>Email <input type="email" name="email" autocomplete="username"></label></p>
<p><label>Password <input type="password" name="password" autocomplete="current-password"></label></p>
```

### Mobile Keyboard Hints

Keyboard layouts depend on the device and locale.

| Data Type | input type | Keyboard |
|-----------|------------|----------|
| Email | `email` | @ symbol prominent |
| Phone | `tel` | Numeric pad |
| URL | `url` | .com shortcut |
| Number | `inputmode="numeric"` | Number pad (use for codes, not quantities) |
| Search | `search` | Search icon on keyboard |

---

## Measure performance

1. Record the route, build, viewport, device, authentication, data, cache, and network conditions. Separate the project’s budgets for navigation, feedback, or requests from [Core Web Vitals](https://web.dev/articles/vitals).
2. Capture a reload trace and representative interactions. Repeat under the same conditions. Use lab results to diagnose. Report missing measurements as unknown. Total Blocking Time cannot substitute for INP.
3. Inspect the [LCP element](https://web.dev/articles/lcp) and request chain for server latency, late discovery, or render delay. Avoid lazy-loading the LCP image. Trace layout shifts to late content, image dimensions, or font swaps. Trace slow interactions to input delay, handler work, or presentation delay.
4. Rank supported findings by impact. Name the element, interaction, resource, or source line and distinguish measured costs from estimates. If changes are requested, retest under the same conditions and report regressions as well as gains.

For each metric, report value, data source, sample period, device segment, and evidence. A field pass requires all three good thresholds at the 75th percentile of real-user visits, evaluated separately for mobile and desktop. A single trace cannot establish a field pass.

| Metric | Good |
| --- | --- |
| Largest Contentful Paint (LCP) | ≤ 2.5 s |
| Interaction to Next Paint (INP) | ≤ 200 ms |
| Cumulative Layout Shift (CLS) | ≤ 0.1 |

### List Virtualization

Profile a representative list before adding virtualization. Consider pagination when keyboard traversal, find-in-page, or printing requires access to offscreen items. Test focus, scrolling, and zoom with real row content.

This fixed-height example uses [react-window v2](https://github.com/bvaughn/react-window#list) for short, single-line names. The scroll region has a name and a tab stop so users can scroll it by keyboard. Keep the installed API in [v1 projects](https://github.com/bvaughn/react-window/blob/1.8.11/src/index.js). Use measured heights or another layout when names can wrap.

```jsx
import { List } from 'react-window';

function Row({ index, style, ariaAttributes, items }) {
  return <div style={style} {...ariaAttributes}>{items[index].name}</div>;
}

export function Results({ items }) {
  return (
    <List aria-label="Results" tabIndex={0}
          rowComponent={Row} rowCount={items.length} rowHeight={50}
          rowProps={{ items }} style={{ height: 400 }} />
  );
}
```

### Heavy Visual Effects

Canvas, WebGL, particle systems, and procedural texture require:

| Requirement | Implementation |
|-------------|----------------|
| Lazy initialization | Start only when the surface is visible (`IntersectionObserver`) |
| Reduced mode | Static fallback under `prefers-reduced-motion` and on low-end devices |
| GPU-friendly animation | Animate `transform` and `opacity`, not layout properties |
| Teardown | Cancel loops and release contexts when the surface unmounts |

Do not enable these by default on a first paint path.

### Resource Hints

Use only hints supported by the trace. Match the eventual URL, resource type, and credentials mode. Avoid speculative requests for private or state-changing routes.

```html
<!-- Preconnect to critical origins -->
<link rel="preconnect" href="https://api.example.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />

<!-- Prefetch next likely navigation -->
<link rel="prefetch" href="/about" />

<!-- Preload critical resources -->
<link rel="preload" href="/fonts/Inter.woff2" as="font" type="font/woff2" crossorigin />
```

---

## Copywriting for UI

### Button Labels

| Pattern | Example | Why |
|---------|---------|-----|
| Verb + noun | "Save changes" | Clear action |
| Specific action | "Send invitation" | Not generic "Submit" |
| Consequences clear | "Delete account" | User understands impact |

**Avoid:**
- "Submit" (generic)
- "Click here" (no context)
- "OK" or "Cancel" when the outcome would be ambiguous

### Error Messages

| Component | Content |
|-----------|---------|
| What happened | "Email address is invalid" |
| How to fix | "Enter an email like name@example.com" |

```html
<div role="alert" class="text-error">
  <strong>Email address is invalid.</strong>
  Enter an email like name@example.com.
</div>
```

### Failure And Recovery States

Every surface accounts for its failure paths. Silent failures and default browser error states are not acceptable output.

| Path | Required behavior |
|------|-------------------|
| Network failure or offline | Preserve input and explain recovery. Check the outcome before retrying a write |
| Partial or delayed data | Show what loaded, mark what did not, keep layout dimensions stable |
| Slow response | Show progress, reserve space, and prevent duplicate submissions |
| User error | Name the problem and the fix in the same message, keep the user in place |
| Destructive action | Confirm with consequences stated, or provide undo |
| Empty by design | Explain why it is empty and what action fills it |

Failure states are designed, not defaulted. They carry the same typography, palette, spacing, and voice as the rest of the interface, and stay informative without becoming verbose.

### Confirmation Dialogs

| Pattern | Example |
|---------|---------|
| Action-specific title | "Delete this project?" not "Are you sure?" |
| Consequences stated | "This will permanently delete 24 files." |
| Primary = destructive | "Delete project" button, not "Yes" |
| Secondary = safe | "Keep project" or "Cancel" |

---

## Checklist

Before shipping, verify:

- [ ] All interactive elements keyboard-accessible
- [ ] Focus indicators visible (3:1 contrast)
- [ ] Pointer target size, spacing, and applicable exceptions checked
- [ ] `prefers-reduced-motion` honored
- [ ] Native form submission and multiline editing tested
- [ ] `autocomplete` attributes set for credentials
- [ ] Project performance budgets measured under recorded conditions
- [ ] Large lists profiled and tested with keyboard and zoom
- [ ] Error messages include resolution guidance
- [ ] Offline, partial-data, and empty states designed on brand
- [ ] Heavy visual effects lazy-initialized with a reduced fallback
