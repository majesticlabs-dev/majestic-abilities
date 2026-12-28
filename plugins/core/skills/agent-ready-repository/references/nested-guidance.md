# Nested Guidance

## Runtime discovery

Check the installed version, launch directory and configured overrides. These are the defaults.

- [Codex](https://developers.openai.com/codex/guides/agents-md/) walks from the project root to the launch directory at startup. In each directory it looks for `AGENTS.override.md` before `AGENTS.md`, then configured fallback names. It includes at most one file per directory up to `project_doc_max_bytes` (32 KiB combined by default).
- [Pi](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/configuration.md#context-files) loads context from the agent directory, the working directory and its ancestors. An `AGENTS.override.md` takes precedence within its directory.
- [Claude Code](https://code.claude.com/docs/en/memory#agents-md) supports direct discovery from v2.1.277 when enabled. A `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` in or above the launch directory suppresses default `AGENTS.md` discovery. User-level `~/.claude/CLAUDE.md` and managed instructions do not count. Otherwise Claude loads `AGENTS.md` and `.claude/AGENTS.md` along that path and can load a descendant's `AGENTS.md` when Read opens a file there, unless that directory has its own Claude instructions.

For Codex and Pi, keep rules needed when starting at the root in the root file. Verify a nested rule from each supported launch directory.

### Sharing guidance with Claude Code

1. Leave direct discovery, working imports and symlinks alone. Check the loaded files with `/memory`.
2. If only personal instructions interfere, suggest **Project instructions** → `claude-md-and-agents-md` in `/config`. Leave shared files unchanged.
3. When shared guidance needs an import, resolve it from the importing file. Use `@AGENTS.md` in root `CLAUDE.md` or `@../AGENTS.md` in `.claude/CLAUDE.md`. An import covers that file alone. Check nested guidance separately.
4. Verify the result in a fresh session when available. Report any untested launch directories.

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
