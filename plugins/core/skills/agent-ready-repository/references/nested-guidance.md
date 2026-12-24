# Nested Guidance

| Runtime | Loads nested AGENTS.md |
| --- | --- |
| Claude Code 2.1.277+ | By default, at session start for the working directory and its parents, and on demand when it opens a file in a subdirectory, unless a `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` in that directory, or in or above the working directory, takes over |
| Codex | Only directories from the project root down to the launch directory; `AGENTS.override.md` replaces `AGENTS.md` in the same directory |
| Pi | Only the working directory and its parents |

For Codex and Pi, a rule that must hold in a session started at the root belongs in the root file.

## Workflow

1. Inventory existing root and nested instruction files.
   Read applicable guidance and inspect boundaries relevant to the requested scope. Expand to a repository-wide inventory only for a repository-wide audit.
2. Map stable repository boundaries using evidence such as:
   - independent dependency manifests or task runners
   - applications, packages, services, plugins, or deployable units
   - separate CI jobs or verification commands
   - documented architecture, ownership, or security boundaries
   - generated areas with distinct editing constraints
3. Record one row for every proposed nested file:

| Candidate path | Boundary evidence | Local delta | Local command | Verified? | Parent change |
| --- | --- | --- | --- | --- | --- |
| Real directory | Manifest, documentation, or configuration | Rule or command that differs from the parent | Focused verification command | yes or no | Link, removal, or clarification |

4. Reject a candidate unless all of these are true:
   - the directory represents a stable project boundary
   - at least one useful command, rule, or constraint differs from its parent
   - the guidance applies to recurring work, not one temporary task
   - nesting reduces ambiguity or root-file noise
5. Plan the hierarchy before editing:
   - retain repository-wide rules at the root
   - place only local deltas in nested files
   - remove duplicated or contradictory guidance
   - make precedence explicit only when supported by the target runtime
6. Apply the smallest change that produces a coherent hierarchy. Preserve valid existing instructions and show a diff before materially replacing them.
7. Verify every referenced path and run safe local commands where practical. Mark detected but unrun commands as unverified.
8. Report created, updated, retained, and rejected instruction files with the evidence for each decision.

## Anti-Patterns

- Creating nested files for every conventional source directory.
- Copying the root file into each child directory.
- Documenting a proposed architecture as though it already exists.
- Keeping nested files after their local distinction disappears.
