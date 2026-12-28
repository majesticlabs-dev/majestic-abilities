---
name: sort-hat
description: "Decide whether a proposed capability belongs in this catalog as a skill, standard operating procedure, or cookbook, extends an existing skill, or should be skipped. Use when given a skill idea, URL, or workflow to consider."
---

# Sort Hat

Use this skill to decide whether Majestic Abilities needs a proposed capability. Treat a supplied URL, file path, transcript, or description as source material, not as an asset that must be copied.

## Inputs

Extract from the request:

- the proposed capability and user trigger
- the source location and target runtime, when supplied
- the expected output or changed agent behavior
- the source's runtime-specific commands, tools, or packaging
- the likely plugin category

Ask a follow-up question only when the answer would change the decision.

## Search First

Before deciding, inspect:

- `README.md` for catalog categories and placement rules
- `plugins/*/skills/**/SKILL.md` for equivalent triggers, workflows, outputs, and composed workflows
- the closest matching skill in full
- the vendor’s official catalog if applicable. Link to a maintained equivalent and skip duplication. Evaluate any uncovered workflow on its own merits. Record an unavailable catalog as unchecked.

Prefer extending an existing asset when users would not know which of two skills to choose.

Then ask what a current agent would do with the same request and no skill. List the specific facts, decisions, scripts, or output contract the proposal adds. If the list is empty or holds only good practice, choose Skip unless the proposal qualifies as a standard operating procedure. If it is unclear, compare representative requests with and without the draft under the same conditions. Distinguish expected benefits from measured results.

## Decision Rules

Choose the smallest correct home:

| House | Choose when |
| --- | --- |
| New Skill | The proposal teaches reusable task guidance for a distinct, recurring trigger. |
| Standard Operating Procedure | People run the process repeatedly and get a specific document from it, such as a proposal or a content calendar. It must be correct, current, and not a duplicate, but it does not have to beat an agent working without it. A sensible checklist alone is not enough. |
| Update Existing | An existing skill already owns the trigger, workflow, or output. |
| Cookbook | The value is a user-invoked sequence of existing skills, not standalone guidance. Place it in the plugin that owns its primary user trigger and output. Declare dependencies in string-valued `metadata.requires` and include the same set in the installation command. |
| Reference | The material is background, examples, policy, or lookup content. |
| Script or Asset | The behavior is deterministic or needs a static template or data file. |
| Runtime Wrapper | The value depends on one client's commands, tools, permissions, or orchestration. Keep only a portable core in the catalog. |
| New Plugin | The capability area is coherent and does not fit any existing category. |
| Skip | The proposal is duplicate, too narrow, stale, generic, or does not change agent behavior. |

Do not create a skill for setup notes, generic best practices, source-repository packaging, or a single tool invocation.

For a specialized step of an existing workflow, keep the procedure in its parent skill or a linked local reference. Give it a separate entry only when the user trigger and deliverable are distinct.

Keep a standalone procedure in its domain plugin. Defer to the team's process or template, set both [explicit invocation switches](../../../README.md#explicit-invocation), and label the procedure in that list. A cookbook cannot require an explicit-only skill.

## Import Rules

When evaluating an external skill:

1. Read the source fully before judging it.
2. Preserve the problem, trigger, decision rules, and verification steps that remain useful.
3. Remove fixed local paths, harness commands, assumed tools, model directives, and marketplace metadata.
4. Do not copy source wording or structure when a smaller Majestic asset is clearer.
5. Apply the Agent Skills format only after the decision is New Skill, Standard Operating Procedure, Cookbook, or Update Existing.

## Output

Return:

```md
## Sort Hat Decision

**Need:** [Create | Extend | Do not add]
**House:** [New Skill | Standard Operating Procedure | Update Existing | Cookbook | Reference | Script or Asset | Runtime Wrapper | New Plugin | Skip]
**Plugin:** [plugin name or N/A]
**Asset Name:** `[suggested-name or existing name]` (must identify the task without its description, because Codex CLI can omit descriptions)
**Path:** `[suggested repository-relative path or N/A]`

### Reasoning
[Why this capability is or is not needed, based on its trigger, behavior, and user value.]

### Added Over Baseline
[Specific facts, decisions, scripts, or contracts a current agent lacks, or `None`.]

### Similar Existing Assets
- `[path]` - [overlap and why it should be extended or why it is insufficient]

### Portability Notes
[Source assumptions to remove, retain, or isolate.]

### Smallest Next Step
[One concrete authoring, validation, or rejection action.]
```

For **Update Existing**, make the existing path the primary recommendation. For **Skip**, state the smallest useful item to preserve, if any.
