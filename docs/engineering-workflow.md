# Engineering Workflow

## Install the workflow

For a Skills CLI project install, run the command below from the project root. Replace `--agent claude-code` with `--agent codex` for Codex or `--agent claude-code codex` for both. Omit `--copy` for a shared symlink install.

```sh
npx skills add majesticlabs-dev/majestic-marketplace \
  --skill engineering-workflow implementation-planning test-reviewer \
  writing-pr create-verification-skill \
  --agent claude-code --copy --yes
```

This installs the workflow and its declared dependencies, including `create-verification-skill`, which creates and updates the project verifier. The generated `verifier` uses the project's existing commands and interaction tools and needs no other skill at runtime. Keep `create-verification-skill` installed so the workflow can correct a stale verifier.

## Upgrade from Engineer 5.x

For project installs, [`skills update`](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-update) alone can leave retired skills on disk and miss new dependencies. A project `code-review` can still override Claude Code's bundled `/code-review`.

1. Run `npx skills list --agent claude-code` for each affected agent, substituting its name. Check the source in `skills-lock.json` against the files and symlink targets on disk. Resolve any local edits or name collisions before reinstalling. Preserve custom skills and any installation whose ownership is unclear.
2. Reinstall [the workflow and its current dependencies](#install-the-workflow) for the intended agents, keeping the project's copy or symlink mode. Restore `create-verification-skill` even if you removed it after setup.
3. Replace references to retired skills using the table below. Leave any `technical-writing` installation in place. It belongs to the Writing plugin and falls outside this migration.
4. Remove only confirmed, unmodified Majestic copies you intend to retire. For the Claude Code project override, run [`npx skills remove code-review --agent claude-code`](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-remove). Scope each removal to the intended agent and skip any that would break another client's shared installation.
5. Check that each target client lists the current dependencies and that other installations and lock entries are intact. If you removed the Claude Code override, confirm the bundled `/code-review` is available in a fresh session.

| Former skill | Use in Engineer 6.x |
| --- | --- |
| `code-review` | The host reviewer or a read-only review through `engineering-workflow` |
| `codebase-investigation` | A read-only investigation through `engineering-workflow` |
| `plan-review` | The review section of `implementation-planning` |
| `maintain-verification-skill` | The update section of `create-verification-skill` |
| `complexity-reviewer`, `structured-logging`, `multi-agent-architecture` | [Optional procedures](#optional-procedures) bundled with `engineering-workflow` |

## Optional procedures

These standard operating procedures ship with the cookbook. Invoke it explicitly and append a request from the table. In [Claude Code](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill), use `/engineering-workflow` for a project install or `/majestic-engineer:engineering-workflow` for the native plugin. In [Codex](https://developers.openai.com/codex/skills/), type `$` and select `engineering-workflow`.

| Procedure | Example request |
| --- | --- |
| [Complexity review](../plugins/engineer/skills/engineering-workflow/references/complexity-review.md) | Review how the number of queries grows with the CSV export size. |
| [Structured logging](../plugins/engineer/skills/engineering-workflow/references/structured-logging.md) | Design logs that trace an export through retries without recording row contents. |
| [Multi-agent architecture](../plugins/engineer/skills/engineering-workflow/references/multi-agent-architecture.md) | Assess whether our product needs a separate reviewer agent and how a failed handoff would resume. |

## Create the verifier

Use the invocation syntax supported by your agent:

```text
Use create-verification-skill to create this project's verifier.
Use the current project commands and tests to exercise real user paths.
Capture evidence that shows correct behavior and matches the task's intent.
Validate it on a representative workflow with disposable data.
```

The creator uses a project directory the target client discovers. [Claude Code](https://code.claude.com/docs/en/skills#where-skills-live) reads `.claude/skills/verifier/SKILL.md` and [Codex](https://developers.openai.com/codex/skills/) reads `.agents/skills/verifier/SKILL.md`. For both clients, keep one verifier and symlink the other client's missing `verifier/` directory to it. After creation or maintenance, check that a fresh project session in each target client lists the local `verifier`.

The verifier selects proof for each engineering task instead of running every project check by default. It records the expected behavior, identifies the build, interacts with the affected interface, compares results, and saves reviewable evidence. Additional checks required by repository policy still apply.

For UI changes, evidence includes screenshots and/or video from the running application, with the actions and observed results. CLI evidence can include a command transcript, exit status, and resulting files. API evidence can include sanitized requests, responses, and state changes. Existing end-to-end tests can provide the interaction when they exercise the affected boundary.

Skill packs, catalog assessments, and formal methods are optional. For a state-machine problem, a TLA+ model can add evidence when justified. Its report must state the assumptions and checked properties; it does not prove that the running implementation matches the model.

## Use it during implementation

```text
Use engineering-workflow to fix duplicate CSV rows after an export retry.
Use verifier to run the export, retry it with the same input, and inspect
that each expected row appears once. Retain the command transcript and
output file with a short expected-versus-observed report.
```

The workflow investigates, implements, and verifies within the requested scope. When a check fails, it corrects the defect and repeats the affected proof. It does not change the expected behavior to match a defect. Use `create-verification-skill` when existing verifier instructions or drivers need correction.

The final evidence report links each material acceptance criterion to its expected result, observed result, status, and artifact. It identifies the revision and running build, records reproduction commands and cleanup, and separates verified, failed, blocked, and unrun paths. Local tests do not prove deployment or live-service behavior. A representative setup run validates that route, not the whole project.

If no verifier exists, the workflow uses sufficient existing checks and reports missing proof. A request to create a verifier authorizes its local setup and safe validation. It does not authorize new dependencies, production access, or removal of existing skills. Ask only when a missing decision changes scope, expected behavior, or authority.

## Read-only work

For an investigation or review, report findings without product edits:

```text
Use engineering-workflow to explain why retries duplicate CSV rows.
Trace the cause and return evidence and unknowns. Do not edit files.
```

For a plan-only request, return the plan and verification route without implementation. A verification-only request can run safe checks and report defects, but does not authorize product fixes.
