---
name: rails-feature
disable-model-invocation: true
description: "Plan, implement, verify, or review Rails features and diagnose regressions."
metadata:
  requires: "implementation-planning,minitest-coder,test-reviewer"
---

# Rails Feature Workflow

Build the requested feature through verified behavior. Use the guidance below according to the change, existing project rules, and user instructions.

For review or diagnosis only, follow the [Rails change review procedure](references/rails-review.md) and report the evidence without editing files. For implementation, use the relevant checks from that procedure during review.

## Planning

Use `implementation-planning` when the feature needs a technical plan. For a small, clear change, proceed from the existing acceptance criteria. Ask only about unresolved choices that change scope, behavior, or permission.

## Implementation

Follow the application's existing architecture and conventions. Load only the guidance needed for the affected behavior.

Add regression tests for bugs and tests of observable behavior for feature changes. Use `minitest-coder` when the project uses Minitest and test design needs guidance. Follow a test-first process when the project or user requires it.

## Verification

Run the checks required by the project and those needed to verify the change. Safe local checks with disposable data can proceed within the implementation request. Confirm that they cannot affect production or shared resources.

### Lint

Run the project's lint and security checks (`bin/ci` or its individual steps) on the affected files. Do not run `rubocop -A` or grow `.rubocop_todo.yml` without approval. Keep corrections within scope.

### Tests

Run tests for the changed behavior and affected consumers. Run the full suite when required by the project or when the change has broad effects. Fix failures caused by the change, then rerun affected checks. Report unrelated failures and unavailable checks separately.

### Review

Run the host's code reviewer when a review is requested or the change risk warrants it, and name Rails and the installed version in the request. Use `test-reviewer` when test quality needs a separate review. Use an independent reviewer when required or when it adds useful evidence. Resolve material defects and verify the corrections; repeat review only for changed or unresolved concerns.

## Completion

Continue until the requested behavior works, relevant checks pass, and failures caused by the change are fixed, or a concrete blocker requires user input. For a runnable feature, exercise the affected path when the environment permits. For an authorized build or install, confirm that the running process uses the new artifact.

Report the result, verification evidence, and any remaining blocker. Distinguish local implementation from deployment and live verification. Do not commit, push, or deploy unless authorized by the user.

## Installation

Install the cookbook and its dependencies:

```sh
npx skills add majesticlabs-dev/majestic-marketplace --skill rails-feature minitest-coder test-reviewer implementation-planning
```
