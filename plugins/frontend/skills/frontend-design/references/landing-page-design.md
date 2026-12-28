# Landing Page Visual Design

Match the product's visual system and the visitor's primary task. Treat the layouts and effects below as options.

## Pre-Code Checklist

1. Identify the audience, the primary action, and the approved direction. For a new identity, see [art direction](art-direction.md).
2. Choose type, color, and interaction patterns that support that action. Keep essential copy and actions available by keyboard and touch, with motion disabled, and when scripts fail.
3. Use verified claims, metrics, pricing, testimonials, and authorized logos. Omit unsupported proof. Label synthetic data clearly in prototypes and exclude it from production.

---

## Section-by-Section Design

### 1. Hero Section

**Visual hierarchy:**

| Element | Treatment |
|---------|-----------|
| Headline | Largest text, display font, high contrast |
| Subheadline | 60% headline size, muted color |
| CTA | Bold accent color, generous padding |
| Trust signals | Small, grouped, subtle |

**Interactive hook ideas:**

- **Live demo preview**: Embedded product interaction
- **Cursor-following effect**: Subtle parallax on hero image
- **Typing animation**: Dynamic headline reveal
- **Counter/stat**: Animated numbers on scroll

**Hero layout patterns:**

```
┌──────────────────────────────────────┐
│  [Logo]                    [Nav CTA] │
├──────────────────────────────────────┤
│                                      │
│   HEADLINE                           │
│   Subtext goes here                  │
│                                      │
│   [Primary CTA]  [Secondary]         │
│                                      │
│   ○ ○ ○ ○ ○  Trust logos             │
└──────────────────────────────────────┘

Alternative: Split layout
┌─────────────────┬────────────────────┐
│                 │                    │
│  HEADLINE       │    [Product        │
│  Subtext        │     Visual]        │
│                 │                    │
│  [CTA]          │                    │
└─────────────────┴────────────────────┘
```

---

### 2. Problem/Solution Narrative

**Scroll-triggered storytelling:**

- Reveal problem statements one at a time
- Use parallax for depth on background elements
- Animate stats/numbers when they enter viewport

**Visual techniques:**

| Technique | Implementation |
|-----------|----------------|
| Before/After | Split view with slider |
| Pain visualization | Dark imagery → bright solution |
| Timeline | Horizontal scroll or sticky sections |
| Scenario cards | Disclosure button for additional detail |

---

### 3. Product Showcase

**Demo preview patterns:**

```css
.product-frame {
  background: linear-gradient(135deg, #1a1a2e 0%, #0a0a0f 100%);
  border-radius: 16px;
  padding: 24px;
  box-shadow:
    0 0 0 1px rgba(255, 255, 255, 0.1),
    0 20px 40px rgba(0, 0, 0, 0.4);
}

.product-screen {
  border-radius: 8px;
  overflow: hidden;
  position: relative;
}

/* Reflection effect */
.product-screen::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(
    135deg,
    rgba(255, 255, 255, 0.1) 0%,
    transparent 50%
  );
  pointer-events: none;
}
```

**Technical credibility indicators:**

- Code snippets with syntax highlighting
- API response examples
- Architecture diagrams
- Performance metrics badges

---

### 4. Social Proof Section

**Testimonial card pattern:**

```css
.testimonial {
  display: grid;
  gap: 16px;
  padding: 32px;
  background: var(--surface-elevated);
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.05);
}

.testimonial-quote {
  font-size: 1.125rem;
  line-height: 1.6;
  font-style: italic;
}

.testimonial-author {
  display: flex;
  align-items: center;
  gap: 12px;
}

.testimonial-avatar {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  object-fit: cover;
}
```

**Customer grid with hover states:**

- 4-6 logos in row
- Grayscale by default, color on hover
- Subtle scale transform on hover

```css
.customer-logo {
  filter: grayscale(1) opacity(0.6);
}

.customer-logo:hover { filter: none; }

@media (prefers-reduced-motion: no-preference) {
  .customer-logo { transition: filter 0.3s, transform 0.3s; }
  .customer-logo:hover { transform: scale(1.05); }
}
```

---

### 5. Feature/Differentiator Grid

**Comparison table styling:**

```css
.comparison-table {
  --border-color: rgba(255, 255, 255, 0.1);
}

.comparison-table th {
  text-align: left;
  padding: 16px;
  border-bottom: 2px solid var(--border-color);
  font-weight: 600;
}

.comparison-table td {
  padding: 16px;
  border-bottom: 1px solid var(--border-color);
}

/* Highlight "us" column */
.comparison-table td:nth-child(2) {
  background: rgba(var(--accent-rgb), 0.05);
}

/* Include visible text such as “Included” alongside decorative icons. */
.check, .cross { color: currentColor; }
```

---

### 6. Conversion Section

On a dark surface such as `#0a0a0a`, pair the field with a visible label. Recheck contrast if tokens change.

```css
.form-input {
  background: #1a1a1a;
  border: 1px solid #888;
  border-radius: 8px;
  padding: 14px 16px;
  color: #fff;
  transition: border-color 0.2s, box-shadow 0.2s;
}

.form-input:focus-visible {
  outline: 2px solid var(--color-focus, #93c5fd);
  outline-offset: 2px;
  border-color: var(--color-focus, #93c5fd);
}

.form-input::placeholder {
  color: #bdbdbd;
  opacity: 1;
}
```

**Urgency elements (use sparingly):**

| Element | When Appropriate |
|---------|------------------|
| Countdown timer | Genuine deadline (launch, sale end) |
| Limited spots | Real capacity constraint |
| Social proof toast | "X people viewing now" if true |

---

### 7. Footer

**Minimal, sophisticated:**

```css
.footer {
  padding: 64px 0 32px;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
}

.footer-links {
  display: flex;
  gap: 32px;
  flex-wrap: wrap;
}

.footer-link {
  color: rgba(255, 255, 255, 0.6);
  text-decoration: none;
  font-size: 0.875rem;
  transition: color 0.2s;
}

.footer-link:hover {
  color: #fff;
}
```

---

## Typography Pairings

| Aesthetic | Headlines | Body |
|-----------|-----------|------|
| **Tech/Modern** | Space Grotesk, Clash Display | Satoshi, General Sans |
| **Luxury** | Cormorant Garamond, Playfair Display | Source Serif Pro |
| **Brutalist** | JetBrains Mono, IBM Plex Mono | IBM Plex Mono |
| **Playful** | Fredoka, Quicksand | DM Sans |

Check that the chosen host serves each family. Google Fonts does not serve Clash Display, Satoshi, or General Sans, and a combined request can succeed while omitting the missing family.

---

## Single-File Implementation

For self-contained landing pages:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Product Name</title>
  <!-- Use a system fallback or embed an approved font for offline use. -->
  <style>
    /* All CSS here - use CSS custom properties for theming */
    :root { /* colors, fonts, spacing */ }
    /* Component styles */
  </style>
</head>
<body>
  <!-- Semantic HTML5 structure -->
  <header>...</header>
  <main>
    <section id="hero">...</section>
    <section id="problem">...</section>
    <section id="solution">...</section>
    <section id="proof">...</section>
    <section id="cta">...</section>
  </main>
  <footer>...</footer>

  <script>
    // Intersection Observer for scroll reveals
    // Form handling
  </script>
</body>
</html>
```

---

## Related Resources

- `motion-patterns.md` - Animation timing and implementation
- `ui-implementation-guide.md` - Form fields, buttons, typography constraints
