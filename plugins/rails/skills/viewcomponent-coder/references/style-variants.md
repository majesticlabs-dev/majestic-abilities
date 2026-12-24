# Style Variants DSL

Comprehensive guide to ViewComponentContrib::StyleVariants - a powerful DSL for managing CSS classes in ViewComponents, inspired by [Tailwind Variants](https://www.tailwind-variants.org/) and [CVA](https://cva.style/).

## Table of Contents
- [Basic Usage](#basic-usage)
- [Variants](#variants)
- [Compound Variants](#compound-variants)
- [Boolean Variants](#boolean-variants)
- [Multiple Style Sets](#multiple-style-sets)
- [Inheritance Strategies](#inheritance-strategies)
- [TailwindMerge Integration](#tailwindmerge-integration)

## Basic Usage

Include the module and define styles with the `style` DSL:

```ruby
class ButtonComponent < ApplicationViewComponent
  include ViewComponentContrib::StyleVariants

  option :color, default: -> { :primary }
  option :size, default: -> { :md }

  style do
    base { %w[font-medium rounded-full transition-colors] }

    variants {
      color {
        primary { %w[bg-blue-500 text-white hover:bg-blue-600] }
        secondary { %w[bg-gray-500 text-white hover:bg-gray-600] }
        danger { %w[bg-red-500 text-white hover:bg-red-600] }
      }
      size {
        sm { "text-sm px-2 py-1" }
        md { "text-base px-4 py-2" }
        lg { "text-lg px-6 py-3" }
      }
    }

    defaults { { color: :primary, size: :md } }
  end
end
```

In the template, call `style()` with variant values:

```erb
<button class="<%= style(color:, size:) %>">
  <%= text %>
</button>
```

## Variants

Variants are named groups of CSS classes that can be toggled based on component options.

### Defining Variants

```ruby
style do
  variants {
    # Each variant group
    color {
      primary { %w[bg-blue-500 text-white] }
      secondary { %w[bg-gray-200 text-gray-800] }
      ghost { %w[bg-transparent text-gray-600] }
    }

    size {
      xs { "text-xs px-1.5 py-0.5" }
      sm { "text-sm px-2 py-1" }
      md { "text-base px-4 py-2" }
      lg { "text-lg px-6 py-3" }
      xl { "text-xl px-8 py-4" }
    }

    rounded {
      none { "rounded-none" }
      sm { "rounded-sm" }
      md { "rounded-md" }
      lg { "rounded-lg" }
      full { "rounded-full" }
    }
  }
end
```

### Using Variants

```erb
<%# Using component options directly with Ruby 3.1+ shorthand %>
<button class="<%= style(color:, size:, rounded:) %>">

<%# Explicit values %>
<button class="<%= style(color: :primary, size: :lg, rounded: :full) %>">

<%# Partial - uses defaults for unspecified %>
<button class="<%= style(size: :sm) %>">
```

## Compound Variants

Apply additional classes when multiple variant conditions match:

```ruby
style do
  variants {
    color {
      primary { %w[bg-blue-500 text-white] }
      danger { %w[bg-red-500 text-white] }
    }
    size {
      sm { "text-sm" }
      lg { "text-lg" }
    }
    outline {
      yes { "bg-transparent border-2" }
      no { "" }
    }
  }

  # Single compound
  compound(size: :lg, color: :primary) { "uppercase tracking-wide" }

  # Multiple compounds
  compound(color: :danger, outline: :yes) { "border-red-500 text-red-500" }
  compound(color: :primary, outline: :yes) { "border-blue-500 text-blue-500" }
end
```

## Boolean Variants

Boolean options are automatically converted to `:yes` / `:no` values:

```ruby
class ButtonComponent < ApplicationViewComponent
  include ViewComponentContrib::StyleVariants

  option :disabled, default: -> { false }
  option :loading, default: -> { false }

  style do
    variants {
      disabled {
        yes { "opacity-50 cursor-not-allowed pointer-events-none" }
        no { "cursor-pointer" }
      }
      loading {
        yes { "animate-pulse" }
        no { "" }
      }
    }
  end
end
```

```erb
<%# Pass boolean directly - converted to :yes/:no automatically %>
<button class="<%= style(disabled:, loading:) %>" <%= "disabled" if disabled %>>
  <%= loading ? "Loading..." : text %>
</button>
```

## Multiple Style Sets

Define multiple named style sets for different elements:

```ruby
class CardComponent < ApplicationViewComponent
  include ViewComponentContrib::StyleVariants

  option :variant, default: -> { :default }

  # Default style set (unnamed)
  style do
    base { %w[rounded-lg shadow-md overflow-hidden] }
    variants {
      variant {
        default { "bg-white" }
        elevated { "bg-white shadow-xl" }
        bordered { "bg-white border border-gray-200" }
      }
    }
  end

  # Named style set for header
  style :header do
    base { %w[px-6 py-4 border-b] }
    variants {
      variant {
        default { "border-gray-200" }
        elevated { "border-gray-100" }
        bordered { "border-gray-200 bg-gray-50" }
      }
    }
  end

  # Named style set for body
  style :body do
    base { "px-6 py-4" }
  end

  # Named style set for footer
  style :footer do
    base { %w[px-6 py-4 border-t border-gray-200 bg-gray-50] }
  end
end
```

```erb
<div class="<%= style(variant:) %>">
  <% if header %>
    <div class="<%= style(:header, variant:) %>">
      <%= header %>
    </div>
  <% end %>

  <div class="<%= style(:body) %>">
    <%= content %>
  </div>

  <% if footer %>
    <div class="<%= style(:footer) %>">
      <%= footer %>
    </div>
  <% end %>
</div>
```

## Inheritance Strategies

A child's `style do` replaces the parent set. Inside it use `variants(strategy: :merge) do ... end` to deep-merge into parent variants (overrides only the named values), or `strategy: :extend` to merge by variant group (a redeclared group replaces that group). `base`, `defaults` and compounds are redeclared in the child.

The set name derives from the class name. To share one, name it explicitly in parent and child, and use the parent's own default name (`:button` for `ButtonComponent`): `:merge` and `:extend` read the parent's default-named set.

```ruby
class ButtonComponent < ApplicationViewComponent
  include ViewComponentContrib::StyleVariants

  style :button do
    variants {
      color { primary { "bg-blue-500" } }
      size { md { "px-4" } }
    }
  end
end

class DangerButtonComponent < ButtonComponent
  style :button do
    variants(strategy: :merge) do
      color { primary { "bg-red-500" } }
    end
  end
end
```

Call it as `style(:button, color:, size:)`.

## TailwindMerge Integration

Use postprocessing to resolve conflicting Tailwind classes with [tailwind_merge](https://github.com/gjtorikian/tailwind_merge):

```ruby
# app/components/application_view_component.rb
class ApplicationViewComponent < ViewComponentContrib::Base
  extend Dry::Initializer
  include ViewComponentContrib::StyleVariants

  TAILWIND_MERGER = TailwindMerge::Merger.new
  style_config.postprocess_with { |classes| TAILWIND_MERGER.merge(classes.join(" ")) }
end
```

Now conflicting classes are automatically resolved:

```ruby
style do
  base { %w[p-4 bg-blue-500] }

  variants {
    size {
      lg { "p-8" }  # Will override base p-4
    }
    color {
      red { "bg-red-500" }  # Will override base bg-blue-500
    }
  }
end
```

```erb
<%# Without TailwindMerge: "p-4 bg-blue-500 p-8 bg-red-500" (conflicting) %>
<%# With TailwindMerge: "p-8 bg-red-500" (resolved) %>
<div class="<%= style(size: :lg, color: :red) %>">
```
