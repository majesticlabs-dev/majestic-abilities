# CSS Polish Tips

Quick wins for accessibility, scroll behavior, and debugging.

## Accessibility Debugging

Use selectors to find candidates for inspection. They cannot determine an accessible name or the purpose of an image.

```css
img:not([alt]) { outline: 3px solid red; }
img[alt=""] { outline: 3px dashed orange; }
```

Use the [WAI decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/) in context. Empty alt text can be correct for decorative or redundant images. An informative image needs a useful equivalent. When an image alone labels a link or button, convey the action or destination. Inspect computed names for controls, including wrapping labels, SVG icons, and `aria-labelledby` references. Test the interaction by keyboard.

## Scroll Behavior

Match the offset to the actual sticky header. Preserve native scroll chaining unless a specific nested surface needs containment.

```css
html {
  /* Account for fixed headers on anchor jumps */
  scroll-padding-top: var(--header-height, 0px);

  /* Smooth anchor navigation */
  scroll-behavior: smooth;
}

/* Respect user preferences */
@media (prefers-reduced-motion: reduce) {
  html {
    scroll-behavior: auto;
  }
}
```

## Focus & Selection

```css
/* Better focus visibility */
:focus-visible {
  outline: 2px solid var(--color-focus, currentColor);
  outline-offset: 2px;
}

/* Custom text selection */
::selection {
  background: var(--color-accent);
  color: var(--color-bg);
}
```

## Performance Hints

Use a trace to verify a bottleneck first. Apply `will-change` only around expensive transitions, then release it. Test containment for clipping of focus indicators and positioned children. Recheck memory and frame timing after the change.

## Defensive CSS

```css
/* Prevent image overflow */
img {
  max-width: 100%;
  height: auto;
}

/* Prevent long words breaking layout */
.text-content {
  overflow-wrap: break-word;
  word-break: break-word;
}
```

## Dark Mode Helpers

```css
/* System preference detection */
@media (prefers-color-scheme: dark) {
  :root {
    --color-bg: #0a0a0a;
    --color-fg: #fafafa;
  }
}

/* Invert images that don't have dark variants */
@media (prefers-color-scheme: dark) {
  img.invertible {
    filter: invert(1) hue-rotate(180deg);
  }
}
```
