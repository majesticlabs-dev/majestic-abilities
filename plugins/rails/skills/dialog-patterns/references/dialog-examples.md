# Dialog Implementation Examples

## Stimulus Controller (Full Implementation)

```javascript
// app/javascript/controllers/dialog_controller.js
import { Controller } from "@hotwired/stimulus"

export default class extends Controller {
  connect() {
    this.onClose = () => {
      const frame = this.element.closest("turbo-frame#modal")
      if (frame) {
        frame.removeAttribute("src")
        frame.replaceChildren()
      }
    }
    this.element.addEventListener("close", this.onClose)
    this.element.showModal()
  }

  disconnect() {
    this.element.removeEventListener("close", this.onClose)
  }

  close() {
    this.element.close()
  }

  clickOutside(event) {
    if (event.target === this.element) this.close()
  }
}
```

## CSS Styling

```css
/* app/assets/stylesheets/components/dialog.css */
dialog {
  border: none;
  border-radius: 0.5rem;
  padding: 0;
  max-width: 32rem;
  width: 90vw;
  box-shadow: 0 25px 50px -12px rgb(0 0 0 / 0.25);
}

dialog::backdrop {
  background: rgb(0 0 0 / 0.5);
  backdrop-filter: blur(2px);
}

dialog article {
  padding: 1.5rem;
}

dialog header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

body:has(dialog[open]) {
  overflow: hidden;
}
```

### Tailwind Version

```erb
<dialog class="rounded-lg shadow-xl max-w-lg w-[90vw] p-0 backdrop:bg-black/50 backdrop:backdrop-blur-sm"
        data-controller="dialog"
        data-action="click->dialog#clickOutside">
  <!-- content -->
</dialog>
```

## Confirmation Dialog (Full Example)

### View

```erb
<%# app/views/posts/confirm_delete.html.erb %>
<%= turbo_frame_tag :modal do %>
  <dialog data-controller="dialog" data-action="click->dialog#clickOutside" aria-labelledby="delete-post-title">
    <article>
      <h2 id="delete-post-title">Delete Post?</h2>
      <p>Are you sure you want to delete "<%= @post.title %>"? This cannot be undone.</p>
      <footer class="flex gap-2 justify-end mt-4">
        <button data-action="dialog#close" class="btn btn-secondary">Cancel</button>
        <%= button_to "Delete", @post, method: :delete, class: "btn btn-danger", data: { turbo_frame: "_top" } %>
      </footer>
    </article>
  </dialog>
<% end %>
```

The button submits from inside the frame, so it targets `_top`, and the controller answers with `redirect_to posts_path, status: :see_other`.

### Route

```ruby
resources :posts do
  member do
    get :confirm_delete
  end
end
```

### Trigger

```erb
<%= link_to "Delete", confirm_delete_post_path(@post), data: { turbo_frame: :modal } %>
```

## Enhanced Accessibility

```erb
<dialog aria-labelledby="dialog-title"
        aria-describedby="dialog-description"
        data-controller="dialog">
  <h2 id="dialog-title">Confirm Action</h2>
  <p id="dialog-description">This action cannot be undone.</p>
</dialog>
```

### Focus Return

Native close normally restores focus to the opener. If a stream removes the dialog or the opener disappears, verify keyboard focus after the update and move it to a meaningful surviving control when needed.
