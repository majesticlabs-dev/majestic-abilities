# UI Implementation Constraints

Use these as design starting points. Follow the product's existing type scale, writing conventions, layout direction, and component system. Check actual content, zoom, and supported locales.

## Typography System

### Vertical Rhythm

- **Small headlines**: 8-12px gap to related text (tight connection)
- **Large titles**: Increase spacing for visual balance
- **Paragraph spacing**: Use font-size value, not just line breaks

### Line Heights

| Context | Line Height | Reason |
|---------|-------------|--------|
| Standard paragraphs | 1.5× font size | Optimal breathing room |
| Large headlines | 1.0-1.2× | Tighter for visual cohesion |

### Readability Constraints

- Try 50–70 characters for prose and adjust for the typeface and language
- **Baseline alignment**: Align different font sizes to baseline, not vertical center

### Text Cases

| Case | When to Use |
|------|-------------|
| Sentence case | Complete thoughts, sentences |
| Title Case | Buttons, short titles |
| UPPERCASE | Small titles only (appears larger than sentence case) |

---

## Color & Accessibility

### HSB Color Model

Use the project’s token format. Hue, saturation, and brightness can help explore variants.

**Creating Rich Darks:**
```
WRONG: Add black to darken
RIGHT: Increase saturation + decrease brightness
```

**Interface Grays:**
- True gray = 0% saturation
- Professional grays have small saturation amounts ("cool" or "warm" feel)

### WCAG Accessibility

[WCAG AA text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) requires 4.5:1 for normal text, including placeholders, and 3:1 for large text (18 pt regular or 14 pt bold and up), subject to the stated exceptions. Measure actual rendered colors, including transparency. [Required visual information](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) for active controls, states, and custom focus indicators needs 3:1 against adjacent colors.

**When white text fails contrast:**
- Flip it: Use darker text on lighter background version of that color

### Dark Mode Execution

| Rule | Reason |
|------|--------|
| Avoid #FFFFFF on #000000 | Causes "bleeding" and blur |
| Reduce saturation | High saturation "shakes" on dark backgrounds |
| Lighter = closer | Convey elevation with lighter grays, not shadows |

---

## Visual Depth & Layout

### Light Source Consistency

Emulate a single light source (usually from above):

- **Raised elements**: Top border or inner shadow on buttons
- **Shadows**: Larger shadows = more focus, feels closer

### Flat Design Depth

Use lighter shades for elements that should appear "raised" or closer.

### Overlapping

Most effective depth technique - suggests layers without relying on shadows.

### Grid System

**Implicit grid over rigid 12-column:**
- Use systematic negative space between elements
- Avoids resize failures of fixed column grids

### Dashboard Layouts

- Sidebars: Fixed width optimized for content
- Main content: Flex to fill remaining space

---

## Form Components

### Labels

- Keep short and descriptive
- Always visible (never hide on input)
- Keep each label with its input when the form wraps. Try top-aligned labels in narrow layouts

### Placeholders

**Only for example data.** Never use as labels:
- Disappear when typing
- Strain user's short-term memory

### Input States

Design for ALL states:

| State | Visual Treatment |
|-------|------------------|
| Inactive | Default appearance |
| Hover | Subtle highlight |
| Focused | Colorful border |
| Error | Describe the problem and fix in text associated with the field |
| Validated | Indicate success in text when confirmation is useful |

### Selection Controls

| Control | When to Use |
|---------|-------------|
| Radio buttons | Mutually exclusive (select ONE) |
| Checkboxes | One or many independent choices |
| Toggles | Binary On/Off with immediate effect |

### Logical Sizing

Match input width to expected data:
- Short field for postcodes
- Full width for addresses

---

## Buttons & Navigation

### Action Hierarchy

| Level | Style |
|-------|-------|
| Primary | Solid, high-contrast |
| Secondary | Outlines or lower-contrast backgrounds |
| Tertiary | Styled like links |

### Button Rules

**Padding:**
```
Horizontal ≥ 2× Vertical
Example: 16px top/bottom, 32px left/right
```

**Touch Targets:**
- Check [pointer target size and spacing](web-interface-standards.md#touch-targets) on all devices.

**Placement:**
- Right side = progression (Next, Submit)
- Left side = regression (Back, Cancel)

### Mobile Navigation

- Use labels WITH icons in tab bars (icons alone are ambiguous)
- Aim for 44 × 44 CSS pixels for touch comfort

---

## Data Tables

### Readability

- Test dense rows with realistic data and enlarged text. Keep headers and values associated.

### Alignment

| Data Type | Alignment | Reason |
|-----------|-----------|--------|
| Numeric | Right-align | Quick value comparison |
| Text | Left-align | Natural reading |
| Headers | Match data below | Visual consistency |

### Efficiency Techniques

**Condensed subtext:**
```
John Smith
john@example.com  ← smaller font, same column
```

### Sticky Headers

Anchor headers at top during scroll - maintains context in large datasets.
