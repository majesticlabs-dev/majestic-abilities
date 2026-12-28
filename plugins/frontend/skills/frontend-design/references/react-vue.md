# React and Vue frontend patterns

Use the project's installed versions and design tokens. These examples are separate modules.

## React controls

Keep native button behavior, pass through handlers and accessibility attributes, and opt into form submission explicitly.

```jsx
export function Button({ variant = 'primary', type = 'button', className = '', ...props }) {
  const style = variant === 'primary'
    ? 'bg-brand text-white'
    : 'border border-brand text-brand';

  return (
    <button type={type} className={`min-h-11 px-4 rounded-md disabled:opacity-60 enabled:hover:underline ${style} ${className}`}
            {...props} />
  );
}
```

## Motion for React

Use [`useReducedMotion`](https://motion.dev/docs/react-use-reduced-motion) and [`AnimatePresence`](https://motion.dev/docs/react-animate-presence) from `motion/react`. Keep initial content visible during server rendering. Use stable keys and opt into movement only when motion is allowed.

```jsx
import { AnimatePresence, motion, useReducedMotion } from 'motion/react';

export function StaggeredList({ items }) {
  const reduce = useReducedMotion();
  return (
    <ul>
      <AnimatePresence initial={false}>
        {items.map((item, index) => (
          <motion.li
            key={item.id}
            initial={reduce ? false : { y: 8 }}
            animate={{ y: 0 }}
            transition={reduce ? { duration: 0 } : { duration: 0.2, delay: Math.min(index, 4) * 0.04 }}
          >
            {item.content}
          </motion.li>
        ))}
      </AnimatePresence>
    </ul>
  );
}
```

For a page transition, pass the current route identity as `pageKey`. With `mode="wait"`, focus the new content after it mounts.

```jsx
import { AnimatePresence, motion, useReducedMotion } from 'motion/react';

export function PageWrapper({ pageKey, children }) {
  const reduce = useReducedMotion();
  if (reduce) return <div key={pageKey}>{children}</div>;

  return (
    <AnimatePresence initial={false} mode="wait">
      <motion.div
        key={pageKey}
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        transition={{ duration: 0.15 }}
      >
        {children}
      </motion.div>
    </AnimatePresence>
  );
}
```

## Vue 3 transitions

Use [`Transition` with `appear`](https://vuejs.org/guide/built-ins/transition.html#transition-on-appear) for an optional entrance. Keep the slot in the initial markup.

```vue
<template>
  <Transition name="hero" appear>
    <div class="hero"><slot /></div>
  </Transition>
</template>

<style scoped>
@media (prefers-reduced-motion: no-preference) {
  .hero-enter-active { transition: transform 0.24s ease-out; }
  .hero-enter-from { transform: translateY(12px); }
}
</style>
```

Use [`TransitionGroup`](https://vuejs.org/guide/built-ins/transition-group.html) for inserted rows. Cap delays so late items remain responsive.

```vue
<script setup>
defineProps({ items: { type: Array, required: true } })
</script>

<template>
  <TransitionGroup name="stagger" tag="ul">
    <li v-for="(item, index) in items" :key="item.id" :style="{ '--i': Math.min(index, 4) }">
      {{ item.name }}
    </li>
  </TransitionGroup>
</template>

<style scoped>
@media (prefers-reduced-motion: no-preference) {
  .stagger-enter-active {
    transition: transform 0.2s ease-out;
    transition-delay: calc(var(--i) * 0.04s);
  }
  .stagger-enter-from { transform: translateX(-8px); }
}
</style>
```

## Tailwind CSS

Use [theme variables in v4](https://tailwindcss.com/docs/theme) and apply optional motion with [`motion-safe:animate-fade-in-up`](https://tailwindcss.com/docs/hover-focus-and-other-states#prefers-reduced-motion). Keep the existing configuration for v3 projects.

```css
@import "tailwindcss";
@theme {
  --font-display: "Clash Display", sans-serif;
  --font-body: "Satoshi", sans-serif;
  --color-brand: #9f1239;
  --color-surface: #0a0a0a;
  --color-surface-elevated: #1a1a1a;
  --animate-fade-in-up: fadeInUp 0.24s ease-out;

  @keyframes fadeInUp {
    from { opacity: 0.8; transform: translateY(8px); }
    to { opacity: 1; transform: translateY(0); }
  }
}
```

The button colors above assume a light surface. Verify text, border, hover, and focus contrast against the actual background. Declaring a font family does not load the font.
