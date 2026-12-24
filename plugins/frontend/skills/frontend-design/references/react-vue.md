# React & Vue Frontend Patterns

## React Components

**Design tokens as props:**

```jsx
function Button({ variant = 'primary', size = 'md', children }) {
  const variants = {
    primary: 'bg-brand text-white hover:bg-brand/90',
    ghost: 'bg-transparent border border-brand text-brand hover:bg-brand/10',
    brutal: 'bg-black text-white border-2 border-black hover:translate-x-1 hover:-translate-y-1 shadow-brutal',
  };

  return (
    <button className={cn(variants[variant], sizes[size])}>
      {children}
    </button>
  );
}
```

## Motion Animations

**Staggered list reveal:**

```jsx
import { motion } from "motion/react";

function StaggeredList({ items }) {
  return (
    <motion.ul
      initial="hidden"
      animate="visible"
      variants={{
        visible: { transition: { staggerChildren: 0.1 } }
      }}
    >
      {items.map((item) => (
        <motion.li
          key={item.id}
          variants={{
            hidden: { opacity: 0, y: 20 },
            visible: { opacity: 1, y: 0 }
          }}
        >
          {item.content}
        </motion.li>
      ))}
    </motion.ul>
  );
}
```

**Page transitions:**

```jsx
import { AnimatePresence, motion } from "motion/react";

// pageKey must change with the page, for example the route path.
function PageWrapper({ pageKey, children }) {
  return (
    <AnimatePresence mode="wait">
      <motion.div
        key={pageKey}
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        exit={{ opacity: 0, y: -20 }}
        transition={{ duration: 0.3 }}
      >
        {children}
      </motion.div>
    </AnimatePresence>
  );
}
```

## Vue Composition API

**Entrance animation:**

```vue
<script setup>
import { ref, onMounted } from 'vue';

const isVisible = ref(false);

onMounted(() => {
  requestAnimationFrame(() => {
    isVisible.value = true;
  });
});
</script>

<template>
  <Transition name="fade-up">
    <div v-if="isVisible" class="hero">
      <slot />
    </div>
  </Transition>
</template>

<style>
.fade-up-enter-active { transition: all 0.6s ease-out; }
.fade-up-enter-from { opacity: 0; transform: translateY(20px); }
</style>
```

## Vue TransitionGroup

**Staggered list:**

```vue
<TransitionGroup name="stagger" tag="ul">
  <li v-for="(item, index) in items" :key="item.id" :style="{ '--i': index }">
    {{ item.name }}
  </li>
</TransitionGroup>

<style>
.stagger-enter-active {
  transition: all 0.4s ease-out;
  transition-delay: calc(var(--i) * 0.1s);
}
.stagger-enter-from {
  opacity: 0;
  transform: translateX(-20px);
}
</style>
```

## Tailwind Configuration

```css
@import "tailwindcss";
@theme {
  --font-display: "Clash Display", sans-serif;
  --font-body: "Satoshi", sans-serif;
  --color-brand: #ff3366;
  --color-surface: #0a0a0a;
  --color-surface-elevated: #1a1a1a;
  --animate-fade-in-up: fadeInUp 0.6s ease-out forwards;

  @keyframes fadeInUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
  }
}
```

For a v3 project, keep its existing `tailwind.config.js`.

**Avoid Tailwind's default color palette.** Create custom colors matching your aesthetic.
