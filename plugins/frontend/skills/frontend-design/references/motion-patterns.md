# Motion Design Patterns

Purposeful animation that enhances UX without becoming decorative noise.

## Core Principles

| Principle | Implementation |
|-----------|----------------|
| **Orchestration** | Stagger reveals in logical sequence |
| **Purpose** | Every animation communicates something |
| **Restraint** | High-impact moments > scattered micro-interactions |
| **Performance** | Prefer `transform` and `opacity` (GPU-accelerated) |

---

## Scroll-Triggered Reveals

**Intersection Observer pattern:**

```javascript
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target); // Fire once
      }
    });
  },
  { threshold: 0.2, rootMargin: '0px 0px -50px 0px' }
);

document.querySelectorAll('.scroll-reveal').forEach((el) => {
  observer.observe(el);
});
```

**CSS for scroll reveals:**

```css
.scroll-reveal {
  opacity: 0;
  transform: translateY(30px);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
}

.scroll-reveal.visible {
  opacity: 1;
  transform: translateY(0);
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
  background: var(--color-accent);
  transform: scaleX(0);
  transform-origin: right;
  transition: transform 0.3s ease-out;
}

.link:hover::after {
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
| Animation on scroll position | Performance killer |
| Animating `width`/`height` | Causes layout thrashing |

---

## Verify Rendered Motion

1. Record the viewport, initial state, triggering action, and expected sequence. For a replayable scene, use the same test clock and random seed across comparisons when available.
2. Inspect rendered frames at the start, an important intermediate moment, and the settled state. Capture the same timestamp or scroll position on each pass. For canvas and WebGL, examine the rendered pixels directly. DOM state alone cannot show clipping or a blank frame.
3. Play the interaction at normal speed to check pacing, interruptions, and jumps. Repeat with reduced motion enabled and confirm the final state and controls remain reachable.
4. After a correction, replay the same input and compare the same frames. Report any state that could not be reproduced. Frame captures alone cannot establish real-time smoothness.

---

## Performance Checklist

- [ ] Only animate `transform` and `opacity`
- [ ] Use `will-change` sparingly (not on everything)
- [ ] Prefer CSS animations over JS where possible
- [ ] Test on low-powered devices
- [ ] Respect `prefers-reduced-motion`

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```
