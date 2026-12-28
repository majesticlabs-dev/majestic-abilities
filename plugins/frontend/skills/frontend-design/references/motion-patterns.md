# Motion Design Patterns

Purposeful animation that enhances UX without becoming decorative noise.

## Core Principles

| Principle | Implementation |
|-----------|----------------|
| **Orchestration** | Stagger reveals in logical sequence |
| **Purpose** | Every animation communicates something |
| **Restraint** | High-impact moments > scattered micro-interactions |
| **Performance** | Prefer `transform` and `opacity` and profile the result |

---

## Scroll-Triggered Reveals

Render content visible by default. Run this after the elements exist. [Intersection Observer](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API) with the default threshold can trigger even for a section taller than the viewport. Disconnect the observer on teardown in a component.

```javascript
if ('IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('entered');
      observer.unobserve(entry.target);
    }
  });
  document.querySelectorAll('.scroll-reveal').forEach(el => observer.observe(el));
}
```

Opt into movement only when the user [hasn't requested reduction](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion). With no script, observer, or animation support, the content stays in its final position.

```css
@media (prefers-reduced-motion: no-preference) {
  .scroll-reveal.entered {
    animation: enter-section 240ms ease-out;
  }

  @keyframes enter-section {
    from { transform: translateY(12px); }
    to { transform: translateY(0); }
  }
}
```

---

## Hover Interactions

### Underline Reveal

```css
.link {
  position: relative;
}

.link::after {
  content: '';
  position: absolute;
  bottom: -2px;
  left: 0;
  width: 100%;
  height: 2px;
  background: var(--color-accent, currentColor);
  transform: scaleX(0);
  transform-origin: right;
}

@media (prefers-reduced-motion: no-preference) {
  .link::after { transition: transform 0.2s ease-out; }
}

.link:is(:hover, :focus-visible)::after {
  transform: scaleX(1);
  transform-origin: left;
}
```

---

## Transition Timing Reference

| Interaction | Duration | Easing |
|-------------|----------|--------|
| Hover states | 200-300ms | ease-out |
| Page reveals | 500-700ms | ease-out |
| Modal open/close | 300-400ms | ease-out |
| Tooltips | 150ms | ease |
| Color/opacity | 200ms | ease |
| Layout shifts | 300ms | ease-in-out |

---

## Anti-Patterns

| Avoid | Why |
|-------|-----|
| Bouncy/elastic timing | Feels amateurish, distracting |
| Hover effects everywhere | Creates visual noise |
| Long durations (>1s) | Tests user patience |
| Expensive work on every scroll event | Can delay input and drop frames |
| Animating `width`/`height` | Causes layout thrashing |

---

## Verify Rendered Motion

1. Record the viewport, initial state, triggering action, and expected sequence. For a replayable scene, use the same test clock and random seed across comparisons when available.
2. Inspect rendered frames at the start, an important intermediate moment, and the settled state. Capture the same timestamp or scroll position on each pass. For canvas and WebGL, examine the rendered pixels directly. DOM state alone cannot show clipping or a blank frame.
3. Play the interaction at normal speed to check pacing, interruptions, and jumps. Repeat with reduced motion enabled and confirm the final state and controls remain reachable.
4. After a correction, replay the same input and compare the same frames. Report any state that could not be reproduced. Frame captures alone cannot establish real-time smoothness.

---

## Performance Checklist

- [ ] Check frame times during animation
- [ ] Use `will-change` sparingly (not on everything)
- [ ] Prefer CSS animations over JS where possible
- [ ] Test on low-powered devices
- [ ] Respect `prefers-reduced-motion`
