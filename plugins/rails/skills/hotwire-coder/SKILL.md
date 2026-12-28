---
name: hotwire-coder
description: "Hotwire and Stimulus features: Turbo Drive, Frames, Streams, morphing, and controllers that survive Turbo navigation."
---

# Hotwire Coder

## Turbo Drive

### Selective Opt-Out

```erb
<%= link_to "Download PDF", report_path(format: :pdf), data: { turbo: false } %>
<%= form_with model: @legacy, data: { turbo: false } do |f| %>
```

### Form Submissions

```ruby
def create
  @post = Post.new(post_params)
  @post.save ? redirect_to(@post, notice: "Created!", status: :see_other) : render(:new, status: :unprocessable_entity)
end
```

## Turbo Frames

Lazy frames load with `src` and `loading="lazy"`. See `references/lazy-loading.md` for placeholder and pagination rules.

## Turbo Streams

### Stream Actions

```erb
<%= turbo_stream.append "comments" do %><%= render @comment %><% end %>
<%= turbo_stream.replace dom_id(@post) do %><%= render @post %><% end %>
<%= turbo_stream.remove dom_id(@comment) %>
```

### HTTP Stream Responses

```ruby
def create
  @comment = @post.comments.create(comment_params)
  respond_to do |format|
    format.turbo_stream  # renders create.turbo_stream.erb
    format.html { redirect_to @post }
  end
end
```

### Real-Time Broadcasts

```ruby
class Comment < ApplicationRecord
  after_create_commit -> {
    broadcast_append_to post, target: "comments", partial: "comments/comment"
  }
  after_update_commit -> { broadcast_replace_to post }
  after_destroy_commit -> { broadcast_remove_to post }
end
```

```erb
<%= turbo_stream_from @post %>
<div id="comments"><%= render @post.comments %></div>
```

> **Note:** Action Cable provides at-most-once delivery, which can lose chunks on reconnection. For resumable streams, persist progress and replay missed events from a cursor or fetch the current snapshot on reconnect. Test a dropped connection and duplicate delivery.

## Turbo 8 Morphing

```erb
<head>
  <meta name="turbo-refresh-method" content="morph">
  <meta name="turbo-refresh-scroll" content="preserve">
</head>
```

```ruby
class Post < ApplicationRecord
  after_update_commit -> { broadcast_refresh_to self }
end
```

Use morphing refreshes for broad CRUD-ish pages where a server-rendered page refresh is simpler than manually coordinating many stream targets. For small, localized updates, targeted stream actions are still clearer.

## Realtime Architecture

Default to Turbo Streams for DOM changes. Add custom Action Cable channels only for small ephemeral signals such as presence, typing, or unread pings where rendering HTML would be wasteful.

Every stream name is an authorization boundary. Scope broadcasts by the tenant, account, room, or user that is allowed to see the update:

```ruby
broadcast_replace_to [ account, :cards ], target: dom_id(card)
broadcast_append_to [ user, :notifications ], target: "notifications"
```

Broadcast callbacks run outside the request context. Pass explicit locals to partials and avoid helpers that depend on controller instance variables or request-only state.

## Common Patterns

### Modal Pattern

```erb
<%= link_to "New Post", new_post_path, data: { turbo_frame: "modal" } %>
<turbo-frame id="modal"></turbo-frame>
```

A redirect after a form inside a frame is loaded into that frame; if the target lacks it you get Content missing. Respond with a turbo stream, or set `data-turbo-frame="_top"`.

### Infinite Scroll

```erb
<%# posts/index.html.erb; @page responds to number and next (adapt to the app's paginator) %>
<turbo-frame id="posts_page_<%= @page.number %>" target="_top">
  <%= render @posts %>
  <% if @page.next %>
    <turbo-frame id="posts_page_<%= @page.next %>" target="_top" src="<%= posts_path(page: @page.next) %>" loading="lazy">
      <p>Loading more...</p>
    </turbo-frame>
  <% end %>
</turbo-frame>
```

Each response is a `<turbo-frame id="posts_page_N">` holding that page's posts plus the next lazy frame, `posts_page_N+1`. Set `target="_top"` on **each lazy frame** so links on later pages also open the full page. [Turbo keeps the requesting frame](https://turbo.hotwired.dev/handbook/frames) and replaces its contents, so attributes on the response wrapper do not carry over.

## Anti-Patterns

| Anti-Pattern | Problem | Solution |
|--------------|---------|----------|
| Mismatched frame IDs | Silent failures | Validate IDs match |
| Missing status codes | Turbo ignores response | Use 422/303 correctly |
| Request-dependent partials in broadcasts | No current_user/request in the render | Pass explicit locals |
| Tenant-unscoped stream names | Cross-account data leaks | Include tenant/user context in stream names |
| Action Cable for rendered HTML | Duplicates Turbo Streams | Broadcast server-rendered streams instead |
| Stimulus selectors for dynamic content | Misses broadcast-inserted elements | Use targets, values, and target callbacks |

## Stimulus with Turbo

Controllers connect and disconnect repeatedly; release in `disconnect()` everything acquired in `connect()`. Prefer `data-action` with `@window`/`@document` over `addEventListener`; if binding manually, store the bound function and remove it. Tear down DOM-mutating widgets on `turbo:before-cache`. Configure through values and classes; communicate with `dispatch` or outlets.

```js
connect() {
  this.boundResize = this.resize.bind(this)
  window.addEventListener("resize", this.boundResize, { passive: true })
}

disconnect() {
  window.removeEventListener("resize", this.boundResize)
}
```

```js
connect() {
  this.beforeCache = () => this.teardown()
  document.addEventListener("turbo:before-cache", this.beforeCache)
}

disconnect() {
  document.removeEventListener("turbo:before-cache", this.beforeCache)
}
```

When a controller shows or hides content, update `aria-expanded`, `aria-selected`, or `aria-hidden` in the same callback. Put click actions on a `<button>`, not a `<div>` or `<span>`.

```js
import { Controller } from "@hotwired/stimulus"

export default class extends Controller {
  static targets = ["button", "content"]
  static values = { open: Boolean }

  toggle() { this.openValue = !this.openValue }

  openValueChanged() {
    this.contentTarget.classList.toggle("hidden", !this.openValue)
    this.buttonTarget.setAttribute("aria-expanded", this.openValue)
  }
}
```

```erb
<div data-controller="toggle">
  <button type="button" data-toggle-target="button" data-action="toggle#toggle" aria-expanded="false">Details</button>
  <div data-toggle-target="content" class="hidden">...</div>
</div>
```

## Debugging

```javascript
document.addEventListener("turbo:frame-missing", (e) => console.error("Frame not found:", e.detail.response))
```

## Output Format

When implementing Hotwire features, provide:

1. **Controller** - Actions with proper response handling
2. **Views** - HTML/ERB with frames and streams
3. **Model** - Broadcast callbacks if real-time needed
4. **JavaScript** - Stimulus controllers if needed
