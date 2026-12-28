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

Record the revision, viewport, data, theme, and interaction state so the comparison can reproduce them. For existing changes, reproduce the baseline from the PR base or report it unavailable. For a new surface with no prior state, state that the surface did not exist and capture its nearest existing entry point when useful.

### 2. After Implementing Changes

Capture the same view during verification:

```
1. Refresh or navigate to the updated page and state.
2. Restore the recorded viewport, data, theme, and interaction state.
3. Capture the same component, region, or interaction.
4. Inspect the media and confirm that it shows the intended result.
```

Use screenshots for static changes. Use video when timing, animation, drag behavior, focus movement, or another interaction is the claim.

### 3. Prepare the evidence

1. Keep captures outside Git. Inspect the full frame, video, audio, and metadata for credentials, personal information, internal URLs, and unrelated content. Recapture with seeded data as needed. [Public repository uploads can be viewed without signing in](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files).
2. Confirm permission to upload the media and edit this PR. Check the account, host, owner, repository, PR number, and head commit. If publication is outside the request, leave the captures and suggested Markdown local.
3. Read the current PR body. Preserve unrelated text and attachments, replacing only stale evidence. Save the full proposed body as `body.md` beside the captures. Recheck the body and head before editing. Reconcile concurrent updates first.

### 4. Attach and verify

On GitHub.com or GitHub Enterprise Cloud, [GitHub CLI 2.99.0 or later](https://github.com/cli/cli/releases/tag/v2.99.0) supports [attachments with push access](https://gh.io/gh-attach). Check `gh pr edit --help` for `--attach`. On unsupported hosts or clients, use the project's approved attachment workflow or report the block.

Run this example from the evidence directory after substituting the verified repository and PR. File arguments resolve from the working directory. Use matching Markdown paths relative to `body.md`. Unreferenced attachments are appended. For an inline video player, use the standalone paragraph in the video template below.

```sh
gh pr edit 123 --repo OWNER/REPO --body-file body.md --attach before.png --attach after.png
```

Read the PR again even on failure. [`gh pr edit`](https://cli.github.com/manual/gh_pr_edit) can update the body with successful uploads and still exit nonzero. Check that unrelated content survived, each intended path became a working URL, and each image or video renders. Reconcile the latest body and retry only missing evidence.

Report implementation status, local visual verification, and PR attachment status separately. State which views, interactions, or uploads remain unverified.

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
