---
name: pr-screenshot-docs
description: "Capture, verify, and attach before-and-after screenshots or video to pull requests that change rendered UI or interactions."
---

# PR Screenshot Documentation

Prove UI changes with current visual evidence that reviewers can inspect from the pull request.

## When to Use This Skill

- Creating PRs with frontend/UI modifications
- Documenting visual changes for code review
- Recording changed interaction or motion behavior
- Building a visual record of design evolution
- Enabling async design review without running the app

## Visual Evidence Workflow

### 1. Before Making Changes

Capture the current state during reproduction, before implementing UI modifications:

```
1. Set the browser viewport to the target size, starting with mobile.
2. Navigate to the target page and state.
3. Inspect the page structure to identify the component or region.
4. Capture a screenshot for a static change or video for changed interaction or motion.
```

Record the viewport, data, theme, and interaction state so the comparison can reproduce them. For a new surface with no prior state, state that the surface did not exist and capture its nearest existing entry point when useful.

### 2. After Implementing Changes

Capture the same view during verification:

```
1. Refresh or navigate to the updated page and state.
2. Restore the recorded viewport, data, theme, and interaction state.
3. Capture the same component, region, or interaction.
4. Inspect the media and confirm that it shows the intended result.
```

Use screenshots for static changes. Use video when timing, animation, drag behavior, focus movement, or another interaction is the claim.

### 3. Store Media Safely

Do not commit review media. On GitHub.com or GHE.com, attach media with GitHub CLI 2.99 or later and push access; GitHub Enterprise Server is not supported. Reference the local files in the body file; `gh` rewrites each path to the uploaded URL:

```sh
gh pr edit 123 --body-file body.md --attach before.png --attach after.png
```

Paths in the body file are relative to its directory. An attached file the body does not reference is appended to the end. For a video player, put `![](demo.mp4)` alone in its paragraph. If `gh pr edit --help` has no `--attach`, ask the user to update `gh`. Elsewhere, use the repository's established attachment flow.

When editing an existing body, start from its current text, preserve unrelated `user-attachments` embeds, and replace only evidence the change made stale. `gh` stops at the first failed upload and exits non-zero. If earlier files uploaded, it saves the body with only those rewritten, so re-read it.

Before uploading, confirm that media contains no credentials, personal data, private customer content, internal URLs, browser extensions, or unrelated applications. Use stable seeded data when possible.

If the upload fails or push access is missing, do not claim that media was attached. Keep the media outside git and report the PR evidence as blocked.

### 4. Completion Rule

Do not report visual verification as complete until the evidence exists, has been inspected, and is linked from the current PR body. A UI implementation can be complete while its required PR evidence remains blocked. Report those states separately.

## PR Description Template

Include a visual comparison section in your PR description. For screenshots:

```markdown
## Visual Changes

| Before | After |
|--------|-------|
| ![Before: target state](before.png) | ![After: target state](after.png) |

### What Changed
- [Specific visual change 1]
- [Specific visual change 2]
```

For videos, put each reference alone in its paragraph:

```markdown
## Visual Changes

### Before

![](before.mp4)

### After

![](after.mp4)
```
