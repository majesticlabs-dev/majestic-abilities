---
name: create-verification-skill
description: "Create or update a project-local verifier skill that runs the software through its user interfaces and produces evidence of correct, intended behavior."
---

# Create Verification Skill

Create a skill named `verifier` so an agent can verify its own work during `engineering-workflow`. The main method is to run the changed software and interact with it as a user or client would. Produce evidence that shows what works, how it meets the user's intent, and what remains unproven. The evidence should be easier to review than the full pull request.

The required result is a usable verifier, not a skill pack or a catalog assessment. Start with the project's existing commands, tests, and interaction tools. Additional skills and formal methods are optional.

## 1. Establish the verification contract

Read the project's applicable guidance and inspect its entrypoints, contracts, launch commands, tests, fixtures, and local skills. Derive project facts from current files, not from installed skill names.

For each user path in scope, identify:

- the intended behavior and its source, such as the request, acceptance criteria, or documented contract
- the starting state, user action, and observable expected result
- the real interface to exercise: UI, CLI, API, job boundary, library consumer, or another project interface
- the evidence that would let a reviewer assess that result

When the request is to create a project verifier without a named feature, make it select paths from each future task's acceptance criteria and changed interfaces. Include concrete project commands and representative flows. Do not require whole-project coverage for every change. Ask only when an unresolved product expectation, scope choice, or permission changes the result.

A request to create the verifier authorizes its local files and safe, disposable validation. Honor an explicit proposal-only request, but do not insert another approval phase into an already authorized build. Creation does not authorize product changes, new dependencies, production access, or deletion of existing skills.

## 2. Write the project skill

1. Identify the target clients. Default to `.claude/skills/verifier/SKILL.md` for Claude Code and `.agents/skills/verifier/SKILL.md` for Codex. Use a configured project skill root only if the target client discovers it.
2. Inspect both locations and any configured root before writing. Preserve existing checks and resources. If two independent verifiers exist, leave both intact until you know which one to maintain.
3. Keep one source directory. If a target client cannot see it, create a directory symlink at that client's missing `verifier/` path. For example, `.claude/skills/verifier` can point to `../../.agents/skills/verifier`. Leave occupied paths intact.

Set frontmatter `name: verifier`. Its description must tell the agent to verify changed behavior and capture evidence before reporting engineering work complete. Keep it usable without this creator or a fixed harness.

In Claude Code, check for a recipe at `.claude/skills/verify/` or `.claude/skills/run-*/` and reuse its launch steps instead of rediscovering them.

Include the project-specific instructions needed to perform this loop:

1. **Select proof.** Read the current task's acceptance criteria and diff. Map each material requirement to a user action, expected outcome, and evidence. Include the failure, retry, persistence, or access-control paths affected by the change. Derive expectations independently of the new implementation. For documentation-only work, use structural checks and validate changed commands as needed.
2. **Prepare and identify.** Use the supported build and launch commands, disposable data, and local services. Record the source revision and local changes, environment, and the process, binary, or served asset actually used. Confirm that a build or restart loaded the changed artifact. State prerequisites and how to stop or clean up resources created by the run.
3. **Exercise the interface.** Perform the actual user or client actions. Existing end-to-end tests can supply this interaction when they exercise the affected boundary and assert the intended result. Lint, compilation, mocked internals, a server health response, or code inspection alone do not prove a user workflow.
4. **Compare and capture.** Compare the observed state with the expected result. Save evidence for each requirement. Record failures and missing evidence, even when the test process exits successfully.
5. **Correct and repeat.** In an implementation task, return defects to the implementing agent, correct them within the task's authority, and rerun the failed path plus affected checks. In a verification-only task, report defects without changing product code. Never change an expectation just to make a failing implementation pass. Stop when the scoped contract is proven or a concrete blocker prevents it.
6. **Report and clean up.** Retain the review evidence before cleaning up only the resources created by the run. Report verified, failed, blocked, and unrun paths separately, with remaining limits.

Write exact commands, paths, data setup, and capture methods supported by the project. Do not invent a universal skill execution command. Add an owned helper only when an existing tool cannot reliably perform a required action or retain its evidence. Do not require a new script, registry, approval record, or skill dependency for an instruction-only verifier.

### Update an existing verifier

Run its instructions against the current build first and classify each failure:

- `verifier-stale`: a path, command, port, fixture, or expectation no longer matches the project contract
- `driver-failure`: an owned helper cannot perform a still-valid action
- `product-regression`: the product violates the documented expectation
- `environment-blocked`: a safe runtime or prerequisite is unavailable

Correct only the first two. Report a regression with its expected and observed result. Changed output alone does not justify a changed expectation; that needs an explicit contract or the user's decision. Rerun every changed path.

## 3. Make evidence reviewable

Choose artifacts that show the relevant behavior:

| Interface | Useful evidence |
| --- | --- |
| UI | Screenshots of the relevant states, or video for a sequence or timing behavior, with the actions and observed outcomes |
| CLI | Command, inputs, exit status, stdout/stderr, and the resulting file or state |
| API | Sanitized request and response, status, and evidence of the resulting state or side effect |
| Jobs or events | Trigger, observed state changes or deliveries, and relevant retry or failure results |
| Library | A real consumer invocation, its result, and checks of the public contract |

For UI work, require screenshots and/or video from the actual run. Inspect the captured artifacts. A screenshot proves appearance at a moment; pair it with assertions or recorded actions for interaction, persistence, and error behavior. Do not substitute mockups or generated images for runtime evidence. If capture fails, report the evidence gap.

Use one short report that links each acceptance criterion to its expected result, observed result, status, and artifact. Include reproduction commands, build identity, external substitutes, cleanup, and relevant limits. Save evidence outside the checkout or in the project's designated ignored artifact location. Remove secrets and private data before sharing. Do not claim deployment or live-service behavior from local test evidence.

For state-machine or concurrency risks that examples cannot cover, model the bounded transitions and check them exhaustively. A model result supplements runtime proof and does not replace it.

## 4. Keep additions optional

Inspect or install additional skills only when requested or when a specific proof gap justifies proposing one. Do not require a catalog scan, assessment table, skill pack, or reviewer panel to build or run the verifier. Missing optional skills must not block checks that the project can already execute.

Disclose new dependencies and external side effects before actions that need additional authority. Preserve existing authorization. Keep assessment findings separate from evidence produced by running the software.

Keep the creator installed for workflow maintenance. Remove it only at the user's request. A generated verifier still runs without the creator, but the workflow needs it reinstalled to make repairs.

1. Confirm the target project, agent, and source against `skills-lock.json` and the installed files. Stop if ownership is unclear, local edits would be lost, or another client depends on a path that would be removed.
2. Limit Skills CLI removal to the requested agent. For a Claude Code project install, run `npx skills remove create-verification-skill --agent claude-code` from the project root.
3. Check that the generated verifier, other installations, and their lock entries remain intact.

## 5. Validate and deliver

After creation or maintenance, validate the frontmatter, commands, paths, and prerequisites. In a fresh project session for each target client, confirm its skill list includes the intended local `verifier`. Report any client you could not check as unverified.

Use the generated instructions on a representative disposable workflow. Identify the build, perform the interaction, compare the result, capture and inspect evidence, and verify cleanup. Check that an unmet expectation or absent evidence would produce a failed or blocked result.

Report skill validation separately from product verification. A working verifier may expose a product defect. A missing environment, driver, expectation, or artifact leaves the affected proof blocked. Do not describe instructions that have not run as runtime-validated, or one representative run as full project coverage.

Return the `verifier` path, the workflow exercised, checks actually run, evidence links, and any failures or remaining limits. The agent can then load `verifier` during `engineering-workflow` without repeating setup or installing optional skills.
