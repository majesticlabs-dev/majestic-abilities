---
name: skill-structure
description: "Create, import, split, or review Agent Skills; choose between a skill, reference, script, prompt, or omission."
---

# Skill Structure

Choose the smallest correct asset before creating another skill. Treat imported material as raw input, not as a structure that must be preserved.

## Capability Test

Ask:

> Does this material teach a reusable capability that should alter agent behavior for a recognizable class of tasks?

Route based on the dominant value:

| Asset | Use when |
| --- | --- |
| Skill | Reusable task guidance or workflow judgment |
| Reference | Background, examples, policies, or detailed lookup material |
| Script | Deterministic behavior that prose would implement unreliably |
| Asset | Static template, schema, image, or data used in generated output |
| Prompt | Short reusable framing or mode supported by the target system |
| Runtime integration | Value depends on one client's commands, tools, permissions, or orchestration |
| Omit | Duplicate, obvious, too narrow, stale, or unjustified guidance |

Do not turn setup notes, generic best practices, or runtime packaging into skills.

## Duplicate Check

Before adding a skill:

1. Search existing skill names and descriptions.
2. Search bodies for the same trigger and output.
3. Prefer improving an existing skill when users would not know which duplicate to choose.
4. Split only when starting conditions, workflow, or deliverables are materially different.

## Standard Skill Directory

Follow the current [Agent Skills specification](https://agentskills.io/specification):

```text
skill-name/
├── SKILL.md
├── references/  # optional
├── scripts/     # optional
└── assets/      # optional
```

A repository may organize source skills under category folders when its installer supports that catalog layout. The installed unit must still be the `skill-name` directory containing `SKILL.md` and its own resources.

Keep supporting files local to the skill. A catalog skill must not depend on or route to sibling skills. Put multi-skill routing in a cookbook. Declare its comma-separated dependency names in the string-valued `metadata.requires` frontmatter field, then include the same set in its installation command.

## Frontmatter

Use minimal YAML frontmatter by default:

```yaml
---
name: skill-name
description: Capability, output, and necessary scope.
---
```

Validate:

- `name` is 1 to 64 characters
- only lowercase letters, numbers, and single hyphens are used
- the name does not start or end with a hyphen
- the name matches the parent directory
- `description` is non-empty and no longer than 1024 characters
- the description states the capability and includes only scope needed for selection

For `-coder` skills, use a technology-and-capability noun phrase, such as
`Minitest tests for Ruby and Rails.` The suffix already identifies implementation
work; do not repeat build, refactor, test, or maintain lists. For other skills,
name the action that distinguishes the workflow, such as audit, plan, or review.
Omit audience roles unless they change the method. Set invocation policy through
runtime metadata rather than description wording.

The specification also defines optional `license`, `compatibility`, `metadata`, and experimental `allowed-tools` fields. Add optional fields only when required and supported by intended clients. Metadata values must be strings. This repository uses `metadata.requires` as a comma-separated cookbook dependency convention. Clients are not required to resolve it.

For explicit-only skills, set `disable-model-invocation: true` in frontmatter for
Claude Code and Pi, and `policy.allow_implicit_invocation: false` in
`agents/openai.yaml` for Codex.

## Naming

Name the capability or trigger, not its source runtime or implementation history.

Good names are:

- specific enough to distinguish neighboring skills
- broad enough to cover repeated use
- written in lowercase kebab-case
- aligned with the user's likely vocabulary

Avoid catch-all names, internal project jargon, redundant suffixes, and categories disguised as one oversized skill.

## Body Design

A useful `SKILL.md` should contain:

1. Clear boundary and exclusions
2. Required inputs
3. Ordered workflow with decision points
4. Output or deliverable shape
5. Quality or verification gate
6. Links to supporting resources only where needed

Use imperative instructions. Remove motivational filler and framework documentation the agent can retrieve when necessary.

## Progressive Disclosure

Keep the main file sufficient for correct execution. Move:

- detailed examples and policies to `references/`
- deterministic operations to `scripts/`
- templates and static data to `assets/`

Use relative links from `SKILL.md`. Avoid deep chains where one reference requires several more references to become useful.

## Portability Review

Remove or isolate:

- runtime-native commands
- tool names assumed to exist everywhere
- fixed user configuration paths
- model selection directives
- hidden dependencies on another repository
- orchestration syntax from a specific client

Document real environment requirements through instructions or the standard `compatibility` field when appropriate.

## Test Skill Selection and Behavior

1. **Define cases before testing.** Include a direct invocation, a natural request that describes the task without naming the skill, and a similar request that belongs elsewhere. For explicit-only skills, both unnamed cases must stay inactive. Specify the observable outcome and any forbidden actions for each case.
2. **Use the target catalog.** Check the installed name, description, and invocation policy alongside competing skills. Run each authorized case in a fresh session on an isolated copy of the same starting state. Keep the prompt, model, tools, and settings fixed between comparisons.
3. **Score selection and execution separately.** Check which skill loaded, then inspect actual actions, files, and results against the expected outcome. A good answer alone cannot establish activation. Mark unavailable evidence as unverified.
4. **Change one thing and repeat.** For a routing mistake, adjust the name or description. For a behavior mistake, isolate the instruction in question. Replay the same cases, including the near miss, and investigate inconsistent results before claiming improvement.

## Validation Checklist

- [ ] The capability test justifies a skill.
- [ ] No existing skill owns the same trigger.
- [ ] Directory and `name` match.
- [ ] Frontmatter parses as strict YAML.
- [ ] Description has concrete activation language.
- [ ] Direct, implicit, and near-miss cases match the intended invocation policy and behavior, or unrun cases are identified.
- [ ] Main instructions are focused and actionable.
- [ ] Supporting links resolve inside the skill directory.
- [ ] A catalog skill does not depend on or route to sibling skills. A cookbook keeps `metadata.requires` and its installation command synchronized.
- [ ] Scripts are executable, self-contained, and tested.
- [ ] Runtime-specific syntax is absent or intentionally isolated.
- [ ] The skill remains useful when installed by itself.
- [ ] The target installer discovers and copies all required files.
